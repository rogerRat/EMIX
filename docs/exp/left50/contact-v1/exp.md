# left50/contact-v1

创建及更新于 2026-12-15，BAAI-desktop，开发中，仿真尚未启动。
核对 RoboTwin emix 49bf3f3 中同名顶层环境与指令文件，共 50 项。下表仅表示入口覆盖，原判据和可采集性需分别验收。

目标为单左臂在桌面内尽可能扩大采样范围。复用 envs/left/left_task_base.py 的居中 Piper、0.60 m 规划间距、右臂移至世界 x=5 m、静止容差 0.001。试点采用静态物体原朝向，x 为正负 0.20 m，y 为正负 0.15 m，桌面 1.2 x 0.7 m。需结合实际碰撞体外沿核对边界。六机位为 left_oppo_cam 和 cen_arm 的 front、near_side、right_wide、side、top。配置见 task_config/left/<机位>/，实现见 envs/left/impl/。不训练模型。

用户确认每任务 seed 0 至 99，初始化拒绝、规划失败均计入分母，原 check_success 成立且右臂静止才计成功，至少 10/100。六视角需核对可见性。尚未接入 scripts/experiment.py，执行命令待定，预留 outputs/left50/contact-v1/。不得将采集配置的成功轨迹数作为分母。

|原任务|状态|
|---|---|
|adjust_bottle|待开发或适配|
|beat_block_hammer|待开发或适配|
|blocks_ranking_rgb|已有示例，待复核|
|blocks_ranking_size|已有示例，待复核|
|click_alarmclock|新增试点|
|click_bell|新增试点|
|dump_bin_bigbin|待开发或适配|
|grab_roller|要求双夹爪闭合|
|handover_block|需区分末态和实际交接|
|handover_mic|需核对交接顺序|
|hanging_mug|待开发或适配|
|lift_pot|要求右 TCP 靠近锅把|
|move_can_pot|待开发或适配|
|move_pillbottle_pad|待开发或适配|
|move_playingcard_away|待开发或适配|
|move_stapler_pad|待开发或适配|
|open_laptop|待开发或适配|
|open_microwave|待开发或适配|
|pick_diverse_bottles|双瓶同时高于 0.89 m，单夹爪可行性存疑|
|pick_dual_bottles|双瓶同时高于 0.89 m，单夹爪可行性存疑|
|place_a2b_left|待开发或适配|
|place_a2b_right|待开发或适配|
|place_bread_basket|已有示例，待复核|
|place_bread_skillet|已有示例，待复核|
|place_burger_fries|已有示例，待复核|
|place_can_basket|已有示例，待复核|
|place_cans_plasticbox|已有示例，待复核|
|place_container_plate|待开发或适配|
|place_dual_shoes|已有示例，待复核|
|place_empty_cup|待开发或适配|
|place_fan|待开发或适配|
|place_mouse_pad|待开发或适配|
|place_object_basket|待开发或适配|
|place_object_scale|待开发或适配|
|place_object_stand|待开发或适配|
|place_phone_stand|待开发或适配|
|place_shoe|待开发或适配|
|press_stapler|新增试点|
|put_bottles_dustbin|待开发或适配|
|put_object_cabinet|待开发或适配|
|rotate_qrcode|待开发或适配|
|scan_object|要求双夹爪闭合|
|shake_bottle|待开发或适配|
|shake_bottle_horizontally|待开发或适配|
|stack_blocks_three|待开发或适配|
|stack_blocks_two|已有示例，待复核|
|stack_bowls_three|待开发或适配|
|stack_bowls_two|已有示例，待复核|
|stamp_seal|待开发或适配|
|turn_switch|待开发或适配|
