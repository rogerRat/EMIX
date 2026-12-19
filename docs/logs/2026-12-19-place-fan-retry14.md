# place_fan retry14 诊断记录

- 检查时间：2026-12-19 14:40:21 CST
- 任务批次：`centered-v1-retry14/place_fan`
- 历史 measured results：retry4 与 retry13 的规划成功均为 1/100；retry13 源判据 1/100、右臂静止 52/100。
- 分析：retry13 有 48 个 seed 报告 `target_pose cannot be None for move action.`，pilot 将其记为抓取规划没有预抓取位姿。历史 JSONL 的 bounds 不能区分 fan 型号和四元数，无法定位位置/朝向相关性。
- 代码变更：`PlaceFanCenteredLeft.load_actors` 记录 fan model id、fan 初始位置/四元数及 pad 位姿；`pilot.py` 将可选 `left50_layout` 写入每条 seed 记录。未改任务动作、采样范围、成功判据或相机。
- 计划运行：固定 seed 0–99，生成六视角。输出 `outputs/left50/centered-v1-retry14/place_fan/`，日志 `logs/left50-place-fan-retry14.log`。
- 状态：诊断代码待推送并启动；无 retry14 实测结果。
