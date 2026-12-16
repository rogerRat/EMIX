# 2026-12-16 20:30:55 CST 单次串行验收已提交

- 批次：`left50/centered-v1-retry2`。
- 任务：`hanging_mug`、`place_bread_skillet`、`place_can_basket`、`place_dual_shoes`，各固定 seed 0–99。
- 提交：远端 tmux 会话 `left50-approved-retests`；提交后只确认会话已建立，不读取运行进度。
- 队列：先等待现有 `left50-accept` 会话退出，调用 `scripts/exp/left50/resume.sh` 补齐基础批次，再按上述顺序依次验收。不是 cron，不做周期巡检。
- 结果路径：`outputs/left50/centered-v1-retry2/<task>/`；运行日志：`logs/left50-approved-retests.log`。
- 验证：相关 Python 文件 `py_compile` 通过，队列脚本 `bash -n` 通过。提交时尚未产生新 seed 结果。
