# left50/centered-v1-retry2

## 基础信息

- 代号：`left50/centered-v1-retry2`
- 要回答的问题：采用十项任务验证过的中心基座和共享工作区后，Hanging Mug 的竖直 Rack 是否可由左臂可靠挂杯。
- 测试范围：仅 `hanging_mug`。`place_bread_skillet`、`place_can_basket`、`place_dual_shoes` 均属于既有十项任务，已从本批取消并恢复原实现；本批不覆盖或重测它们。
- 目标：固定 seed 0–99，至少 10/100 成功；成功定义为规划成功、原任务 `check_success` 成立、右臂全程静止。
- 假设：左臂基座位于桌面中心 `x=0`；Mug 与 Rack 使用旧十项中心工作区范围 `x=[-0.20,0.20]`、`y=[-0.15,0.15]`；竖直 Rack 的底面可贴桌，左臂可触达挂杯功能点。
- 创建/更新时间：2026-12-16；单项串行验收已排队，尚无新 seed 结果。
- 环境：远程 `BAAI-desktop`，项目 `/home/user/Projects/EMIX`，Conda `emix-twin`，RTX 5060，SAPIEN 3.0.0b1，cuRobo 0.7.8。其余机器人、相机和成功判据沿用 `left50/centered-v1`。

## 初始化和动作

| 对象/方法 | 设置 | 状态 |
|---|---|---|
| 左臂基座 | 使用 `left_task_base.py` 中的中心批次补偿，基座 x=0；右臂移出视野并保持静止 | 已有配置 |
| Mug | `039_mug`，model_id 0；位置在 `CENTERED_WIDE_WORKSPACE`，即 x `[-0.20,0.20]`、y `[-0.15,0.15]`；姿态沿用现有四元数 `[0.707,0.707,0,0]` | 已修改 |
| Rack | `040_rack` 静态；位置使用同一中心工作区；四元数 `[0.70710678,0.70710678,0,0]` 将局部 +Y 轴转为世界 +Z；原点 z=`0.741 m`，模型局部底面位于 y=0，因此底面贴桌 | 已修改，仿真待验 |
| 物体间距 | Mug 与 Rack 的 x-y 中心距至少 `0.16 m`，最多采样 128 次 | 保持 |
| 专家流程 | 左臂直接抓 Mug、抬升、对齐 Rack 功能点 0 放置并撤离；保留源 `hanging_mug.check_success` 与右臂静止判据 | 已有授权 |

## 运行和输出

- 入口：`scripts/exp/left50/pilot.py --mode run`，由 `scripts/exp/left50/run_hanging_mug_retest.sh` 在前置 left50 队列退出后提交。
- 运行命令：`LEFT50_RETEST_TASK=hanging_mug LEFT50_RETEST_NUMBER=2 python -u scripts/exp/left50/pilot.py --mode run`。
- 输出：`outputs/left50/centered-v1-retry2/hanging_mug/`；日志：`logs/left50-hanging-retest.log`；批次标记仅在该项完成后创建。
- seed 0–99，100 次，验收门槛 10 次。结果不覆盖旧批次。
- 不设置 cron，不轮询运行进度。此前包含三项旧十任务的队列已取消。

## 决策确认

用户明确要求：左臂基座位于桌面中心 x=0，所有新任务的初始化范围围绕真实左臂基座构建；已有十项任务严格复用原实现。Hanging Mug 的竖直 Rack 和挂杯流程已获授权。三项旧十任务的误改已回退，不在本批重测。

## 2026-12-18 结果状态更正

该批实际运行于 2026-12-17 21:48:06 CST 至 2026-12-17 21:49:38 CST。完整成功 0/100，未达到 10/100 验收线。逐 seed 指标及失败分解见同目录 `results.md`。
