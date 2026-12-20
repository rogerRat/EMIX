# left50/diagnostic-retries-19-20

## 基础信息

- 批次代号：left50/diagnostic-retries-19-20。
- 问题：修复 Basket 失败回退和 Cabinet 单臂动作顺序；为 Shoe、QR Code、Stack Bowls Three 记录失败布局/动作证据并继续逐项验收。
- 状态：detached runner 已启动。16:22 的单次启动核验显示 place_object_basket 正在运行 81/100，规划成功 8 个；尚无完整批次结果。启动 hook 曾打印 NVCC_PREPEND_FLAGS 提示，但 session 和 seed 执行仍在继续。
- 创建时间：2026-12-20 16:02 CST；实际启动时间：待 tmux 启动时填写。
- 固定目标：每项 seed 0–99，规划成功至少 10/100。源 check_success、右臂静止和六视角像素质量独立报告，不改变预设相机位姿。

## 环境

远端 BAAI-desktop，项目 /home/user/Projects/EMIX，Conda 环境 emix-twin、Python 3.10、RoboTwin SAPIEN 专家规划、Piper。配置 configs/scripts/left50.yaml：camera=left_oppo_cam，seeds=100，minimum_successes=10，heartbeat_seconds=30，need_plan=true，save_data=false，dual_arm_embodied=false。执行脚本使用 tmux，控制台输出实时记录到 logs/left50-low-success-diagnostics-retry20.log。

## 方法与运行矩阵

| 任务 | Retry | 实施与记录 | 输出 | 状态 |
|---|---:|---|---|---|
| place_object_basket | 20 | 主放置失败后改试另一篮子功能点；记录两个目标点、布局和失败动作 | outputs/left50/centered-v1-retry20/place_object_basket/ | 待运行 |
| place_shoe | 20 | 仅增加鞋模型、初始位姿及目标块位姿记录；保留当前动作/采样 | outputs/left50/centered-v1-retry20/place_shoe/ | 待运行 |
| put_object_cabinet | 20 | 左臂先抓抽屉把手、沿 y 负向拉四次并释放，再抓物体放入；保留采样和源谓词 | outputs/left50/centered-v1-retry20/put_object_cabinet/ | 待运行 |
| rotate_qrcode | 19 | 保留当前动作/采样，记录 QR 位姿、模型与目标 | outputs/left50/centered-v1-retry19/rotate_qrcode/ | 待运行 |
| stack_bowls_three | 20 | 保留三碗动作/采样，记录三个碗位姿和首目标 | outputs/left50/centered-v1-retry20/stack_bowls_three/ | 待运行 |

## 执行命令与验证

入口 scripts/exp/left50/run_low_success_diagnostics.sh；由 tmux detached 会话串行运行，不含等待或轮询。单项入口 scripts/exp/left50/pilot.py --mode run。已在 emix-twin 环境对五个 wrapper 执行 py_compile 和 pilot.py --mode prepare，导入及六相机配置检查通过。prepare 输出可选 PyTorch3D 缺失提示；本批不启用点云 FPS，full-run 是否受影响以 seed 运行结果为准，未改第三方依赖。
