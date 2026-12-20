# 2026-12-20 retry21 launcher Conda 路径修复与重新提交

- 检查时间：2026-12-20 22:52 CST。
- 批次：`left50/diagnostic-retry21`，Place Shoe、Rotate QR Code、Stack Bowls Three、Put Object Cabinet，固定 seed 0–99。
- 根因证据：`scripts/temp/run_left50_retry21.sh` 使用 `set -euo pipefail`，却 source `/root/anaconda3/etc/profile.d/conda.sh`。远程用户为 `user`；该路径不可读，而 `/home/user/anaconda3/etc/profile.d/conda.sh` 可读，因此旧脚本在激活环境和启动 Python 之前退出。未查看或读取运行进程与日志。
- 修复：launcher 改为 source `/home/user/anaconda3/etc/profile.d/conda.sh`，设置无缓冲输出、RoboTwin `PYTHONPATH`、Vulkan ICD，并确保 `logs/` 存在。`bash -n` 通过；`emix-twin` 环境预检返回 Python 3.10.22。
- 重新提交：2026-12-20 22:53:24 CST，项目 tmux detached session `emix-left50-retry21-condafix`，命令入口 `bash scripts/temp/run_left50_retry21.sh`；tmux `new-session` 返回成功。提交后未查询 session、进程、日志或中间输出。
- 无代码与语义改动；本次仅修复启动路径并恢复同一批次。seed 结果待完整发布，门槛仍为每任务至少10/100。
- 下一步：在定时触发时只检查四个任务是否都发布 `.complete`、`summary.json` 和 `seeds.jsonl`；未完整时不启动重叠测试。
