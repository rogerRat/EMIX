# 2026-12-20 低成功率诊断 runner 恢复

- 检查时间：2026-12-20 17:00:18 CST
- 实验代号：`left50/diagnostic-retries-19-20`。
- 16:53 CST 定时检查：旧 tmux 句柄缺失；Basket retry20 为 100/100 seed，规划 10/100、原判据 0/100、右臂静止 67/100、六视角质量 5/6；其他四项无 seed 文件。
- 追加日志末尾记录了 Basket 完成后 runner 报 shell unexpected EOF。当前跟踪的 runner 通过 `bash -n`；通过远端项目内 tmux 可执行文件恢复 session `left50-lowdiag-20261220-resume`，确认启动句柄存在，并将日志追加到 `logs/left50-low-success-diagnostics-retry20.log`。
- 变更：同步更新 `docs/exp/left50/diagnostic-retries-19-20/results.md`、`docs/EXP.md`、`docs/RESULTS.md`；没有修改成功判据、任务实现、相机位姿或 Basket 已完成数据。
- 后续：Shoe retry20、Cabinet retry20、QR retry19、Stack Bowls Three retry20 依次运行。启动后不轮询，等下一半小时窗口再检查具体 tmux 句柄。
