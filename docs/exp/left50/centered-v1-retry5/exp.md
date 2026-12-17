# left50/centered-v1-retry5

## 基础信息

- 批次代号：`left50/centered-v1-retry5`
- 要回答的问题：将 `place_object_basket` 的物体和篮子初始化改为以 x=0 的左臂基座为中心、左右镜像采样后，左臂的单臂专家能否完成原任务。
- 目标：seed 0–99 中至少 10 次同时满足规划成功、源 `check_success` 成立、右臂保持静止。
- 上一批次依据：`outputs/left50/centered-v1/place_object_basket/summary.json` 记录成功 0/100、规划成功 0/100、右臂静止 82/100；`seeds.jsonl` 中 18 个 seed 进入 `planner_error`，其余 82 个规划失败。
- 创建/修改时间：2026-12-17；RoboTwin 任务代码提交 `5f54e12`。运行器于 2026-12-17 21:42:38 CST 提交为 detached 串行任务。
- 环境：远程 `BAAI-desktop`，项目 `/home/user/Projects/EMIX`，Conda `emix-twin`，RTX 5060；SAPIEN 3.0.0b1、cuRobo 0.7.8。主入口和公共评估协议沿用 `left50/centered-v1`。

## 本批唯一方法

| 参数 | 设置 | 状态 |
|---|---|---|
| 活动手臂 | 固定左臂；右臂移出桌面视野并保持静止 | 沿用既有单臂适配 |
| 左臂基座 | x=0；场景按中心批次补偿 | 沿用既有配置 |
| 镜像侧 | `object_side` 等概率取 -1 或 +1 | 新实现 |
| 物体 x | 左侧 `[-0.20,-0.17]`；右侧 `[0.17,0.20]` | 新实现 |
| 篮子 x | 物体在左侧时 `[0,0.04]`；物体在右侧时 `[-0.04,0]` | 新实现，与物体成镜像相对布局 |
| 物体 y 与姿态 | y `[-0.10,0.10]`；沿用原四元数及原随机旋转范围 | 沿用 |
| 篮子 y 与姿态 | y `[-0.08,-0.05]`；沿用原四元数 | 沿用 |
| 物体与篮子资产 | 沿用原模型类别、模型 ID 随机选择及质量 | 沿用 |
| 专家动作 | 左臂抓物体、抬升、放入篮子、松爪，再由同一左臂抓篮子并提起 | 沿用本适配器；本批未改流程 |
| 成功判据 | 源 `place_object_basket.check_success`、规划成功、右臂静止三项同时为真 | 沿用 |
| Seed/验收线 | 0–99；至少 10/100 | 固定 |

x 采样在左、右两侧等概率镜像，不裁切为源任务的单一“左侧分支”。物体和篮子都位于以左臂基座 x=0 为中心的共享 `CENTERED_WIDE_WORKSPACE` 内。既有十项任务没有修改、覆盖或重新开发。

## 执行与输出

- 任务实现：`third_party/RoboTwin/envs/left/impl/place_object_basket_centered_left.py`
- 运行器：`scripts/exp/left50/run_place_object_basket_retest.sh`
- 运行命令：`LEFT50_RETEST_TASK=place_object_basket LEFT50_RETEST_NUMBER=5 python -u scripts/exp/left50/pilot.py --mode run`
- 输出：`outputs/left50/centered-v1-retry5/place_object_basket/`；逐 seed 结果为 `seeds.jsonl`，摘要为 `summary.json`。
- 日志：`logs/left50-place-object-basket-retest.log`。
- 排程：已依次创建 `left50-hanging-retest`、`left50-move-stapler-retest`、`left50-place-fan-retest`、`left50-place-object-basket-retest` 四个 detached tmux 会话。retry5 等待前三项会话退出后运行；无 scheduler 或 cron。每个程序启动后脱手运行，不做循环轮询。
- 运行前当前结果尚未生成；首次 seed 统计应在任务完成后从落盘摘要读取。

## 决策确认

用户已授权围绕中心基座改造非既有十项任务，并明确要求任何任务内容/流程变化均须告知。2026-12-17 已告知本批具体 x 采样与流程设置；本批只改 `place_object_basket` 初始化分布，左臂单臂流程和成功判据不变。既有十项任务保持原始左臂实现并严格复用。

## 2026-12-18 结果状态更正

该批实际运行于 2026-12-17 22:06:24 CST 至 2026-12-17 22:07:44 CST。完整成功 0/100，未达到 10/100 验收线。逐 seed 指标及失败分解见同目录 `results.md`。
