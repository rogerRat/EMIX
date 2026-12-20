# rotate_qrcode retry19 布局诊断

- 检查时间：2026-12-20 15:16 CST
- 基线：retry18 固定 seed 0–99，规划 0/100，源判据 0/100，右臂静止 100/100，六张视角图 6/6，像素质量 5/6。
- 差距：retry18 没有 failure_action 或 object-layout 元数据，无法区分抓取、搬运和放置失败。
- retry19：只新增每 seed 的 QR model id、初始 position/quaternion 和 target pose 元数据；位置范围、随机角度、规划动作、源谓词及六个相机不变。pilot 已支持 `left50_layout` 元数据。
- 验收：固定 seed 0–99，规划成功阈值 10/100；源判据、右臂静止和像素质量独立记录。
- 输出：`outputs/left50/centered-v1-retry19/rotate_qrcode/`。
- 日志：`logs/left50-rotate-qrcode-retry19.log`。
- 状态：诊断代码待提交；retry19 尚未启动，无新实测结果。
