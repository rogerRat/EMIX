# 2026-12-20 23:26:09 CST left50 九项未测任务居中采样审计

- 远程子仓库：RoboTwin emix 分支 HEAD e08ea70。
- 坐标证据：LeftTaskBase 在装配 embodiment 时补偿 left robot pose，使活动左臂基座 x=0；桌面通过 table_xy_bias 设置位置。
- 核查的采样范围：lift_pot [-0.05,0.05]；grab_roller [-0.15,0.15]；handover_block 的物体和目标 [-0.15,0.15]；handover_mic [-0.20,0.20]；scan_object 两个物体 [-0.15,0.15]；dump_bin_bigbin 桌面 bin [-0.20,0.20]；put_bottles_dustbin 的瓶子 [-0.25,0.30]，均值0.025；双瓶任务使用 [-0.25,-0.05] 与 [0.05,0.25] 对称分区。
- dump_bin_bigbin 和 put_bottles_dustbin 的 table_xy_bias=[0.3,0] 移动桌面，不移动活动左臂基座。
- 边界：静态源码检查；不代表动态可达或 seed 成功率。
- 本次未读输出、运行日志或进程状态；代码与语义改动0/40。
