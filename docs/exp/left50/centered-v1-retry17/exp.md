# left50/centered-v1-retry17

## 基础信息

- 批次代号：`left50/centered-v1-retry17`；任务：`put_object_cabinet`。
- 问题：此轮单臂中心基座布局调整能否使固定 100 seeds 中至少 10 次同时通过规划、源任务判据及右臂静止检查。
- 范围：只测本行任务。其余八项待改任务不在本批运行；旧十项严格复用原实现，不覆盖、不重开发。
- 目标与假设：左臂基座位于桌面中心 x=0；按下表采样；达到至少 10/100。
- 文档创建时间：2026-12-18。队列批次已经完成；具体启动时刻未保留，完成证据见 results.md。

## 模型、机器人与环境

这是 RoboTwin 仿真专家规划验收，不涉及模型训练。远端 `BAAI-desktop`，项目 `/home/user/Projects/EMIX`；Conda `emix-twin`、Python 3.10.22、RTX 5060、SAPIEN 3.0.0b1、cuRobo 0.7.8。机器人 Piper；左臂为活动臂，中心批次左臂基座 x=0，右臂移出视野并保持静止；相机配置 `left_oppo_cam`。

## 初始化和方法

| 项目 | 规则 | 状态 |
|---|---|---|
| 任务采样 | 柜体 x 在 [-0.05,0.05]、y=0.075；物体 x 在 [-0.20,-0.15] 或 [0.15,0.20] 镜像采样，y 为 [-0.15,-0.10]。该版本没有显式设置柜体关节状态。 | 本轮实现 |
| 任务流程 | 左臂抓取物体、抬升并尝试放入柜内，然后张开夹爪；本版本没有抓柜把手或拉抽屉。保留源任务判据与右臂静止检查。 | 按该版 wrapper 执行 |
| seed 与试次数 | seed 0–99，100 次 | 固定 |
| 其它随机量 | 沿用原任务已有模型 ID、姿态/颜色随机规则；除表中明确改变不增加额外变化 | 固定 |

## 评估方案

每个 seed 单独初始化场景并执行专家动作。主指标为规划成功次数 / 100，按 seeds.jsonl 的 plan 字段计算；原任务 check_success、右臂静止、初始化拒绝数和 planner_error 独立报告，不参与规划门槛。验收线 10/100。配置来自 configs/scripts/left50.yaml：camera=left_oppo_cam、seeds=100、minimum_successes=10、heartbeat_seconds=30、need_plan=true、save_data=false、embodiment_dis=0.6、dual_arm_embodied=false。

## 执行细节

- 实现提交：RoboTwin emix 0ec504c。
- 队列提交：主仓库 detached runner 于 2026-12-18 05:12:56 CST 启动，session 为 left50-center-retests-11-19。
- 实现：`third_party/RoboTwin/envs/left/impl/put_object_cabinet_centered_left.py`。
- 入口：`scripts/exp/left50/pilot.py --mode run`。
- 单项命令：`LEFT50_RETEST_TASK=put_object_cabinet LEFT50_RETEST_NUMBER=17 python -u scripts/exp/left50/pilot.py --mode run`。
- 聚合 runner：`scripts/exp/left50/run_centered_retests_11_19.sh`，retry11–retry19 顺序串行。
- 输出：`outputs/left50/centered-v1-retry17/put_object_cabinet/`，含 `seeds.jsonl`、`summary.json` 和 `views/`；运行日志 `logs/left50-centered-retests-11-19.log`。

## 决策确认

用户明确授权按已告知方案更改非旧十任务的初始化或流程，并要求逐项告知。旧十项源码与结果不在本轮修改范围。文件柜预开抽屉并跳过手动拉抽屉属于已明确告知的流程调整。


## 2026-12-20 方法核对

对本批执行所用 RoboTwin commit 0ec504c 的 wrapper 复核后，未发现设置柜体关节到 [0.6,0,0] 的代码；先前方案表关于“预先打开抽屉”的描述错误，已按实际 wrapper 更正。当前批次检验的是直接放物流程，不能据此声称完成原任务的开抽屉动作。后续诊断批次将用左臂先抓把手并拉抽屉四次，再抓物体放入；源谓词与相机不变。


## 2026-12-20 追加 Basket 实验范围

Place Object Basket 使用同一 retry17 输出根目录下独立 task 子目录运行 seed 0–99。其左臂动作和随机布局见 third_party/RoboTwin/envs/left/impl/place_object_basket_centered_left.py；运行时点、失败阶段、目标高度范围及六视角实测结果见 results.md 与 docs/logs/20261220-left50-basket-retry17-final.md。
