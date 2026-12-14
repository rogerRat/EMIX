#!/usr/bin/env python3
"""Download and evaluate pooled EMIX PI0.5 at 40k, 30k, 20k, then 10k."""

import argparse
import copy
import json
import os
from pathlib import Path
import struct
import subprocess
import sys

from urllib.parse import urlencode

import yaml
import run_pi05_baai_eval_40k as evaluator

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / 'configs/scripts/pi05_baai_emix_eval.yaml'
GENERATED = ROOT / 'configs/scripts/pi05_baai_emix_eval'
OUTPUT = ROOT / 'outputs/pi05-baai-emix-eval'
LOGS = ROOT / 'logs/pi05-baai-emix-eval'


def step_spec(source, step):
    spec = copy.deepcopy(source)
    spec['protocol']['checkpoint_step'] = step
    spec['evaluation']['checkpoint'] = str(Path(source['evaluation']['checkpoint_root']) / f'{step:06d}' / 'pretrained_model')
    spec['evaluation']['log_root'] = str(LOGS / f'{step:06d}')
    return spec


def download_checkpoint(spec, step):
    expected = json.loads((GENERATED / 'download_files.json').read_text())[str(step)]
    directory = Path(spec['evaluation']['checkpoint'])
    directory.mkdir(parents=True, exist_ok=True)
    repository = spec['protocol']['modelscope_repo']
    for name, size in expected.items():
        path = directory / name
        if path.is_file() and path.stat().st_size == size:
            print(f'[download] ready: {step:06d}/{name}', flush=True)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        partial = path.with_name(path.name + '.part')
        query = urlencode({'Revision': 'master', 'FilePath': f'checkpoints/{step:06d}/pretrained_model/{name}'})
        url = f'https://modelscope.ai/api/v1/models/{repository}/repo?{query}'
        print(f'[download] starting {step:06d}/{name}, expected bytes={size}', flush=True)
        if size > 1_000_000:
            command = ['aria2c', '--continue=true', '--max-connection-per-server=16',
                       '--split=16', '--min-split-size=8M', '--file-allocation=none',
                       '--auto-file-renaming=false', '--allow-overwrite=true',
                       '--check-integrity=false', '--summary-interval=30',
                       '--max-tries=8', '--retry-wait=10', '--connect-timeout=30',
                       '--timeout=120', '--dir', str(partial.parent),
                       '--out', partial.name, url]
        else:
            command = ['curl', '-fL', '--retry', '8', '--retry-all-errors',
                       '--retry-delay', '10', '--connect-timeout', '30',
                       '--speed-time', '120', '--speed-limit', '10000',
                       '-C', '-', '-o', str(partial), url]
        subprocess.run(command, check=True)
        if partial.stat().st_size != size:
            raise RuntimeError(f'Download size mismatch: {path}')
        os.replace(partial, path)
    model = directory / 'model.safetensors'
    with model.open('rb') as stream:
        length = struct.unpack('<Q', stream.read(8))[0]
        header = json.loads(stream.read(length))
    end = max(value['data_offsets'][1] for key, value in header.items() if key != '__metadata__')
    if length + 8 + end != model.stat().st_size:
        raise RuntimeError('Incomplete checkpoint tensor payload')
    print(f'[download] checkpoint {step:06d} verified', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', required=True, choices=['prepare', 'mock', 'run'])
    args = parser.parse_args()
    source = yaml.safe_load(SPEC.read_text())
    steps = source['protocol']['checkpoint_steps']
    if steps != [40000, 30000, 20000, 10000]:
        raise ValueError('Required evaluation order is 40k, 30k, 20k, 10k')
    evaluator.SPEC = SPEC
    for step in steps:
        evaluator.GENERATED = GENERATED / f'{step:06d}'
        evaluator.OUTPUT = OUTPUT / f'{step:06d}'
        evaluator.prepare(step_spec(source, step))
    if args.mode != 'run':
        print('Prepared forty task configs; checkpoint validation occurs after each download', flush=True)
        return
    OUTPUT.mkdir(parents=True, exist_ok=True)
    (OUTPUT / 'run_manifest.json').write_text(json.dumps(source, indent=2) + '\n')
    for step in steps:
        spec = step_spec(source, step)
        evaluator.GENERATED = GENERATED / f'{step:06d}'
        evaluator.OUTPUT = OUTPUT / f'{step:06d}'
        download_checkpoint(spec, step)
        evaluator.mock(spec)
        print(f'[evaluate] checkpoint {step:06d}: ten tasks, {source["evaluation"]["episodes"]} episodes each', flush=True)
        evaluator.run(spec)
    (OUTPUT / '.complete').write_text('Forty evaluations complete: 40k, 30k, 20k, 10k.\n')
    print('[complete] all four checkpoints evaluated on all ten tasks', flush=True)


if __name__ == '__main__':
    main()
