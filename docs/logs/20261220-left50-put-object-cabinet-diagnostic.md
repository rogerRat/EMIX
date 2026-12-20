# 2026-12-20 Put Object Cabinet 规划诊断准备

- 操作时间：2026-12-20 15:36 CST。
- 实验代号/批次：left50-centered/centered-v1-retry20/put_object_cabinet（待启动）。
- 当前依据：主表所引 retry17 为规划 1/100、源判据 0/100、右臂静止 92/100、六视角质量 5/6。此前输出未保存可用布局与动作阶段详情。
- 修改：third_party/RoboTwin/envs/left/impl/put_object_cabinet_centered_left.py 现在记录物体模型名称/ID、物体初始位置/四元数、左右采样侧、柜体位姿和柜内功能目标。未更改任务动作、物体位置采样、判据或相机。
- 历史输出：outputs/left50/centered-v1-retry17/put_object_cabinet/。
- 计划新批次：outputs/left50/centered-v1-retry20/put_object_cabinet/；日志 logs/left50-put-object-cabinet-retry20.log。
- 下一步：当前串行仿真批次结束后执行固定 seed 0–99 并生成六视角；依据具体失败动作与布局数据调整，直至规划成功至少 10/100。
