# 2026-12-20 新增 handover_mic 左臂候选

- 时间：2026-12-20 22:40 CST。
- 范围：远程 BAAI-desktop `/home/user/Projects/EMIX`，根分支 `dev/ev-dg`；RoboTwin 子仓库分支 `emix`。
- 任务状态：seed 待测。retry21 最近一次完整结果门禁未见四项发布物；本轮未查看运行进程、tmux、日志或部分进度，未启动重叠测试。
- 语义变化（本轮 1/40）：源流程由一臂抓住麦克风、另一臂接手；候选改为左臂单独抓住麦克风并保持在原交接目标位。判据保留麦克风与夹爪接触、左夹爪闭合、功能点 z>0.92 m；移除接收臂闭合、原抓取臂打开及按左右位置判断交接侧。
- 初始化：麦克风模型 ID 保持随机选择 [0,4,5]，姿态及 y 范围不变；x 范围为 [-0.20,0.20]，包含中心 x=0，不再排除中心区，从而不按左右位置挑选活动臂。
- 代码：新增 `third_party/RoboTwin/envs/left/impl/handover_mic_centered_left.py`、六相机入口与配置；pilot 任务族检查改为48。
- 静态验证：`python -m py_compile` 通过；`LEFT50_RETEST_TASK=handover_mic python -u scripts/exp/left50/pilot.py --mode prepare` 成功，发现48项并解析六视角配置。未运行 seed，不计为达标。
- 当前新40计数：27/40 达标；13/40 未达标，拆分为4项已有完整结果但低于10/100、2项受限未测、7项候选已实现待测。
- 下一步：retry21 四项发布完整摘要及 `.complete` 后，根据其结果继续修改失败任务并启动下一批固定 seed 0–99；此前不启动重叠测试。
