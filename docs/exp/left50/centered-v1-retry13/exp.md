# left50/centered-v1-retry13

## 基础信息

- 批次代号：`left50/centered-v1-retry13`；任务：`place_fan`。
- 问题：此轮单臂中心基座布局调整能否使固定 100 seeds 中至少 10 次同时通过规划、源任务判据及右臂静止检查。
- 范围：只测本行任务。其余八项待改任务不在本批运行；旧十项严格复用原实现，不覆盖、不重开发。
- 目标与假设：左臂基座位于桌面中心 x=0；按下表采样；达到至少 10/100。
- 文档日期：2026-12-18。实际启动时间：待 runner 提交后填写。提交状态：代码与实验记录准备完成，等待 seed 批次启动。

## 模型、机器人与环境

这是 RoboTwin 仿真专家规划验收，不涉及模型训练。远端 `BAAI-desktop`，项目 `/home/user/Projects/EMIX`；Conda `emix-twin`、Python 3.10.22、RTX 5060、SAPIEN 3.0.0b1、cuRobo 0.7.8。机器人 Piper；左臂为活动臂，中心批次左臂基座 x=0，右臂移出视野并保持静止；相机配置 `left_oppo_cam`。

## 初始化和方法

| 项目 | 规则 | 状态 |
|---|---|---|
| 任务采样 | Fan x 取 [0.03,0.08] 或 [-0.08,-0.03]；Pad 在同侧取 [0.18,0.20] 或 [-0.20,-0.18]。Fan y 为 [-0.15,-0.10]，Pad y 与 Fan 相差不超过 0.02 m，Fan yaw 仍在 [0,2π] 随机。新增专用布局开关，不改变源任务默认初始化。 | 本轮实现 |
| 任务流程 | 保留左臂抓 Fan 并对齐放置的流程及源任务判据。 | 按已告知方案实施 |
| seed 与试次数 | seed 0–99，100 次 | 固定 |
| 其它随机量 | 沿用原任务已有模型 ID、姿态/颜色随机规则；除表中明确改变不增加额外变化 | 固定 |

## 评估方案

每个 seed 单独初始化场景并执行专家动作。主指标为完整成功次数 / 100；成功必须同时满足 `plan=true`、原任务 `check_success=true`、`right_arm_stationary=true`。验收线 10/100。辅助指标报告 planning 成功数、源任务判据成功数、右臂静止数、planner_error 与初始化拒绝数。配置来自 `configs/scripts/left50.yaml`：camera=`left_oppo_cam`、seeds=100、minimum_successes=10、heartbeat_seconds=30、`need_plan=true`、`save_data=false`、`embodiment_dis=0.6`、`dual_arm_embodied=false`。基线 seed 文件保留在原输出目录，不覆盖。

## 执行细节

- 实现提交：RoboTwin emix 0ec504c。
- 队列提交：主仓库 detached runner 于 2026-12-18 05:12:56 CST 启动，session 为 left50-center-retests-11-19。
- 实现：`third_party/RoboTwin/envs/left/impl/place_fan_centered_left.py; third_party/RoboTwin/envs/place_fan.py`。
- 入口：`scripts/exp/left50/pilot.py --mode run`。
- 单项命令：`LEFT50_RETEST_TASK=place_fan LEFT50_RETEST_NUMBER=13 python -u scripts/exp/left50/pilot.py --mode run`。
- 聚合 runner：`scripts/exp/left50/run_centered_retests_11_19.sh`，retry11–retry19 顺序串行。
- 输出：`outputs/left50/centered-v1-retry13/place_fan/`，含 `seeds.jsonl`、`summary.json` 和 `views/`；运行日志 `logs/left50-centered-retests-11-19.log`。

## 决策确认

用户明确授权按已告知方案更改非旧十任务的初始化或流程，并要求逐项告知。旧十项源码与结果不在本轮修改范围。本任务的初始化调整已按此前逐项告知的方案执行。
