# left50/diagnostic-retry21 结果

状态：2026-12-20 22:53:24 CST 修复 launcher 的 Conda 路径后重新提交；seed 结果尚未完整发布，本次提交后不查询进程或中间进度。验收主指标为规划成功数，至少 10/100。源任务 check_success、右臂静止和六视角像素质量单独报告。

| 任务 | 规划成功 | 原判据 | 右臂静止 | 六视角质量 | 状态 / 输出 |
|---|---:|---:|---:|---:|---|
| Place Shoe | 待测 | 待测 | 待测 | 待测 | 已提交；outputs/left50/centered-v1-retry21/place_shoe/ |
| Rotate QR Code | 待测 | 待测 | 待测 | 待测 | 已提交，串行等待前项；outputs/left50/centered-v1-retry21/rotate_qrcode/ |
| Stack Bowls Three | 待测 | 待测 | 待测 | 待测 | 已提交，串行等待前项；outputs/left50/centered-v1-retry21/stack_bowls_three/ |
| Put Object Cabinet | 待测 | 待测 | 待测 | 待测 | 已提交，串行等待前项；outputs/left50/centered-v1-retry21/put_object_cabinet/ |

本批没有完成项，因此不报告推测结果。各项 seed 数与结果以对应 seeds.jsonl、summary.json、views/summary.json 为准。

## 2026-12-20 23:30 CST 定时完整结果门禁

本次仅核验完整发布标记。place_shoe、rotate_qrcode、stack_bowls_three、put_object_cabinet 的 .complete、summary.json、seeds.jsonl 均不存在；无 retry21 seed 指标可更新。未查询运行进程、会话、日志或部分结果；不据此推断批次仍在运行或已经终止，不重启任务、不启动重叠批次。当前达标统计保持27/40，未达标或未测13/40（已测未达标4项、未测9项）。
