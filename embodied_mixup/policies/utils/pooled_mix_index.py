"""Build the original EMIX index over the union of all task frames.

All task data share one neighbor search, candidate budget and clustering pass.
There is no task-conditioned gate, quota or separate cross-task pair source.
"""

import os
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
from tqdm import tqdm

from embodied_mixup.candidates.action_filter import run_action_filter_arrays
from embodied_mixup.candidates.emix_index_utils import _cluster_pair_arrays, _effective_candidate_pair_cap


def build_pooled_pairs(path, poses, actions, episodes, grippers, future, eligible, config):
    # Movement eligibility is a per-frame prerequisite of the existing pair
    # action filter. Applying it early preserves the complete valid pair set.
    safe_future = np.maximum(future, 0)
    moving = (future >= 0) & eligible
    moving &= np.linalg.norm(poses[safe_future, :3] - poses[:, :3], axis=1) >= config.min_future_disp
    frame_ids = np.flatnonzero(moving)
    tree = cKDTree(poses[frame_ids, :3])
    episode_count = len(np.unique(episodes))
    cap = _effective_candidate_pair_cap(config, episode_count)
    rng = np.random.default_rng(config.training_candidates_seed)
    keep_a, keep_b, priorities = [], [], []
    retained = 0
    total_valid = 0
    cutoff = 1.0
    print(f'[pooled-index] frames={len(poses)} moving={len(frame_ids)} episodes={episode_count} cap={cap}', flush=True)
    # Random priorities implement a uniform global reservoir over all valid
    # unordered pairs, equivalent to the canonical global random pair cap.
    def match_chunk(start):
        anchors = frame_ids[start:start + 128]
        lists = tree.query_ball_point(poses[anchors, :3], config.xyz_epsilon)
        sizes = np.fromiter((len(values) for values in lists), dtype=np.int64)
        a = np.repeat(anchors, sizes)
        b = frame_ids[np.concatenate(lists).astype(np.int64)]
        valid = a < b
        valid &= episodes[a] != episodes[b]
        valid &= np.sign(grippers[a]) == np.sign(grippers[b])
        valid &= np.linalg.norm(poses[a, 3:] - poses[b, 3:], axis=1) < config.rpy_epsilon
        filtered = run_action_filter_arrays(a[valid], b[valid], poses, actions,
                                           grippers, episodes, future, config)
        return filtered['anchor_idx'], filtered['neighbor_idx']

    def matched_chunks():
        starts = iter(range(0, len(frame_ids), 128))
        with ThreadPoolExecutor(max_workers=8) as pool:
            pending = deque(pool.submit(match_chunk, start) for start in [next(starts) for _ in range(min(16, (len(frame_ids) + 127) // 128))])
            while pending:
                yield pending.popleft().result()
                start = next(starts, None)
                if start is not None:
                    pending.append(pool.submit(match_chunk, start))

    for a, b in tqdm(matched_chunks(), total=(len(frame_ids) + 127) // 128,
                     desc='pooled EMIX matching', mininterval=30):
        total_valid += len(a)
        score = rng.random(len(a))
        selected = score < cutoff
        keep_a.append(a[selected])
        keep_b.append(b[selected])
        priorities.append(score[selected])
        retained += int(selected.sum())
        if cap is not None and retained > cap * 1.25:
            all_a, all_b, scores = np.concatenate(keep_a), np.concatenate(keep_b), np.concatenate(priorities)
            selected = np.argpartition(scores, cap - 1)[:cap]
            keep_a, keep_b, priorities = [all_a[selected]], [all_b[selected]], [scores[selected]]
            cutoff = float(priorities[0].max())
            retained = cap
    a, b, scores = np.concatenate(keep_a), np.concatenate(keep_b), np.concatenate(priorities)
    if cap is not None and len(a) > cap:
        selected = np.argpartition(scores, cap - 1)[:cap]
        a, b = a[selected], b[selected]
    order = np.lexsort((b, a))
    filtered = {'anchor_idx': a[order], 'neighbor_idx': b[order]}
    print(f'[pooled-index] valid={total_valid} retained={len(a)}; clustering globally', flush=True)
    labels = _cluster_pair_arrays(filtered, poses, config)
    mask = labels >= 0
    pairs = np.column_stack((filtered['anchor_idx'][mask], filtered['neighbor_idx'][mask])).astype(np.int32)
    if not len(pairs):
        raise ValueError('No pooled EMIX pairs survived original clustering')
    path = Path(path)
    temporary = path.with_suffix('.tmp.npy')
    np.save(temporary, pairs)
    os.replace(temporary, path)
    print(f'[pooled-index] saved {len(pairs)} pairs from {len(np.unique(labels[mask]))} clusters to {path}', flush=True)
