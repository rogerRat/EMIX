# left50/centered-v1

最后修改：2026-12-16。

创建与更新 2026-12-15，BAAI-desktop，2026-12-15 00:29:18 首次启动，00:30:37 修复后重启。目标为保留原判据的桌面单左臂规划可行性。源任务清单见 ../contact-v1/exp.md。RoboTwin emix 1a48b4f，RTX 5060，emix-twin，SAPIEN 3.0.0b1，cuRobo 0.7.8，无训练。
使用 configs/scripts/left50.yaml，通过 python -u scripts/experiment.py left50 --mode prepare 核对 41 个任务的六个机位入口，再用 --mode run 执行。选 left_oppo_cam 做每任务 0 至 99 固定种子的专家规划，其他五个 cen_arm 机位共享同一几何和专家，入口核对不代表图像验收。输出 outputs/left50/centered-v1/<任务>/seeds.jsonl 及 summary.json。原任务 check_success、规划成功且右臂静止才记成功，初始化拒绝和不稳定计失败，系统错误中断并保留进度。每任务至少 10/100，调参后另开批次。固定背景，无杂物，双 Piper 间距 0.6 米，左基座居中，右臂移至 x=5 米。沿用源任务间距和相对位置约束，部分任务 y 范围扩至正负 0.15 米。按新物体碰撞体外包框检查 1.2 x 0.7 米桌面边界；采样范围还需实测调整。

|组别|数量|状态|
|---|---:|---|
|原示例|10|待复核原判据|
|接触任务|3|排队中|
|新增和适配|28|运行中|

## 单独列出的九项

- grab_roller、scan_object 要求双夹爪闭合。lift_pot 要求右 TCP 与锅把距离小于 0.03 米。隐藏且保持张开的右臂无法满足。
- handover_block、handover_mic 的真实交接需要另一臂。部分种子仅做末态可能通过，不计作交接实现。
- pick_diverse_bottles、pick_dual_bottles 要求两瓶在不同目标位置同时高于 0.89 米，暂无可行单夹爪方案，未证明绝对不可能。
- dump_bin_bigbin、put_bottles_dustbin 使用地面大桶，分别要求垃圾高度 0.13 至 0.25 米和瓶高 0.2 至 0.7 米，与要求所有桶在桌面上初始化冲突。不可归因为运动规划失败。

命令在项目根目录激活 emix-twin 后执行，设置 VK_ICD_FILENAMES=/etc/vulkan/icd.d/nvidia_icd.json 和 PYTHONPATH 为项目根目录。正式日志 logs/left50-3.log。 每小时远端续跑检查由 scripts/exp/left50/ensure_acceptance.sh 执行，使用 tmux 会话 left50-accept；定时器在整点运行。
