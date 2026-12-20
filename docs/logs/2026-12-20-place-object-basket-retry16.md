# place_object_basket retry16 多失败事件诊断

- 检查时间：2026-12-20 12:54 CST
- 上批 retry15：规划 0/100，源判据 0/100，右臂静止 93/100，六视角图 6/6，像素质量 5/6。
- 已有首败分布：`move_index=2` 放置 62/100，`move_index=1` 抬升 31/100，预抓取空目标异常 7/100。因 wrapper 会对放置失败进入恢复动作，而 pilot 只存首次失败，当前结果无法判断恢复后在哪里再次中断。
- 代码变更：pilot 对每次 `plan_success` 从 true 变 false 的 move 追加 `failure_actions`，同时保留兼容字段 `failure_action`；对精确空目标 AssertionError 也保存当时动作组。
- retry16 不改任务动作、布局、源谓词或相机；固定 seed 0–99，规划成功阈值 10/100。
- 输出：`outputs/left50/centered-v1-retry16/place_object_basket/`。
- 日志：`logs/left50-place-object-basket-retry16.log`。
- 启动：2026-12-20 13:21:08 CST 在 tmux `left50-basket16` 启动固定 seed 0–99；pilot 已输出 41 项配置及验收参数。
- 完成确认：2026-12-20 14:47 CST 定时快照。规划 0/100、源判据 0/100、右臂静止 93/100、六视角图 6/6、像素质量 5/6；`.complete` 已生成。
- 多事件结果：move2/place 首败 62 次，move1/lift 首败 31 次，预抓取空目标异常 7 次；93 个 fallback 事件均在 move3 再次规划失败。恢复目标范围 x [-0.1894, 0.00282]、y [-0.21548, -0.00552]、z [0.99199, 1.04357]。
- 修复：此前直接将篮子物体目标点作为末端位姿。RoboTwin `emix` commit `23bcc54` 已改为通过 `get_place_pose` 按当前 grasp 变换换算。
- 下一步：retry17 固定 seed 0–99 重测此恢复位姿修复，原 predicate 与相机保持不变。
