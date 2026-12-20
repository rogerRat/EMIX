# move_stapler_pad retry13 诊断记录

- 检查时间：2026-12-20 00:46 CST
- 批次：`centered-v1-retry13/move_stapler_pad`
- 上一轮实测：retry12 固定 seed 0–99，规划 0/100，源判据 0/100，右臂静止 90/100，六视角质量 5/6；90 条返回 planning false，10 条出现 `target_pose cannot be None for move action.`，未保存首个失败动作组。
- 代码变更：单臂包装器在布局加载后记录 Stapler 型号、Stapler 初始位姿和 Pad 初始位姿；pilot 已支持把 `left50_layout` 写入 seed JSONL。初始化、规划动作、源判据、采样范围和相机位姿保持不变。
- 方法：固定 seed 0–99，记录规划成功率和首个失败动作；不以原判据、右臂静止或相机质量替代主指标。阈值为 10/100。
- 输出路径：`outputs/left50/centered-v1-retry13/move_stapler_pad/`。
- 日志路径：`logs/left50-move-stapler-retry13.log`。
- 启动：2026-12-20 00:50:53 CST，在 tmux `left50-stapler13` 运行。pilot 已输出 41 项配置及 100 seed 参数；启动时尚无实测结果。
- 完成：固定 seed 0–99 的规划 0/100，源判据 0/100，右臂静止 90/100，六视角图 6/6，像素质量 5/6。
- 失败分布：`move_index=2` 的放置规划 88 次；`move_index=0`/`1` 各 1 次；预抓取空目标异常 10 次。放置失败行中 69/88 的末端放置 z 低于桌面高度 0.741 m。各 stapler model 0–6 都出现放置失败。
- 定位：wrapper 的放置目标 frame `[0.5, 0.5, 0.5, 0.5]` 与源专家 frame `[0.707, 0, 0, 0.707]` 不同。已恢复源专家 frame，submodule commit `c1ec161` 已推送；原谓词、位置初始化和相机未改。
- 下一步：retry14 固定 seed 0–99 重测上述目标 frame 修复。
