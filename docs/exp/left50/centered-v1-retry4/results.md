# left50/centered-v1-retry4 结果

批次状态：代码已更新，单项队列等待 `left50-move-stapler-retest` 结束；当前无新 seed 结果。

| 任务 | 成功 / 100 | 规划成功 | 原判据 | 右臂静止 | 状态与路径 |
|---|---:|---:|---:|---:|---|
| `place_fan` | 暂无 | 暂无 | 暂无 | 暂无 | 等待运行；`outputs/left50/centered-v1-retry4/place_fan` |

归档版本 2/100 成功的结果保留在 `outputs/left50/centered-v1/place_fan/`。不得将旧结果当成本批新采样的指标。

2026-12-17 状态更正：runner 先前在 Conda 激活期间因 set -u 与环境脚本未定义变量冲突退出，未写入 seed 文件；已移除 runner 的 nounset 设置并重新排队。对应输出目录没有 summary.json，因此结果仍为空。重启顺序保持为 Place Fan 本批。

2026-12-17 21:42:38 CST：已提交 detached 串行队列；Place Fan 本批将在前序队列释放后运行。此记录只确认提交，不包含启动后的进度或 seed 结果。
