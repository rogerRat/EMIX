# 2026-12-20 left40 完整结果门槛检查

- 检查时间：2026-12-20 21:43 CST。
- 目标：left50/diagnostic-retry21；仅判断是否存在可用于下一轮的完整结果。
- 核验内容：只读取了 outputs/left50/centered-v1-retry21 下的 .complete 标记及对应完整 summary.json，并查看 docs/EXP.md、docs/RESULTS.md 的批次状态；未读取进程、tmux 状态或部分 seed 进度。
- 结果：全局索引仍将 Place Shoe、Rotate QR Code、Stack Bowls Three、Put Object Cabinet 四项记为运行中、待验收；这四项没有已发布的完整结果标记。因此本次不修改实现、不启动重叠 seed 运行。
- 最近可用统计：新40项 27/40 达标、13/40 未达标，其中已测未达标 4 项、未测 9 项；唯一标准为固定 seed 0–99 的 SR >= 0.1。
- 本轮语义改动：0/40。
- 下一步：等待既定 30 分钟调度触发；只在完整结果标记出现后按失败 seed 修改并启动下一批。不得轮询运行中进程。
