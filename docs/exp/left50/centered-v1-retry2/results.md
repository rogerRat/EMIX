# left50/centered-v1-retry2 结果

批次状态：Hanging Mug 单项队列已提交，等待既有 left50 主队列退出；当前没有新 seed 结果。旧 seed 和原输出均保留。

| 任务 | 新成功 / 100 | 规划成功 | 原判据 | 右臂静止 | 状态 |
|---|---:|---:|---:|---:|---|
| `hanging_mug` | 暂无 | 暂无 | 暂无 | 暂无 | 等待运行；`outputs/left50/centered-v1-retry2/hanging_mug` |
| `place_bread_skillet` | 不适用 | 不适用 | 不适用 | 不适用 | 已取消：属于既有十项任务，恢复原实现，本批不重测 |
| `place_can_basket` | 不适用 | 不适用 | 不适用 | 不适用 | 已取消：属于既有十项任务，恢复原实现，本批不重测 |
| `place_dual_shoes` | 不适用 | 不适用 | 不适用 | 不适用 | 已取消：属于既有十项任务，恢复原实现，本批不重测 |

此次取消发生在新批次输出目录生成之前，未产生这些旧十任务的新 seed 记录。此前结果继续留在原目录。

2026-12-17 状态更正：runner 先前在 Conda 激活期间因 set -u 与环境脚本未定义变量冲突退出，未写入 seed 文件；已移除 runner 的 nounset 设置并重新排队。对应输出目录没有 summary.json，因此结果仍为空。重启顺序保持为 Hanging Mug 本批。

2026-12-17 21:42:38 CST：已提交 detached 串行队列；Hanging Mug 本批将在前序队列释放后运行。此记录只确认提交，不包含启动后的进度或 seed 结果。
