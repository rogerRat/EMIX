# 2026-12-20 新增双瓶任务单左臂候选

- 时间：2026-12-20 22:28 CST。
- 范围：远程 BAAI-desktop `/home/user/Projects/EMIX`，根分支 `dev/ev-dg`；RoboTwin 子仓库分支 `emix`。
- 任务状态：两个候选均待 seed 测试。retry21 最近一次结果门禁检查中，四项均没有 `.complete`、摘要或 seed 明细；本轮未查看运行进程、tmux、日志或部分进度，未启动新 seed 测试。
- `pick_diverse_bottles` 语义变化：源流程两臂并行放置两种随机瓶；改为左臂依次抓取、放置并释放 bottle1，再处理 bottle2。保留瓶子数量、模型随机化、左右目标位姿和源 `check_success` 判据。
- `pick_dual_bottles` 语义变化：源流程两臂并行放置固定型号13和16的瓶子；改为左臂依次抓取、放置并释放两瓶。源初始化会同时打开左右夹爪，本候选只打开左夹爪，右臂保持空闲。保留两瓶型号、目标位姿和源 `check_success` 判据。
- 代码：新增 `third_party/RoboTwin/envs/left/impl/pick_bottles_centered_left.py`，两任务各六个相机入口与配置；`scripts/exp/left50/pilot.py` 任务族检查为45。
- 静态验证：`python -m py_compile` 通过；`LEFT50_RETEST_TASK=pick_diverse_bottles` 与 `pick_dual_bottles` 的 `--mode prepare` 均成功，pilot 发现45个任务族并解析六个相机配置。没有运行 seed，不能据此计为达标。
- 当前新40计数：27/40 达标；13/40 未达标，拆分为4项已有完整结果但低于10/100、5项受限未测、4项候选已实现待测（lift_pot、grab_roller、pick_diverse_bottles、pick_dual_bottles）。
- 本轮语义改动：2/40，具体见上方两任务说明。
- 下一步：定时检查只核对 retry21 的完整摘要和 `.complete`。上一批完整后，依据失败项继续修改并启动 seed 0–99；未完整时不重叠启动。
