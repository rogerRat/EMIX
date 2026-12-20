# left50/diagnostic-retry22

## 基础信息

- 批次代号：`left50/diagnostic-retry22`。
- 问题：九项新左臂候选的固定 seed SR 是否分别达到10/100；若 retry21 完整结果中仍有低于10/100的任务，需先根据结果修改实现，再把相应任务加入本批。
- 当前状态：已准备、未启动。等待 `left50/diagnostic-retry21` 四项全部发布 `.complete`、`summary.json`、`seeds.jsonl`。不得与 retry21 重叠运行。
- 创建时间：2026-12-20 22:56 CST；实际启动时间：未启动。
- 候选任务：`lift_pot`、`grab_roller`、`pick_diverse_bottles`、`pick_dual_bottles`、`dump_bin_bigbin`、`handover_block`、`handover_mic`、`put_bottles_dustbin`、`scan_object`。
- 代码版本：EMIX `74532e9`，RoboTwin `e08ea70`；启动前如有代码改动，以启动时提交版本更新本文件。

## 环境与方法

远程主机 BAAI-desktop，项目 `/home/user/Projects/EMIX`，根分支 `dev/ev-dg`，RoboTwin 子仓库分支 `emix`。Conda 环境 `emix-twin`，Python 3.10，SAPIEN/RoboTwin。主规划视角 `left_oppo_cam`；六个验收视角使用既有 `CENTERED_BATCH_VARIANTS` 预设。评估配置 `configs/scripts/left50.yaml`：`seeds=100`、`minimum_successes=10`、`heartbeat_seconds=30`、`need_plan=true`、`save_data=false`、`dual_arm_embodied=false`。

唯一达标口径：固定 seed 0–99 的 pilot `success`/`plan` 成功数至少10/100，即 SR>=0.1。`.complete`、100条 seed 记录和 `summary.json` 都齐全后才纳入汇总。其他源任务判据、右臂静止和图像项作为独立记录，不改变本批达标判据。

## 运行与产物

- 入口：`scripts/exp/left50/pilot.py --mode run`，由 `scripts/temp/run_left50_retry22.sh` 顺序调用。
- 初始候选清单：上述九项。retry21 完成后，按其完整摘要决定是否调整并追加仍低于10/100的任务；启动前同步更新此文档与临时 runner。
- 每项输出：`outputs/left50/centered-v1-retry22/<task>/`，包括 `seeds.jsonl`、`summary.json`、`.complete`、六视角图像及 `views/.published`。
- 总输出标记：全部任务完成后 `outputs/left50/centered-v1-retry22/.complete`。
- 日志：`logs/left50-diagnostic-retry22.log`；临时启动器：`scripts/temp/run_left50_retry22.sh`（忽略文件，不纳入 git）。
- 预定 tmux 会话名：`emix-left50-retry22`。
- 启动后停止查询；下一个定时触发只检查已完整发布的结果。

## 参数与状态

| 参数 | 固定值 | 当前状态 |
|---|---|---|
| seed | 0–99，每任务100个 | 准备中，未启动 |
| SR门槛 | >=10/100 | 固定 |
| 初始任务 | 九项未测候选 | 准备中；可按 retry21 结果追加失败任务 |
| 主视角 | left_oppo_cam | 固定 |
| 验收视角 | 六个既有居中预设 | 固定 |
| 输出根目录 | outputs/left50/centered-v1-retry22/ | 未创建结果 |

## 决策确认

用户已授权固定 seed 0–99、唯一门槛 SR>=0.1、左臂单臂任务实现以及已通知的流程语义调整。retry22 尚未运行；本轮不做额外语义或达标判断。候选中各项流程改动见 `docs/SingleArmTaskDev.md` 与对应候选记录。
