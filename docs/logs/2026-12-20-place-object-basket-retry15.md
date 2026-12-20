# place_object_basket retry15 修复与验收

- 检查时间：2026-12-20 01:27 CST
- 问题：上一完整批 retry14 规划 0/100，源判据 0/100，右臂静止 93/100，六视角质量 5/6。
- 静态差异：源任务的 `play_once` 在首次 basket 放置规划失败时执行恢复路径（重置规划状态、侧移/抬高、手动释放）；单臂包装器缺少该分支。
- 修复：将源恢复路径适配到左臂单臂序列；篮子仍由左臂抓取并抬起，原 `check_success` 不变。记录每个 seed 的物体和篮子型号、位姿，以分析失败。
- 验收：固定 seed 0–99，规划成功阈值 10/100；原判据、右臂静止、六视角图数和像素质量分项报告。
- 输出：`outputs/left50/centered-v1-retry15/place_object_basket/`。
- 日志：`logs/left50-place-object-basket-retry15.log`。
- submodule：RoboTwin `emix` commit `6dafc45`，已推送。
- 启动：2026-12-20 11:24:53 CST 在 tmux `left50-basket15` 启动固定 seed 0–99；pilot 已输出 41 个任务配置及验收参数。启动时无新实测结果。
- 完成确认：2026-12-20 12:54 CST 定时快照。规划成功 0/100、源判据 0/100、右臂静止 93/100；六视角图 6/6，像素质量 5/6；`.complete` 已生成。
- 首次失败分布：放置 `move_index=2` 为 62/100，抬升 `move_index=1` 为 31/100，预抓取空目标异常 7/100。fallback 恢复未使整段规划通过；现有 tracer 只保存首次失败.
