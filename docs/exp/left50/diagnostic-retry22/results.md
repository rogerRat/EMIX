# left50/diagnostic-retry22 结果

状态：已准备但未启动，等待 retry21 四项完整结果并据此确定是否追加失败任务。当前没有 retry22 seed 结果，不报告成功数或 SR。

唯一验收口径为每任务固定 seed 0–99 中至少10个 `success`/`plan` 成功。结果必须来自完整 seed 文件、摘要和 `.complete` 发布标记。

| 任务 | seed成功数 | SR | 是否达标 | 状态 |
|---|---:|---:|---|---|
| `lift_pot` | 未测 | 未测 | 未判定 | 待启动 |
| `grab_roller` | 未测 | 未测 | 未判定 | 待启动 |
| `pick_diverse_bottles` | 未测 | 未测 | 未判定 | 待启动 |
| `pick_dual_bottles` | 未测 | 未测 | 未判定 | 待启动 |
| `dump_bin_bigbin` | 未测 | 未测 | 未判定 | 待启动 |
| `handover_block` | 未测 | 未测 | 未判定 | 待启动 |
| `handover_mic` | 未测 | 未测 | 未判定 | 待启动 |
| `put_bottles_dustbin` | 未测 | 未测 | 未判定 | 待启动 |
| `scan_object` | 未测 | 未测 | 未判定 | 待启动 |

retry21 结果发布后，追加任何低于10/100且已完成调整的任务，并在启动前更新任务表。失败、异常或未完成 seed 不计为成功，也不得记作达标。
