# 2026-12-20 左臂原成功判据静态复核

- 检查时间：2026-12-20 16:47:15 CST
- 范围：RoboTwin 41 个候选单臂实现及 `scripts/exp/left50/pilot.py`。
- 用 Python AST 逐项读取 41 个 implementation class 的 `check_success`；全部表现为 `super().check_success(...)` 且基类包含原任务类，或显式调用原任务类的 `check_success(self)`，没有发现替换为右臂静止或视觉可见性条件。
- pilot 代码把 `plan_success`、`original.check_success(task)`、`right_arm_stationary()` 写入独立字段，`success` 仅复制 `plan`。`views.py` 的像素占比和 `camera_quality_passed` 只写入视角报告，不参与 `successes` 阈值。
- 本次只读代码审查并更新文档，没有执行仿真或访问正在运行任务的状态。
