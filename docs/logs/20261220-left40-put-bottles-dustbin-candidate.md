# 2026-12-20 新增 put_bottles_dustbin 左臂候选

- 时间：2026-12-20 22:43 CST。
- 范围：远程 BAAI-desktop `/home/user/Projects/EMIX`，根分支 `dev/ev-dg`；RoboTwin 子仓库分支 `emix`。
- 任务状态：seed 待测；retry21 上次结果门禁仍无四项完整发布物，本轮没有查看进程、tmux、日志或部分进度，未启动重叠测试。
- 语义变化（本轮 1/40）：源任务对正 x 瓶子使用右臂抓取后再交给左臂；候选由左臂依序抓取三个瓶子，并在原左臂落瓶位释放。保留地面 dustbin、原落瓶姿态和坐标、三个固定瓶模型及原 `check_success` 终态条件。顺序放置及释放为单臂执行所需的流程变化。
- 初始化变化：瓶子 x 范围由[-0.25,0.30]改为对称的[-0.20,0.20]，y 范围仍为[0.03,0.23]，瓶间平面距离下限仍为0.13 m；保留原 table_xy_bias=[0.3,0]。load_actors 的 2 秒稳定等待只维持左夹爪，右夹爪通道为空。
- 代码：新增 `third_party/RoboTwin/envs/left/impl/put_bottles_dustbin_centered_left.py`、六视角入口和配置；pilot 任务族检查改为49。
- 静态验证：`python -m py_compile` 通过；`LEFT50_RETEST_TASK=put_bottles_dustbin python -u scripts/exp/left50/pilot.py --mode prepare` 成功，发现49项并解析六视角配置。未跑 seed，不计达标。
- 当前新40计数：27/40 达标；13/40 未达标，拆分为4项已有完整结果但低于10/100、1项受限未测、8项候选已实现待测。
- 下一步：仅在 retry21 四项发布完整摘要及 `.complete` 后启动固定 seed 0–99；此前不重叠提交。
