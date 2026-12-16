# 2026-12-16 22:37:41 CST 中心基座更正与旧十项恢复

- 用户澄清：左臂基座位于桌面中心 x=0；新任务初始化范围围绕真实基座构建；此前十项任务严格复用原左臂实现。
- 旧十项清单：`blocks_ranking_rgb`、`blocks_ranking_size`、`place_bread_basket`、`place_bread_skillet`、`place_burger_fries`、`place_can_basket`、`place_cans_plasticbox`、`place_dual_shoes`、`stack_blocks_two`、`stack_bowls_two`。
- 恢复：工作树改动 `place_bread_skillet`、`place_can_basket`、`place_dual_shoes` 已还原；源字段别名提交 `8edc4b0` 已由 `7e1f4f1` 撤销；size-rank 采样/判据提交 `dbf4f25` 已由 `4b53363` 撤销。其他旧十项实现文件无本轮差异。
- 旧输出保留：临时版本生成的验收记录不删除，并在开发表中标记为历史值；不重测旧十项。
- 队列：取消四任务 session `left50-approved-retests`；当时 retry2 输出目录无文件。新 Hanging Mug 实现改用 `CENTERED_WIDE_WORKSPACE`（x [-0.20,0.20]、y [-0.15,0.15]），Rack 竖直、底面贴桌。当前单项队列在 `left50-hanging-retest`。
- 运行约束：未设置 cron；提交后不查询进度。
