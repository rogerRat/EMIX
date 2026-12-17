# left50/centered-v1-retry3

## 基础信息

- 代号：`left50/centered-v1-retry3`
- 要回答的问题：将 `move_stapler_pad` 的物体与目标初始化收进已验证的中心基座工作区后，能否提升左臂规划通过率并保留源末态。
- 测试任务：仅 `move_stapler_pad`，不属于先前十项任务。
- 目标：固定 seed 0–99，至少 10/100 成功；成功要求规划成功、源 `check_success` 成立、右臂全程静止。
- 实验设计：左臂基座固定在桌面中心 x=0；Stapler x 采样改用 `CENTERED_WIDE_WORKSPACE` 的 [-0.20,0.20]，y 保持 [-0.15,0.15]；Pad 按 Stapler 的正负侧采样，x 分别为 [0.05,0.20] 或 [-0.20,-0.05]，y 同为 [-0.15,0.15]。保留两者至少 0.10 m 间距、原姿态随机化、动作流程和源成功判据。
- 创建/更新时间：2026-12-17；代码已改，等待串行验收；无新指标。
- 环境：远程 `BAAI-desktop`，项目 `/home/user/Projects/EMIX`，Conda `emix-twin`，RTX 5060，SAPIEN 3.0.0b1，cuRobo 0.7.8。

## 运行和输出

- 入口：`scripts/exp/left50/pilot.py --mode run`，由 `scripts/exp/left50/run_move_stapler_retest.sh` 在 Hanging Mug 批次结束后串行启动。
- 命令：`LEFT50_RETEST_TASK=move_stapler_pad LEFT50_RETEST_NUMBER=3 python -u scripts/exp/left50/pilot.py --mode run`。
- 输出：`outputs/left50/centered-v1-retry3/move_stapler_pad/`；日志：`logs/left50-move-stapler-retest.log`。
- 只运行该任务，不创建旧十项任务的新实现，不覆盖旧 seed 文件；本批完成后写根 `.complete`。
- 无 cron；提交后不轮询运行进度。

## 决策确认

用户已明确要求所有新任务按左臂实际基座 x=0 构建中心工作区，并以既有十项为类比基准。此批将既有 Stapler/Pad 对称范围从 x ±0.25 收入共同范围 x ±0.20，不采用单侧采样；任务动作和源成功判据不变。

## 2026-12-18 结果状态更正

该批实际运行于 2026-12-17 21:54:58 CST 至 2026-12-17 21:56:21 CST。完整成功 0/100，未达到 10/100 验收线。逐 seed 指标及失败分解见同目录 `results.md`。
