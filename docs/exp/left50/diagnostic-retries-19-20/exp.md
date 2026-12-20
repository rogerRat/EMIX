# left50/diagnostic-retries-19-20

## 基础信息

- 批次代号：left50/diagnostic-retries-19-20。
- 问题：修复 Place Object Basket 失败回退和 Put Object Cabinet 单臂动作顺序；为 Place Shoe、Rotate QR Code、Stack Bowls Three 记录布局/失败动作证据，并完成固定 seed 验收。
- 状态：2026-12-20 16:57 CST 左右恢复 detached runner；启动后确认新 tmux 句柄存在。Basket retry20 已完整结束，其余任务由串行 runner 继续；恢复后不读取运行进度，等待下一次半小时检查点。
- 创建时间：2026-12-20 16:02 CST；首次启动约 16:18 CST；恢复启动约 16:57 CST。
- 固定目标：每项 seed 0–99，规划成功至少 10/100。源 `check_success`、右臂静止和六视角像素质量独立报告，不改变预设相机位姿。

## 环境

远端 BAAI-desktop，项目 `/home/user/Projects/EMIX`，Conda 环境 `emix-twin`、Python 3.10、RoboTwin SAPIEN 专家规划、双 Piper。配置 `configs/scripts/left50.yaml`：camera=`left_oppo_cam`，seeds=100，minimum_successes=10，heartbeat_seconds=30，need_plan=true，save_data=false，dual_arm_embodied=false。运行脚本为 `scripts/exp/left50/run_low_success_diagnostics.sh`，逐项输出到 `outputs/left50/centered-v1-retry<N>/<task>/`；控制台日志追加到 `logs/left50-low-success-diagnostics-retry20.log`。

## 方法与运行矩阵

| 任务 | Retry | 实施与记录 | 输出 | 当前状态 |
|---|---:|---|---|---|
| place_object_basket | 20 | 主放置失败后改试另一个篮子功能点；记录两个目标点、布局和失败动作 | `outputs/left50/centered-v1-retry20/place_object_basket/` | 已完成，规划 10/100，恰好达标 |
| place_shoe | 20 | 仅增加鞋模型、初始位姿及目标块位姿记录；保留当前动作/采样 | `outputs/left50/centered-v1-retry20/place_shoe/` | runner 恢复后按序继续；seed 进度留待下次检查 |
| put_object_cabinet | 20 | 左臂先抓抽屉把手、沿 y 负向拉四次并释放，再抓物体放入；保留采样和源谓词 | `outputs/left50/centered-v1-retry20/put_object_cabinet/` | runner 队列中；seed 进度留待下次检查 |
| rotate_qrcode | 19 | 保留当前动作/采样，记录 QR 位姿、模型与目标 | `outputs/left50/centered-v1-retry19/rotate_qrcode/` | runner 队列中；seed 进度留待下次检查 |
| stack_bowls_three | 20 | 保留三碗动作/采样，记录三个碗位姿和首目标 | `outputs/left50/centered-v1-retry20/stack_bowls_three/` | runner 队列中；seed 进度留待下次检查 |

## 执行命令与验证

入口 `scripts/exp/left50/run_low_success_diagnostics.sh`。单项入口 `scripts/exp/left50/pilot.py --mode run`。首次 session 完成 Basket 后，日志记录 shell unexpected EOF，随后进程退出；定时检查时旧 tmux 句柄不存在。当前跟踪的 runner 执行 `bash -n` 通过；恢复时用项目内 `scripts/temp/runtime/usr/bin/tmux` 与 `scripts/temp/runtime/usr/lib/x86_64-linux-gnu` 启动新 detached session `left50-lowdiag-20261220-resume`，并将同一日志以追加模式写入。runner 会跳过已有 `views/.published` 的 Basket 结果，继续后续任务。

此前已在 `emix-twin` 环境对五个 wrapper 执行 py_compile 和 `pilot.py --mode prepare`，导入及六相机配置检查通过。prepare 曾提示可选 PyTorch3D 缺失；本批不启用点云 FPS，未修改第三方依赖。
