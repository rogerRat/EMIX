# left50/centered-v1 结果

2026-12-15 运行中，adjust_bottle 前 19 个 seed 成功 2 个，初始化拒绝 5 个，未满 100，尚未验收。数据 outputs/left50/centered-v1/adjust_bottle/seeds.jsonl。其他任务待测。41 族共 246 个入口已导入并找到相应配置，未逐机位检查渲染。首次启动未生成结果，第二次定位位移接口错误，修复后重新从 0 开始。

adjust_bottle 初轮 7/100。57 次规划失败，20 次初始化拒绝，16 次末态不达标。前视角左臂像素为零，其他五个视角通过。重测批次 centered-v1-retry1 保留 seed 0–99 与原判据，缩短横向移动，改为竖直抬升，并后移前视相机。原数据保留在 centered-v1。
