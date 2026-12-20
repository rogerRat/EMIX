# RoboTwin 已达标任务归档清单

- 归档代号：`left50/retained-successes`
- 记录性质：汇总既有完整固定-seed 结果，不是新运行批次。
- 目标：保留满足 SR >= 0.1 的新任务实现和对应结果。
- 口径：seed 0–99；仅 `seeds.jsonl` 中 `plan` 为成功。
- 基线：旧十项固定为 RoboTwin `4b53363`。
- 代码分支：主仓库 `dev/ev-dg`；RoboTwin `emix`。
- 运行实现：`scripts/exp/left50/pilot.py`；各任务代码位于 RoboTwin `envs/left/impl/`。
- 结果：见同目录 `results.md`。27项逐项保留完整 seed 输出路径。
- 后续范围：4项已测失败和9项未测；其他任务不需要改动。
