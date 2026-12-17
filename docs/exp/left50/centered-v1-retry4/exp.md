# left50/centered-v1-retry4

## 基础信息

- 代号：`left50/centered-v1-retry4`
- 问题：将 Fan 放置目标收进以左臂基座 x=0 为中心的共享工作区后，左臂能否提高规划成功率并满足源末态。
- 任务：仅 `place_fan`，不属于既有十项。
- 目标：固定 seed 0–99，成功至少 10/100；成功条件为规划成功、源 `check_success` 成立、右臂全程静止。
- 方法：Fan 初始化仍沿用源位置 x `[-0.10,0.10]`、y `[-0.15,-0.05]`；Pad 仍按 Fan 正负侧对称采样，x 从 `[0.15,0.25]` / `[-0.25,-0.15]` 收至 `[0.15,0.20]` / `[-0.20,-0.15]`，y 保持 `[-0.15,-0.05]`。动作顺序和源成功判据不变。
- 决策依据：归档版本固定判据成功 2/100，规划成功 2/100，36 条 planner_error；本次只测试将 Pad 目标收进既有十项验证过的 x 中心工作区这一假设。
- 创建时间：2026-12-17；代码已改，等待串行验收；暂无新指标。
- 环境：远程 `BAAI-desktop`，项目 `/home/user/Projects/EMIX`，Conda `emix-twin`，RTX 5060，SAPIEN 3.0.0b1，cuRobo 0.7.8。

## 执行

- 入口：`scripts/exp/left50/pilot.py --mode run`。
- 串行脚本：`scripts/exp/left50/run_place_fan_retest.sh`，排在 `move_stapler_pad` retry3 后。
- 命令：`LEFT50_RETEST_TASK=place_fan LEFT50_RETEST_NUMBER=4 python -u scripts/exp/left50/pilot.py --mode run`。
- 输出：`outputs/left50/centered-v1-retry4/place_fan/`；日志：`logs/left50-place-fan-retest.log`。
- 保持 seed 0–99、六视角检查和三项固定成功条件；结果不覆盖旧数据。
- 不设置 cron；提交后不轮询进度。

## 决策确认

用户已明确要求以 x=0 的左臂基座为中心，参照既有十项构建新任务范围。此处只缩小 Pad 的正负对称 x 范围；不采用只采原任务左侧的方式。

## 2026-12-18 结果状态更正

该批实际运行于 2026-12-17 22:00:49 CST 至 2026-12-17 22:02:04 CST。完整成功 1/100，未达到 10/100 验收线。逐 seed 指标及失败分解见同目录 `results.md`。
