# 2026-12-20 新增 handover_block 左臂候选

- 时间：2026-12-20 22:37 CST。
- 范围：远程 BAAI-desktop `/home/user/Projects/EMIX`，根分支 `dev/ev-dg`；RoboTwin 子仓库分支 `emix`。
- 任务状态：seed 待测。retry21 最近结果门禁未见四项完整发布标记；本轮未查看运行进程、tmux、日志或部分进度，也未启动重叠测试。
- 语义变化（本轮 1/40）：源流程左臂抓箱并放到中间，另一臂接过后放入目标箱；候选由左臂抓取、经同一中间位继续放到同一目标箱，不执行双臂交接。保留原源 `check_success` 目标箱位置判据。
- 初始化变化：原箱体 x[-0.25,-0.05]、y[0,0.25]，目标 x[0.1,0.25]、y[0.15,0.2]；候选箱体 x[-0.15,0.15]、y[-0.10,0.12]，目标 x/y 各为[-0.15,0.15]，并以 0.18 m 平面间距拒绝重叠样本。左右范围均围绕左臂基座 x=0。
- 代码：新增 `third_party/RoboTwin/envs/left/impl/handover_block_centered_left.py`、六个视角包装器和配置；pilot 任务族检查改为47。
- 静态验证：`python -m py_compile` 通过；`LEFT50_RETEST_TASK=handover_block python -u scripts/exp/left50/pilot.py --mode prepare` 成功，发现47项且解析六视角配置。未运行 seed，不计为达标。
- 当前新40计数：27/40 达标；13/40 未达标，拆分为4项已有完整结果但低于10/100、3项受限未测、6项已实现待测（lift_pot、grab_roller、pick_diverse_bottles、pick_dual_bottles、dump_bin_bigbin、handover_block）。
- 下一步：只在 retry21 四项全部发布完整摘要和 `.complete` 后启动下一批固定 seed 0–99；当前不重叠提交。
