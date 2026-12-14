"""Original multi-task Mix treats every task as one shared frame pool.

Task identity supplies source provenance and anchor language only. All pooled
frames participate in the same pose/action matching rule, with no task quota.
The pooled index applies the original pose/action gates, global candidate cap,
and HDBSCAN filtering to all sources together. No task label enters matching.
"""

import logging
from pathlib import Path

import numpy as np
import torch
from torch.utils.data import Dataset

from embodied_mixup.configs import EmbodiedMixupConfig
from embodied_mixup.candidates.action_filter import precompute_future_indices, run_action_filter_arrays
from embodied_mixup.candidates.pairs import tail_eligible_mask
from .multi_dataset import load_multi_dataset


class PooledMixDataset(Dataset):
    def __init__(self, config, policy_cfg, video_backend):
        self.metadata, self.dataset = load_multi_dataset(
            config['dataset_root'], config['repo_ids'], policy_cfg, video_backend)
        self.config = EmbodiedMixupConfig()
        poses, actions, episodes, grippers = [], [], [], []
        self.lengths = []
        episode_offset = 0
        for dataset in self.dataset._datasets:
            print(f"[pooled-mix] loading matching arrays: {dataset.repo_id}", flush=True)
            table = dataset.hf_dataset.data.table
            def column(key):

                value = table.column(key).combine_chunks()
                return value.storage if hasattr(value, 'storage') else value
            pose = column('observation.eef_pose').flatten().to_numpy().reshape(-1, 6).astype(np.float64)
            action = column('action').flatten().to_numpy().reshape(-1, 7).astype(np.float32)
            episode = column('episode_index').to_numpy().astype(np.int64)
            signal = np.asarray(column('observation.left_gripper').to_pylist(), dtype=np.float32).reshape(-1)
            poses.append(pose)
            actions.append(action)
            episodes.append(episode + episode_offset)
            grippers.append(signal)
            self.lengths.append(len(episode))
            episode_offset += int(episode.max()) + 1
        self.poses = np.concatenate(poses)
        self.actions = np.concatenate(actions)
        self.episodes = np.concatenate(episodes)
        self.grippers = np.concatenate(grippers)
        self.future = precompute_future_indices(self.episodes, {}, self.config.future_horizon)
        self.eligible = tail_eligible_mask(self.episodes, self.config.exclude_tail_frames)
        self.beta = float(config['beta'])
        self.offsets = np.cumsum([0] + self.lengths)
        self.repo_ids = config['repo_ids']
        logging.getLogger("embodied_mixup.candidates.action_filter").setLevel(logging.WARNING)
        self.pairs = self.build_pairs(Path(config['pairs_path']))
        print(f"[pooled-mix] loaded {len(self.pairs)} pooled EMIX groups", flush=True)
        del self.poses, self.actions, self.episodes, self.grippers, self.future, self.eligible

    def __len__(self):
        return len(self.pairs)

    def build_pairs(self, path):
        from .pooled_mix_index import build_pooled_pairs
        if not path.is_file():
            build_pooled_pairs(path, self.poses, self.actions, self.episodes,
                               self.grippers, self.future, self.eligible, self.config)
        pairs = np.load(path)
        if pairs.ndim != 2 or pairs.shape[1] != 2 or not len(pairs):
            raise ValueError("Invalid pooled EMIX pair index")
        if pairs.min() < 0 or pairs.max() >= len(self.dataset):
            raise ValueError("Pooled pair index is outside source bounds")
        return pairs

    def provenance(self, index):
        source = int(np.searchsorted(self.offsets, index, side='right') - 1)
        return f'{self.repo_ids[source]}:{index - self.offsets[source]}'

    def __getitem__(self, index):
        anchor, donor = self.pairs[index]
        if torch.rand(()) < 0.5:
            anchor, donor = donor, anchor
        anchor, donor = int(anchor), int(donor)
        sample_a = self.dataset[anchor]
        sample_b = self.dataset[donor]
        alpha = torch.distributions.Beta(self.beta, self.beta).sample()
        result = dict(sample_a)
        for key in self.metadata.features:
            if key.startswith('observation.images.'):
                result[key] = alpha * sample_a[key] + (1 - alpha) * sample_b[key]
        valid = ~(sample_a['action_is_pad'] | sample_b['action_is_pad'])
        result.update(emix_actions=[sample_a['action'], sample_b['action']],
                      emix_alpha=alpha, emix_mask=valid, action_is_pad=~valid,
                      sample_id=f'pooled:{anchor}:{donor}', group_id=f'pooled:{anchor}:{donor}',
                      member_ids=[self.provenance(anchor), self.provenance(donor)])
        return result
