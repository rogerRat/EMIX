# 2026-12-20 23:14:25 CST left50 九项待测实现左臂调用审计

- 远程代码：BAAI-desktop，RoboTwin 子仓库 emix 分支 HEAD e08ea70。
- 目标：确认九项尚未进行 seed 验收的候选任务实际 adapter 所指实现中的操纵动作固定使用左臂。
- 任务：lift_pot、grab_roller、pick_diverse_bottles、pick_dual_bottles、dump_bin_bigbin、handover_block、handover_mic、put_bottles_dustbin、scan_object。
- 静态证据：所有实现操纵调用均传入 ArmTag("left")；对 arm_tag、actions_by_arm2、right_arm 和 move 调用模式的文本扫描未发现右臂动作路径。
- 边界：静态文本检查，不代替动态执行；不代表任何任务已达 seed SR 门槛。
- retry21：未检查任何运行中或部分输出。本次无代码改动、无语义改动，达标统计不变。
