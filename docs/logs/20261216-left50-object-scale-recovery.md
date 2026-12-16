# 2026-12-16 19:50 CST left50 结果快照与姿态转换修复

- 批次：`left50/centered-v1`。远端：`BAAI-desktop:/home/user/Projects/EMIX`。
- 用户要求停止 cron，已移除 `ensure_acceptance.sh` 对应 crontab 项；`crontab -l` 返回无用户 crontab。
- 一次结果快照时队列已完成 26/41 个候选任务，计入重测后 19 项达到 10/100。新完成的 7 项为：`place_cans_plasticbox` 15/100、`place_container_plate` 22/100、`place_dual_shoes` 0/100、`place_empty_cup` 22/100、`place_fan` 2/100、`place_mouse_pad` 12/100、`place_object_basket` 0/100。
- `place_object_scale` 在 88/100 seed 后退出，已记录 10 次满足规划、原任务判据及右臂静止。错误为 `get_align_matrix` 对归一化向量点积未做数值域裁剪，`arccos` 产生 NaN，最终 `numpy.linalg.LinAlgError`。
- 修改 `third_party/RoboTwin/envs/utils/transforms.py`：裁剪点积至 `[-1.0, 1.0]` 后求 `arccos`。此变更只处理舍入误差，不改任务内容、目标、动作顺序或判据。语法编译检查通过。
- 本次没有改动任何任务执行流程或任务内容。低成功任务须先向用户逐项说明拟改目标、动作变化及接受判据，确认其知情后再修改。
- 待办：在 `emix-twin` 中断点续跑 `place_object_scale`，随后继续余下候选任务；不设置自动巡检。
