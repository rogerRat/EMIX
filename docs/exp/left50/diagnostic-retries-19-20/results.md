# left50/diagnostic-retries-19-20 结果

状态：已完成。固定 seed 0–99，规划成功门槛至少 10/100；原始 check_success、右臂静止和六视角质量分开报告。

| 任务 | 批次 | 规划成功 | 原判据 | 右臂静止 | 六视角质量 | 结果目录 |
|---|---|---:|---:|---:|---:|---|
| Place Object Basket | retry20 | 10/100 | 0/100 | 67/100 | 5/6 | outputs/left50/centered-v1-retry20/place_object_basket/ |
| Place Shoe | retry20 | 1/100 | 0/100 | 84/100 | 5/6 | outputs/left50/centered-v1-retry20/place_shoe/ |
| Put Object Cabinet | retry20 | 0/100 | 0/100 | 未测得 | 5/6 | outputs/left50/centered-v1-retry20/put_object_cabinet/ |
| Rotate QR Code | retry19 | 0/100 | 0/100 | 100/100 | 5/6 | outputs/left50/centered-v1-retry19/rotate_qrcode/ |
| Stack Bowls Three | retry20 | 0/100 | 0/100 | 100/100 | 5/6 | outputs/left50/centered-v1-retry20/stack_bowls_three/ |

Basket retry20 达到规划门槛的下限，但源判据为 0/100，表示仅规划成功不代表已执行任务成功。Place Shoe 仅 1/100；首败主要在 move_index=2 的放置动作，少数 seed 在 grasp pose 生成时报空目标。QR Code 0/100，首败发生在 move_index=1 或 2。Stack Bowls Three 0/100，首败分布于连续叠放阶段 move_index=1、2、5、6。Cabinet 100 个 seed 均记录 planner 空目标断言；pilot 在该异常路径没有进入最终右臂检查，因此 summary 的 stationary_successes=0 是未测得，不应解释为 0/100 实测静止成功。

所有五项输出均保存固定 100 条 seed 记录和六张视角图；质量评分各 5/6。规划指标仅由 plan_success 计算，视角遮挡不参与成功判定。相机位姿复核后，六个预设与 RoboTwin 原始相机定义一致。

Stack Bowls Three 的 seed 100 条已存在时，发布步骤被临时 index.lock 阻止。确认锁文件消失且无活跃进程后恢复发布，没有重复运行 seed；完成标记和六视角发布已写入，更新已推送到远端。
