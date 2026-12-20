# 2026-12-20 Place Shoe 规划诊断准备

- 操作时间：2026-12-20 15:19 CST。
- 实验代号/批次：left50-centered/centered-v1-retry20/place_shoe（待启动）。
- 当前状态：对 retry15 已有结果完成布局统计；为下一批增加只读诊断元数据，尚未启动新 seed 批次。
- 当前依据：outputs/left50/centered-v1-retry15/place_shoe/summary-planning.json 记录规划 1/100、原判据 0/100、右臂静止 84/100、六视角质量 5/6。seed 52 是唯一规划成功样本，鞋 AABB 中心约 (0.144, -0.122) m。以 x 符号和 y=-0.125 m 分组，成功数分别为 0/23、0/30、0/24、1/23。单个成功样本不足以推断有效采样窗口。
- 修改：third_party/RoboTwin/envs/left/impl/place_shoe_centered_left.py 现在在 left50_layout 中写入鞋模型 ID、鞋初始位置和四元数、目标块位姿。没有变更物体采样、任务动作、相机位姿或成功判据。scripts/exp/left50/pilot.py 已记录导致 plan_success 转为 false 的动作组。
- 产物路径：既有结果 outputs/left50/centered-v1-retry15/place_shoe/；计划新批次 outputs/left50/centered-v1-retry20/place_shoe/，日志 logs/left50-place-shoe-retry20.log。
- 下一步：确认当前串行仿真批次结束后，用 LEFT50_RETEST_TASK=place_shoe LEFT50_RETEST_NUMBER=20 执行固定 seed 0–99 并生成六视角；依据失败动作阶段及布局统计决定是否改采样并重测。
