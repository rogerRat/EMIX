# 2026-12-16 19:56 CST left50 数值修复后续跑

- 批次：`left50/centered-v1`。
- RoboTwin 子模块已提交 `6cbef8d`，EMIX 进度与代码记录已提交 `f52bc37`。
- 在 `emix-twin` 中手动调用 `bash scripts/exp/left50/ensure_acceptance.sh`，确认 `left50-accept` tmux 会话建立，日志写入 `logs/left50-resume.log`。最后可见快照为 `place_object_scale` 88/100、10 次通过固定判据；续跑从 seed 88 开始。
- cron 已移除，不会自动检查或重复启动。仅做一次会话建立确认，启动后不轮询。
- 本轮未修改任务目标、判据、场景内容或动作顺序。后续若需修改，先单独向用户说明具体差异并等待知情确认。
