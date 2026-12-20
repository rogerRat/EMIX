# 2026-12-20 新增 grab_roller 左臂候选

- 时间：2026-12-20 22:21 CST。
- 范围：远程 BAAI-desktop `/home/user/Projects/EMIX`，根分支 `dev/ev-dg`；RoboTwin 子仓库分支 `emix`。
- 任务状态：seed 待测。结果门禁检查时 retry21 的四项均没有 `.complete`、`summary.json` 或 `seeds.jsonl`；本次没有查看进程、tmux、运行日志或部分进度，也没有启动重叠测试。
- 代码：新增 `third_party/RoboTwin/envs/left/impl/grab_roller_centered_left.py`，六个相机包装器和对应 YAML；`scripts/exp/left50/pilot.py` 的发现数量改为 43。pilot 在短暂注册窗口接受 42 或 43 个任务族，避免当前 retry21 在重启进程时遇到任务数不匹配；最终状态为 43。
- 语义变化（本轮 1/40）：原任务由左右臂分别抓滚筒接触点0和1并共同抬升；候选仅由左臂抓接触点0并抬升。完成判据由左右夹爪闭合且滚筒 z>0.8 m 改为左夹爪闭合且滚筒 z>0.8 m。保留模型选择、x/y 采样范围、旋转范围及 0.85 m 抬升目标。
- 验证：`python -m py_compile` 通过；`LEFT50_RETEST_TASK=grab_roller python -u scripts/exp/left50/pilot.py --mode prepare` 成功，发现 43 个任务族并解析六视角配置。没有运行 seed，不能据此判断达标。
- 当前新40计数：27/40 达标；13/40 未达标，其中 4 项已有完整结果但低于 10/100、7 项仍受限未测、2 项（lift_pot、grab_roller）已实现但待测。该计数仅使用已完整发布的 seed 批次；retry21 无完整发布结果时不计入。
- 下一步：在下次定时检查中只核对 retry21 的完整摘要与 `.complete`；完整后按结果继续未达标任务，并提交固定 seed 0–99 测试；未完整时不重叠启动。
