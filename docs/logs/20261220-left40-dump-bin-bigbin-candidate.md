# 2026-12-20 新增 dump_bin_bigbin 左臂候选

- 时间：2026-12-20 22:32 CST。
- 范围：远程 BAAI-desktop `/home/user/Projects/EMIX`，根分支 `dev/ev-dg`；RoboTwin 子仓库分支 `emix`。
- 任务状态：seed 待测。retry21 最近一次结果门禁检查时四项都没有 `.complete`、摘要或 seed 明细；本次未查看运行进程、tmux、日志或部分进度，也未启动重叠测试。
- 语义变化（本轮 1/40）：源任务在 table bin x<0 时左臂抓取并倾倒；x>=0 时右臂先搬到中间，再与左臂交接。候选对原采样范围内所有位置均由左臂抓接触点1，使用原左臂抬升与三次 pour_actions 倾倒序列；保持物体与垃圾采样、桶位范围、延时、源 `check_success` 不变。
- 单臂约束：源 `delay(6)` 会同时闭合左右夹爪。候选保留六秒稳定等待，但只给左夹爪发送当前值，右臂动作通道保持空置。
- 代码：新增 `third_party/RoboTwin/envs/left/impl/dump_bin_bigbin_centered_left.py`、六个相机入口及配置；pilot 任务族数更新为46。
- 静态验证：`python -m py_compile` 通过；`LEFT50_RETEST_TASK=dump_bin_bigbin python -u scripts/exp/left50/pilot.py --mode prepare` 成功，发现46个任务族且解析六个相机配置。没有运行 seed，不能据此计为达标。
- 当前新40计数：27/40 达标；13/40 未达标，其中4项已有完整结果但低于10/100、4项受限未测、5项候选已实现待测（lift_pot、grab_roller、pick_diverse_bottles、pick_dual_bottles、dump_bin_bigbin）。
- 下一步：下次定时检查只核对 retry21 四项完整摘要及 `.complete`；若完整，按失败结果继续开发并提交下一批 seed 0–99。未完整则不重叠启动。
