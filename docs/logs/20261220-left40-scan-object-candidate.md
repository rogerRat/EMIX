# 2026-12-20 新增 scan_object 左臂候选

- 时间：2026-12-20 22:46 CST。
- 范围：远程 BAAI-desktop `/home/user/Projects/EMIX`，根分支 `dev/ev-dg`；RoboTwin 子仓库分支 `emix`。
- 任务状态：候选已实现、seed 待测。retry21 最近完整结果门禁未见四项发布物；本轮未查询进程、tmux、日志或部分输出，未启动重叠测试。
- 语义变化（本轮 1/40）：源流程左右臂同时抓住 scanner 和 tea box；候选将 tea box 静置在桌面，由左臂持 scanner 对准扫描。判据保留源 scanner-to-object 投影误差、法向距离0<d<0.07 m，保留左夹爪闭合要求；移除右夹爪闭合要求。
- 初始化：scanner 和 tea box 的 x 范围均为[-0.15,0.15]；y 范围分别为[-0.15,-0.05]与[-0.05,0.10]；配对采样至少相隔0.16 m。物体设为静态，避免扫描接触时滑动。
- 代码：新增 `third_party/RoboTwin/envs/left/impl/scan_object_centered_left.py`、六相机入口和配置；pilot 任务族检查改为50。
- 静态验证：`python -m py_compile` 通过；`LEFT50_RETEST_TASK=scan_object python -u scripts/exp/left50/pilot.py --mode prepare` 成功，发现50项并解析六视角配置。未运行 seed，不计为达标。
- 当前新40计数：27/40 达标；13/40 未达标，其中4项已有完整结果但低于10/100、9项候选已实现待测。9项待测清单见 `docs/SingleArmTaskDev.md` 顶部。
- 下一步：仅当 retry21 四项都有完整摘要和 `.complete` 后，才按结果提交下一批固定 seed 0–99。此前不重叠启动。
