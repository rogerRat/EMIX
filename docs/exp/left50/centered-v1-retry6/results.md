# left50/centered-v1-retry6 结果

批次状态：已完成，未达到 10/100 验收线。指标取自逐 seed 记录和 summary 文件。

| 任务 | 尝试数 | 完整成功 | 规划成功 | 源任务判据成功 | 右臂静止 | 验收 |
|---|---:|---:|---:|---:|---:|---|
| `place_shoe` | 100/100 | 0/100 (0%) | 0/100 | 0/100 | 70/100 | 未达标 |

失败分解：规划直接失败 70 次，planner_error 30 次，初始化拒绝 0 次。规划错误时没有源判据或右臂静止记录的 seed 不算完整成功。规则是 planning、原任务 `check_success` 和右臂静止同时成立至少 10 次。

- 实际运行：2026-12-17 22:16:49 CST 至 2026-12-17 22:21:27 CST。
- Seed 记录：`outputs/left50/centered-v1-retry6/place_shoe/seeds.jsonl`。
- 汇总：`outputs/left50/centered-v1-retry6/place_shoe/summary.json`。
- 可视化：`outputs/left50/centered-v1-retry6/place_shoe/views/`。
- 当前总口径不变：旧十项复用并默认达标；31 项中 22 项达标、9 项仍未达标，总计 32/41。
