# 2026-12-17 left50 下一轮代码与运行提交

- 检查时间：2026-12-17 21:32 CST；任务提交时间：2026-12-17 21:42:38 CST。
- 批次：`left50/centered-v1-retry2` 至 `left50/centered-v1-retry5`。
- 结果快照：`outputs/left50/centered-v1/.complete` 存在；41 个任务目录各有 100-seed `summary.json`。`place_object_basket` 为 0/100 成功、规划 0/100、右臂静止 82/100，另有 18 个 `planner_error`。此前 retry2–retry4 输出目录没有 `summary.json`。
- 队列故障：三个 runner 在 `conda activate emix-twin` 期间被 `set -u` 与 Conda deactivate hook 的未定义变量冲突终止，报 `_CONDA_PYTHON_SYSCONFIGDATA_NAME_USED: unbound variable`，因此未提交仿真任务。将三个 runner 从 `set -euo pipefail` 改为 `set -eo pipefail`。单独 shell 中 Conda 激活通过，报告 Python 3.10.22 和 `/home/user/anaconda3/envs/emix-twin`。
- 任务改动：只修改非既有十项任务 `place_object_basket` 的初始化。新增镜像侧随机选择；物体 x 左侧 `[-0.20,-0.17]`、右侧 `[0.17,0.20]`；篮子分别采样在物体对侧 `[0,0.04]` 或 `[-0.04,0]`。y、姿态、模型随机选择和质量沿用。该任务原有左臂“放物体、同臂抓篮子并提起”的流程和源 `check_success` 未变。
- 既有十项任务的源实现未改动。本轮不会重开发或覆盖这些任务。
- RoboTwin 代码提交：`5f54e12`，已推送到 `origin/emix`。修改文件为 `envs/left/impl/place_object_basket_centered_left.py`。
- 静态检查：修改后的 Python 文件 `py_compile` 通过；四个 runner `bash -n` 通过；EMIX 与 RoboTwin `git diff --check` 通过。
- 运行器：`scripts/exp/left50/run_place_object_basket_retest.sh`，固定 seed 0–99，输出 `outputs/left50/centered-v1-retry5/place_object_basket/`。
- 串行队列已在 tmux 中提交，顺序为 Hanging Mug retry2、Move Stapler Pad retry3、Place Fan retry4、Place Object Basket retry5；启动确认四个 detached 会话均已创建。运行日志写入 `logs/left50-*-retest.log`。
- 本日志只记录提交时的结果状态。提交后未轮询任务，也未设置 cron。
- 下一步：待队列自行运行完成后，用户下一轮明确要求查看结果时读取已落盘 summary，比较 seed 成功率，再决定下一项代码改动。
