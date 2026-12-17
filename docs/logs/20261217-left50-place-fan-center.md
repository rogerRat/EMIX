# 2026-12-17 21:01:44 CST place_fan Pad 中心范围调整

- 依据：归档 `place_fan` 结果 2/100 固定判据成功、2/100 规划成功、36 条 planner_error。
- 变更：仅适配器在初始化前向源任务提供 `CENTERED_WIDE_WORKSPACE.x`；源初始化保持正负侧对称，将 Pad x 收至 [0.15,0.20] / [-0.20,-0.15]。Fan 位置、y 范围、任务动作和原判据未变。源默认路径未传该范围时保持原行为。
- 验收：retry4 固定 seed 0–99，输出 `outputs/left50/centered-v1-retry4/place_fan/`，串行排在 retry3 后。
- 不设置 cron；不轮询。
