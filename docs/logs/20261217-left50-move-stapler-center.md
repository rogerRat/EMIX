# 2026-12-17 00:25:41 CST move_stapler_pad 中心基座调整

- 任务：`move_stapler_pad`，不属于既有十项。
- 依据：用户明确基座 x=0，并要求按既有十项中心工作区类比；共同范围 x [-0.20,0.20]、y [-0.15,0.15]。
- 修改：Stapler x 从 [-0.25,0.25] 收至 [-0.20,0.20]；Pad 继续与 Stapler 同侧、正负对称，x 区间变为 [0.05,0.20] 或 [-0.20,-0.05]。保留 y、相对间距、旋转、动作和源成功判据。
- 验收：固定 seed 0–99，输出 `outputs/left50/centered-v1-retry3/move_stapler_pad/`；串行排在 Hanging Mug 后；不覆盖旧结果。
- 运行规则：不设置 cron，提交后不轮询。
