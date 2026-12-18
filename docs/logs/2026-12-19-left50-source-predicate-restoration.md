# Left50 源任务成功谓词恢复

- 检查时间：2026-12-19 00:14 CST
- 代号：left50/centered-v1
- 状态：实现修改完成；本变更未重跑 seed，因为规划序列和相机均未改变。
- 远端：BAAI-desktop，`/home/user/Projects/EMIX`，父分支 `dev/ev-dg`；RoboTwin 子模块分支 `emix`。
- RoboTwin 提交：`4254d0d4a51d8e02d3641d709de1c3bf1cbd0b3e`。

## 检查与修复

逐项检查 41 个单臂包装器的 `check_success`。一批包装器此前把 `right_arm_stationary()` 合并进 task success；另有 11 个独立实现复制或改写了源任务判据。现移除这一额外条件，11 个实现直接调用源任务的 `check_success`。右臂静止仍由 pilot 的 `stationary` 字段和相机质量报告分别记录。

`place_cans_plasticbox` 的源判据访问 `object1`/`object2`，而实现持有 `can1`/`can2`；在 actor 初始化时添加别名，确保源判据能够在单臂场景运行。其余源判据所访问对象与包装器字段相符。

## 验证与结果

- `python3 -m py_compile envs/left/impl/*.py`：通过。
- `git diff --check`：通过。
- RoboTwin `emix` 已推送提交 `4254d0d4a51d8e02d3641d709de1c3bf1cbd0b3e`。
- seed 规划统计保持不变；`original` 统计由 pilot 直接调用源任务类，本次仅使数据采集包装器成功标签与源判据一致。

## 待办

继续对规划成功低于 10/100 的任务逐项分析和改造，完成新批次 0–99 重测，并报告独立原判据与视角质量结果。
