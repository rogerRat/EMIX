# Hanging Mug 左臂放置失败诊断

- 检查时间：2026-12-19 00:50 CST
- 代号：left50/centered-v1，任务 `hanging_mug`
- 状态：seed 0 诊断完成；retry20 seed 0–99 已提交运行，结果待生成。
- 远端：BAAI-desktop，`/home/user/Projects/EMIX`，父分支 `dev/ev-dg`，子模块 `RoboTwin/emix`。

## 实测诊断

在 `left_oppo_cam` variant 对 seed 0 逐动作追踪：Mug 抓取动作组成功，抬升成功，第三个放置动作组使 `plan_success` 变为 false；原任务判据为 false。记录的包围盒中点约为 Mug `(-0.181, -0.109, 0.797)`、Rack `(-0.004, -0.105, 0.860)`。图像只用于记录相机实验环境，不参与成功判断。

## 调整与验证计划

- RoboTwin `hanging_mug_centered_left.py` 将 `place_actor` 的 `constrain` 从 `align` 改为 `free`。这保留功能点位置与竖直对齐，去掉原判据未要求的平面内轴对齐约束。
- 不改 Rack/Mug 的桌面位置范围、Rack 直立姿态、六个预设机位或源任务 `check_success`。
- 已加入稳定的失败动作摘要字段（动作类型、目标位姿、夹爪目标），之后的低成功率重测可以定位组内动作。
- 用 `LEFT50_RETEST_TASK=hanging_mug LEFT50_RETEST_NUMBER=20` 运行 seed 0–99；完整结果和六视角待完成后再更新通过状态。

## 边界

单 seed 的失败动作组足以定位到放置阶段，但不足以证明 `free` 约束能达到 10/100。retry20 才是该调整的验收依据。
