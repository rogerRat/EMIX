# left50/diagnostic-retries-19-20 结果

当前状态：运行中。固定 seed 为 0–99，规划成功门槛为至少 10/100；原任务 check_success、右臂静止和六视角质量分开记录。

| 任务 | 批次 | 规划成功 | 原判据 | 右臂静止 | 六视角质量 | 当前状态 / 结果目录 |
|---|---|---:|---:|---:|---:|---|
| Place Object Basket | retry20 | 10/100 | 0/100 | 67/100 | 5/6 | 已完成，`outputs/left50/centered-v1-retry20/place_object_basket/` |
| Place Shoe | retry20 | — | — | — | — | 尚未开始本轮 |
| Put Object Cabinet | retry20 | — | — | — | — | 尚未开始本轮 |
| Rotate QR Code | retry19 | — | — | — | — | 尚未开始本轮 |
| Stack Bowls Three | retry20 | — | — | — | — | 尚未开始本轮 |

Basket retry20 的固定 100 个 seed 已完整结束；`summary.json` 为规划 10/100 且 `acceptance_rule=planning_success_only`，`seeds.jsonl` 有 100 条，任务目录 `.complete` 与 `views/.published` 均存在。原判据为 0/100、右臂静止 67/100、六视角质量 5/6。原有修复尝试把 place_object_basket 的放置回退改为另一个篮子功能点；达标线刚好通过，数据收集可行性仅有 0.1 边界余量。

## 2026-12-20 16:53 定时快照与恢复

在半小时检查点，旧 tmux 句柄 `left50-lowdiag-20261220` 已不存在。basket20 已完成；其余四个预期输出目录均无 seed 结果。日志记录 runner 在完成 Basket 后因旧 shell 启动文本引号未闭合而报 unexpected EOF。当前受跟踪的 `scripts/exp/left50/run_low_success_diagnostics.sh` 经 `bash -n` 检查通过；使用项目内 `scripts/temp/runtime/usr/bin/tmux` 和对应库路径重新启动为 `left50-lowdiag-20261220-resume`，日志追加到 `logs/left50-low-success-diagnostics-retry20.log`。启动时确认新 tmux 句柄存在。

此后不连续查看进度；下一次状态检查按 30 分钟节奏进行。后续四项每项结束后仍须读取 seeds、summary 和六视角报告，低于 10/100 时先按失败阶段/布局分析再修改。
