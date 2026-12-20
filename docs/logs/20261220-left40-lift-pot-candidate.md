# 2026-12-20 新增 lift_pot 左臂候选

- 时间：2026-12-20 22:13 CST。
- 范围：远程 BAAI-desktop `/home/user/Projects/EMIX`，根分支 `dev/ev-dg`；RoboTwin 子仓库分支 `emix`。
- 任务状态：seed 待测。前次记录 retry21 已启动；本次没有检查其进程、日志或部分输出，也没有确认其完成状态，因此没有启动重叠 seed 测试。
- 代码：新增 `third_party/RoboTwin/envs/left/impl/lift_pot_centered_left.py`，以及六个既有相机变体包装器和对应 YAML 配置；更新 `scripts/exp/left50/pilot.py` 的候选任务数检查，从 41 改为 42。旧十项实现没有修改。
- 语义变化（1/40）：源任务由左右臂分别抓锅两侧并共同抬升；新候选只由左臂抓接触点 0 并抬升。候选判据检查锅高于 0.82 m、直立程度大于 0.8、左臂 TCP 到接触点 0 小于 0.03 m，移除右臂接触条件。锅模型、约 0.88 m 抬升目标、直立要求及中心小范围初始化保留。
- 提交：RoboTwin `1f97fd4`（分支 `emix`）；EMIX `81b3e8b`（分支 `dev/ev-dg`）。
- 静态验证：`python -m py_compile` 通过；远程 `LEFT50_RETEST_TASK=lift_pot python -u scripts/exp/left50/pilot.py --mode prepare` 成功，发现 42 个任务族且解析六个相机配置。未运行 seed，不能据此判定达标。
- 当前 40 项状态：27 达标；13 未达标（4 项已有完整 seed 结果未达标，8 项仍受限未测，1 项 lift_pot 候选待测）。
- 下一步：下次定时检查只核对 retry21 四项是否都已发布完整摘要及 `.complete`；若完整，按结果安排下一批固定 seed 0–99；若未完整，则不启动重叠测试。新测试启动后停止查询。
