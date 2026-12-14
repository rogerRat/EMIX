# left50/centered-v1 结果

2026-12-15 运行中，adjust_bottle 前 19 个 seed 成功 2 个，初始化拒绝 5 个，未满 100，尚未验收。数据 outputs/left50/centered-v1/adjust_bottle/seeds.jsonl。其他任务待测。41 族共 246 个入口已导入并找到相应配置，未逐机位检查渲染。首次启动未生成结果，第二次定位位移接口错误，修复后重新从 0 开始。

adjust_bottle 初轮 7/100。57 次规划失败，20 次初始化拒绝，16 次末态不达标。前视角左臂像素为零，其他五个视角通过。重测批次 centered-v1-retry1 保留 seed 0–99 与原判据，缩短横向移动，改为竖直抬升，并后移前视相机。原数据保留在 centered-v1。

2026-12-15 01:10 检查：两套环境隔离验收通过。内核记录两个仿真进程在 00:56:38、00:56:40 段错误。初轮锤击保留 34 条，瓶子重测保留 10 条。改为单进程序列，分组重启释放原生图形资源，原生异常退出后按存档恢复，同一进度连续三次崩溃则停止。见 logs/left50-serial.log。

2026-12-15 01:25：adjust_bottle 重测成功 18/100（首轮 7/100），beat_block_hammer 首轮成功 35/100。分别核对 centered-v1-retry1/adjust_bottle/views 与 centered-v1/beat_block_hammer/views 的六张头部相机初始帧及分割检查结果。六机位均通过现有可见性门槛，正面图夹爪与物体有部分重叠。以上为初始帧可见性，不是整段轨迹无遮挡率。资产解压完成。主队列正在执行 blocks_ranking_rgb。
