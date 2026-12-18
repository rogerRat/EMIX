# Left50 验收口径与远端状态修正

- 检查时间：2026-12-19 00:03 CST
- 代号：left50/centered-v1
- 状态：41 个候选任务均有最新完整的 100-seed 记录和六视角画面；其中 33/41 达到规划成功 10/100 门槛。
- 远端：BAAI-desktop，项目 `/home/user/Projects/EMIX`，分支 `dev/ev-dg`；本次检查时没有存活的 left50 验收 runner。

## 修正

用户澄清 seed 成功率只反映规划程序是否成功。此前代码将规划结果、原任务 `check_success` 与右臂静止合并为一个成功条件，造成口径错误。现将 `scripts/exp/left50/pilot.py` 的 success 和 summary 改为只统计 `plan`；`original`、`stationary` 仍独立记录。`scripts/exp/left50/views.py` 将相机质量字段命名为 `camera_quality_passed`，避免和规划成功混淆。未修改相机位姿。

从各任务最新的完整批次 `seeds.jsonl` 重新生成 `summary-planning.json`。主表记录规划成功数、原判据数、右臂静止数与六视角质量分项。旧 summary、原 seed 文件和历史文档记录均保留。

## 实测结果与边界

- 候选任务：41/41 均有 seed 0–99；六个机位报告完整。
- 规划成功达到 10/100：33/41。
- 视角质量、物体像素占比与任务原谓词都不是规划 seed 成功门槛；这些是独立数据质量/任务判据指标。
- 多次改造任务按最新已完整发布视角的 retry 批次展示，旧批次均仍保留。跨代码版本的 retry 结果不能替代固定最终代码版本下的整批复验。

## 下一步

1. 对规划低于 10/100 的任务逐项分析 seed 失败类型和可达工作区，调整初始化或规划编排后以新 retry 编号重测 seed 0–99。
2. 检查六张相机输出的机位一致性与独立像素质量指标，不因遮挡改动预设机位。
3. 每完成一批同步实测文档并提交推送 `dev/ev-dg`。
