# 2026-12-20 Stack Bowls Three 规划诊断准备

- 操作时间：2026-12-20 15:35 CST。
- 实验代号/批次：left50-centered/centered-v1-retry20/stack_bowls_three（待启动）。
- 当前状态：retry19 已完成 100 个 seed，规划 0/100、源判据 0/100、右臂静止 99/100、六视角质量 5/6。历史 seed 明细没有 failure_actions，失败阶段未知。
- 修改：third_party/RoboTwin/envs/left/impl/stack_bowls_three_centered_left.py 在 left50_layout 中记录三个碗的初始位置/四元数、首个堆叠目标和接触点编号。没有更改采样、动作、判据或相机。scripts/exp/left50/pilot.py 会记录导致 plan_success 变为 false 的动作组。
- 历史输出：outputs/left50/centered-v1-retry19/stack_bowls_three/。
- 计划新批次：outputs/left50/centered-v1-retry20/stack_bowls_three/；日志 logs/left50-stack-bowls-three-retry20.log。
- 下一步：待当前串行仿真结束后执行 seed 0–99 和六视角验收；根据逐动作失败及布局数据调整并重测，规划成功至少 10/100。
