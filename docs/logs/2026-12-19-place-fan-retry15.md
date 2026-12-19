# place_fan retry15 设计与执行记录

- 检查时间：2026-12-19 22:42:14 CST
- 批次：`centered-v1-retry15/place_fan`
- 问题：重试 4、13、14 的规划成功均为 1/100，需判断 fan 型号和初始朝向是否为主要限制因素。
- retry14 依据：型号 4 为 0/42，型号 5 为 1/58；唯一成功 seed 64 的 fan 初始四元数为 `[-0.283216, -0.283216, 0.647794, 0.647794]`。
- 方法：固定型号 5 和上述实测四元数；沿用 retry14 的相同随机抽样调用顺序和 fan/pad 位置范围，使固定 seed 的位置配对；动作、原判据、右臂行为与六个相机位姿不变。
- 主指标：规划成功至少 10/100；源判据、右臂静止、六视角文件数和像素质量分开记录。
- submodule 实现：RoboTwin `emix` commit `5b4f714`，已推送。
- 输出路径：`outputs/left50/centered-v1-retry15/place_fan/`。
- 日志路径：`logs/left50-place-fan-retry15.log`。
- 启动：2026-12-19 22:42:11 CST 在 tmux `left50-fan15` 启动；22:42:14 pilot 已输出 41 个任务配置、100 seed 参数。
- 完成确认：2026-12-20 00:46 CST 定时快照。规划成功 26/100（0.26，达标）；源判据 19/100；右臂静止 86/100；六张相机图 6/6；像素质量 5/6。`summary.json` 为 `planning_passed=true`，`.complete` 存在。图像指标独立记录。
- 相机质量分布：除 `cen_arm_front_cam` 未过像素质量阈值外，其余五个视角通过；六张固定机位图均已生成。相机姿态未改。
- 输出：`outputs/left50/centered-v1-retry15/place_fan/`。
