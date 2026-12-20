# move_stapler_pad retry14 修复与验收

- 检查时间：2026-12-20 01:30 CST
- 问题：retry13 规划 0/100。88/100 个 seed 首次失败在 place_actor；69/88 个末端放置 z 低于桌面。centered wrapper 使用的 pad target quaternion 与源任务不同。
- 修复：wrapper 的 pad target quaternion 恢复为源专家 `[0.707, 0, 0, 0.707]`。RoboTwin `emix` commit `c1ec161` 已推送。
- 保持：源 `check_success`、seed 0–99、左右对称位置范围、随机姿态、七种 stapler 型号和六个 preset camera pose。
- 验收：规划成功阈值 10/100；源谓词、右臂静止、视角图数量和像素质量分别报告，不混入主指标。
- 输出：`outputs/left50/centered-v1-retry14/move_stapler_pad/`。
- 日志：`logs/left50-move-stapler-retry14.log`。
- 启动：2026-12-20 09:25:43 CST，在 tmux `left50-stapler14` 启动固定 seed 0–99。pilot 输出 41 项任务配置及验收参数；启动时无 seed 实测结果。
- 完成确认：2026-12-20 09:59 CST 定时快照。规划成功 37/100（通过），源判据 37/100，右臂静止 90/100，六视角图 6/6，像素质量 5/6；`.complete` 已生成。结果在 `outputs/left50/centered-v1-retry14/move_stapler_pad/summary.json`。
- 结论：使用源专家 target frame 的这批达到规划阈值，原判据也有 37 个 seed 为真。相机像素质量仍独立统计。
