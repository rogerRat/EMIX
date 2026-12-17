# left50/centered-v1-retry8

## 基础信息

- 批次代号：`left50/centered-v1-retry8`
- 任务：`put_object_cabinet`
- 要回答的问题：按左臂基座 x=0 的中心工作区和本批单项布局改动，固定 seed 0–99 后是否达到至少 10/100。
- 目标：规划成功、源 `check_success` 成立、右臂静止三项同时为真至少 10 次。
- 上批结果：`outputs/left50/centered-v1/put_object_cabinet/summary.json` 为 0/100；planning 0/100; stationary 2/100; planner_error 98。仅用已落盘结果作布局依据。
- 创建/更新时间：2026-12-17；RoboTwin 代码提交 `e2bdf5b`；串行队列于 2026-12-17 22:16:42 CST 提交。
- 环境：远程 `BAAI-desktop`，项目 `/home/user/Projects/EMIX`，Conda `emix-twin`，RTX 5060；其余设置沿用 `left50/centered-v1`。

## 单项方法和决策

| 项目 | 设置 | 状态 |
|---|---|---|
| 左臂基座 | x=0 | 沿用中心批次 |
| 初始化/目标改动 | cabinet center y=0.075; object x mirrored [-0.20,-0.15]/[0.15,0.20], y [-0.15,-0.10]; keep same-left-arm drawer-open then object-place sequence and source check_success | 本批修改 |
| 活动手臂 | 左臂；右臂移出桌面工作区且保持静止 | 沿用单臂适配 |
| 动作和判据 | same-left-arm drawer-open then object-place sequence and source check_success | 沿用，不改任务谓词 |
| Seed | 0–99 | 固定 |
| 验收线 | 至少 10/100 | 固定 |

既有十项任务严格复用，本批不触碰其源码或结果。任务内容/范围的本批改动已于 2026-12-17 在对话中逐项告知。

## 执行和输出

- 实现：`third_party/RoboTwin/envs/left/impl/put_object_cabinet_centered_left.py`
- 运行器：`scripts/exp/left50/run_centered_retests_6_10.sh`
- 命令：`LEFT50_RETEST_TASK=put_object_cabinet LEFT50_RETEST_NUMBER=8 python -u scripts/exp/left50/pilot.py --mode run`
- 输出：`outputs/left50/centered-v1-retry8/put_object_cabinet/`；summary 和逐 seed 记录分别为 `summary.json`、`seeds.jsonl`。
- 日志：`logs/left50-centered-retests-6-10.log`。
- 排程：retry6–retry10 在同一 detached 串行 runner 内按任务编号顺序执行，且等待先前 retry5 会话退出。启动后不轮询，不设置 cron。

## 当前状态

代码已提交；`left50-center-retests-6-10` 于 2026-12-17 22:16:42 CST 创建并脱手运行。本项等待 retry2–retry5 后执行，提交时尚无新 seed 结果。

## 2026-12-18 结果状态更正

该批实际运行于 2026-12-17 22:25:04 CST 至 2026-12-17 22:28:42 CST。完整成功 0/100，未达到 10/100 验收线。逐 seed 指标及失败分解见同目录 `results.md`。
