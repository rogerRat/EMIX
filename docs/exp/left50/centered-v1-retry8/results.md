# left50/centered-v1-retry8 结果

批次状态：已完成，未达到 10/100 验收线。指标取自逐 seed 记录和 summary 文件。

| 任务 | 尝试数 | 完整成功 | 规划成功 | 源任务判据成功 | 右臂静止 | 验收 |
|---|---:|---:|---:|---:|---:|---|
| `put_object_cabinet` | 100/100 | 0/100 (0%) | 0/100 | 0/100 | 0/100 | 未达标 |

失败分解：规划直接失败 0 次，planner_error 100 次，初始化拒绝 0 次。规划错误时没有源判据或右臂静止记录的 seed 不算完整成功。规则是 planning、原任务 `check_success` 和右臂静止同时成立至少 10 次。

- 实际运行：2026-12-17 22:25:04 CST 至 2026-12-17 22:28:42 CST。
- Seed 记录：`outputs/left50/centered-v1-retry8/put_object_cabinet/seeds.jsonl`。
- 汇总：`outputs/left50/centered-v1-retry8/put_object_cabinet/summary.json`。
- 可视化：`outputs/left50/centered-v1-retry8/put_object_cabinet/views/`。
- 当前总口径不变：旧十项复用并默认达标；31 项中 22 项达标、9 项仍未达标，总计 32/41。
