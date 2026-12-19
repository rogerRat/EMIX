# Hanging Mug retry23 变更记录

- 检查时间：2026-12-19 14:12:54 CST
- 任务：`hanging_mug`，批次 `centered-v1-retry23`
- retry22 实测：100 个固定 seed；规划成功 0/100；源判据成功 0/100；右臂静止 100/100；六视角图 6/6；像素质量 5/6。
- 故障定位：全部 100 个首个规划失败位于 `place_actor`。retry22 的目标使用 rack 功能点，导致高位放置路径规划失败。
- 修复：在 `third_party/RoboTwin/envs/left/impl/hanging_mug_centered_left.py` 将 mug 功能点目标改为架子基座与功能点的中点，该点与原任务判据计算一致；保留原 `check_success`、对象初始化范围和六个预设机位。
- submodule：RoboTwin `emix` 已提交并推送 `870f3e5`；主仓库将同步 pin 此提交。
- 启动：2026-12-19 14:12:51 CST，在 tmux 会话 `left50-hang23` 启动 `scripts/exp/left50/pilot.py --mode run`。首次启动器因 `set -u` 与 Conda 激活脚本未定义 `NVCC_PREPEND_FLAGS` 冲突而退出；去除 nounset 后重启，14:12:54 已输出 pilot 配置。日志为 `logs/left50-hanging-mug-retry23.log`。
- 下一步：完成固定 seed 0–99 和六视角验收。规划成功率阈值为 10/100；独立记录原判据、右臂静止和图像像素质量。
- retry23 实测结果：启动时尚无 seed 结果；不把启动状态计为验收结果。
