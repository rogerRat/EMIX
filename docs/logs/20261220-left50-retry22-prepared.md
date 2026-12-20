# 2026-12-20 left50 retry22 准备记录

- 时间：2026-12-20 22:56 CST。
- 批次：`left50/diagnostic-retry22`。
- 状态：启动器和实验文档已准备，未启动。retry21 于22:53刚重新提交，四项完整结果门禁尚未通过；本次不查询运行进程或中间输出。
- 初始候选：lift_pot、grab_roller、pick_diverse_bottles、pick_dual_bottles、dump_bin_bigbin、handover_block、handover_mic、put_bottles_dustbin、scan_object。retry21 发布后，只将实际仍低于10/100且需要重测的任务纳入，并先改实现。
- 唯一验收：每任务固定 seed 0–99，SR>=0.1。临时 runner `scripts/temp/run_left50_retry22.sh` 使用修正后的 `/home/user/anaconda3` Conda 路径、无缓冲输出与 tmux 计划；`bash -n` 通过。本批未启动，尚无seed结果。
- 文档：`docs/exp/left50/diagnostic-retry22/exp.md` 与 `results.md`；全局索引 `docs/EXP.md`、`docs/RESULTS.md` 已登记为准备中。
- 下一步：retry21 完整结果出现后按结果修改失败任务，更新任务清单，再 detached tmux 提交 retry22；启动后停止查询。
