# 2026-12-17 left50 九项未达标任务迭代 1

- 检查/改码依据：之前已落盘的 100-seed 结果；未读取先前四项 detached 队列的启动后状态。
- 口径：旧十项沿用原验收，默认达标；31 项新任务中 22 项达标、9 项未达标，整体 32/41 达标。原始旧十项运行文件不覆盖。
- 待迭代九项：Hanging Mug、Move Stapler Pad、Place Fan、Place Object Basket、Place Shoe、Press Stapler、Put Object Cabinet、Rotate QR Code、Stack Bowls Three。
- retry2–retry5 已在前轮排队，次序为 Hanging Mug、Move Stapler Pad、Place Fan、Place Object Basket；四项各固定 seed 0–99。

## 本轮五项实现调整

| 批次 | 任务 | 上批结果 | 本批变化 | 保留内容 |
|---|---|---:|---|---|
| retry6 | `place_shoe` | 1/100；30 次 planner_error | x/y 收到共享中心工作区 `[-0.20,0.20] × [-0.15,0.15]` | target block、单臂动作与源判据 |
| retry7 | `press_stapler` | 4/100；96 次 planner_error；四个成功 seed 的 y 均在 `[-0.15,-0.10]` | y 采样收至 `[-0.15,-0.10]`，x 保持对称 `[-0.20,0.20]` | 模型 ID、接触点、按压动作与源判据 |
| retry8 | `put_object_cabinet` | 0/100；98 次 planner_error | 柜体 y 从 0.155 调至 0.075；物体 x 左右镜像 `[-0.20,-0.15]` / `[0.15,0.20]`、y `[-0.15,-0.10]` | 左臂先开抽屉后放物体的既有适配流程、源判据 |
| retry9 | `rotate_qrcode` | 0/100；8 次 planner_error | 物体 x/y 采用共享中心工作区；目标 x 从源分支 ±0.2 调为 0 | 旋转/放置动作与源判据；源判据本身不检查 XY |
| retry10 | `stack_bowls_three` | 0/100；100 次 planning fail | 三个碗 x 从 ±0.30 收到 ±0.20 | y、分离约束、三次搬运堆叠顺序与源判据 |

## 提交与运行

- RoboTwin 代码提交并推送：`e2bdf5b`。仅涉及上述五个非旧任务适配器；既有十项源码未改。
- EMIX 任务文档/runner 提交并推送：`1efbdec`。
- 静态检查：五个 Python 模块 `py_compile` 通过；聚合 runner `bash -n` 通过；父仓与子模块 `git diff --check` 通过。
- 排程：`scripts/exp/left50/run_centered_retests_6_10.sh` 等待 `left50-place-object-basket-retest` 后，按 retry6 到 retry10 顺序逐项运行，每项 100 seeds，输出目录互不覆盖。
- 队列于 2026-12-17 22:16:42 CST 以 tmux 会话 `left50-center-retests-6-10` 提交，确认会话创建成功。日志写入 `logs/left50-centered-retests-6-10.log`。
- 上述时间仅确认 detached 会话提交；提交后未轮询运行状态，未设置 cron。新成功率尚待实际结果文件生成。
