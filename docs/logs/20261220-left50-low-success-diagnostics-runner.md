# 2026-12-20 低成功率任务串行诊断批次准备

- 操作时间：2026-12-20 15:41 CST。
- 实验代号/批次：left50-centered/diagnostic-retries-19-20（待运行）。
- 当前状态：已准备串行 runner，尚未启动。上一个 Place Object Basket retry17 状态在本次时间窗未重新查询，避免不按半小时节奏轮询。
- Runner：scripts/exp/left50/run_low_success_diagnostics.sh。
- 顺序：place_shoe retry20、put_object_cabinet retry20、rotate_qrcode retry19、stack_bowls_three retry20；每项 seed 0–99，完成后生成六个预设视角。pilot 现有 failure_actions 记录逐动作规划失败；三项实现另保存初始布局元数据。
- 输出：outputs/left50/centered-v1-retry20/<task>/（QR 使用 retry19）；运行日志计划写入 logs/left50-low-success-diagnostics-retry20.log。
- 资源安排：runner 不含等待/轮询逻辑。需在上一串行仿真会话确认退出后再通过 tmux 启动，避免 GPU 并发。
- 下一步：到下一次半小时检查窗口核验 Basket retry17 的终态；若已结束，启动该 runner；否则继续独立代码工作。
