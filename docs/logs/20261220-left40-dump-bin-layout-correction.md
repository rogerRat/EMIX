# 2026-12-20 dump_bin_bigbin 桌面布局一致性修复

- 时间：2026-12-20。
- 检查：源 `envs/dump_bin_bigbin.py` 的 `setup_demo` 以 `table_xy_bias=[0.3,0]` 初始化场景；先前左臂候选从 `LeftTaskBase.setup_demo` 初始化时漏传该值，导致 table 位置不同于源任务。
- 修复：`dump_bin_bigbin_centered_left.py` 显式将原 table_xy_bias 传给 `LeftTaskBase.setup_demo`，保留源桌面几何。左臂基座居中逻辑仍由 LeftTaskBase 执行。
- 性质：恢复源场景参数，不增加任务流程、对象状态或成功判据变更。
- 任务状态：候选等待固定 seed 测试；本修复没有启动 seed，也没有查询运行进程或部分输出。
