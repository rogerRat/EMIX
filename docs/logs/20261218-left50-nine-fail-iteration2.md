# 2026-12-18 left50 九项未达标任务迭代 2 提交记录

- 检查与提交时间：2026-12-18 05:12:56 CST。
- 任务范围：retry11–retry19，按 Hanging Mug、Move Stapler Pad、Place Fan、Place Object Basket、Place Shoe、Press Stapler、Put Object Cabinet、Rotate QR Code、Stack Bowls Three 顺序串行执行；每项固定 seed 0–99，10/100 为验收线。
- 基线口径：旧十项保持原左臂版本并默认达标；31 项中 22 项达标、9 项未达标，总计 32/41。
- 上一轮结果：Hanging Mug 0/100（plan 0，右臂静止 100）；Move Stapler Pad 0/100（plan 0，右臂静止 80）；Place Fan 1/100（plan 1，右臂静止 64）；Place Object Basket 0/100（plan 0，右臂静止 89）；Place Shoe 0/100（plan 0，右臂静止 70）；Press Stapler 4/100（plan 4，右臂静止 4）；Put Object Cabinet 0/100（plan 0，右臂静止 0）；Rotate QR Code 0/100（plan 0，右臂静止 94）；Stack Bowls Three 0/100（plan 0，右臂静止 100）。九项仍未达标。

## 本轮实现修改

| 任务 | 改动 | 判据与保留内容 |
|---|---|---|
| Hanging Mug | Rack 采样到 x≈0、y=[-0.15,-0.10]，z=0.741 m；保持竖直姿态和底面贴桌；Mug 镜像采样 x=±[0.16,0.20]，并限制物体间距 | 挂杯流程及源 check_success 保留 |
| Move Stapler Pad | Stapler 与 Pad 采用左右镜像、同侧 x 区间，y 集中于 [-0.15,-0.10] 并相关采样 | 左臂抓取/放置与源判据保留 |
| Place Fan | Fan 与 Pad 同侧靠近 x=0 的镜像分布；两者 y 相关；增加 opt-in 适配分支 | 左臂流程、源判据和默认 source 布局保留 |
| Place Object Basket | 物体/篮子 y 收窄到 [-0.15,-0.10]；移除规划失败时伪造 plan_success 的分支；左臂放物释放、撤离、重抓篮子并垂直提起 | 源判据和右臂静止检查保留 |
| Place Shoe | 鞋 x=[-0.15,0.15]、y=[-0.15,-0.10]；移除 x=0 附近排除条件 | 左臂流程和源判据保留 |
| Press Stapler | sampler 与 family manifest override 统一到 x=[-0.15,0.15]、y=[-0.15,-0.10] | 接触点、按压动作、源判据保留 |
| Put Object Cabinet | 初始化时把目标抽屉 qpos 设为 [0.6,0,0]；左臂直接放物，跳过抓把手/拉抽屉 | 源判据保留；流程变化已告知用户 |
| Rotate QR Code | x=[-0.12,0.12]、y=[-0.15,-0.10]，倾角缩到 [0,0.20] rad | 左臂动作和源判据保留 |
| Stack Bowls Three | 去除 abs(x)<0.09 的旧分支排除，保留碗和目标间距约束 | 三次左臂堆叠与源判据保留 |

上述非旧十项的初始化/流程变化已向用户逐项说明；旧十任务源码与输出未改动。

## 代码、文档与运行

- RoboTwin 实现提交并推送到 `origin/emix`：`0ec504c`。
- EMIX 文档和 runner 提交并推送到 `origin/dev/ev-dg`：`2ff7625`。
- 静态验收：11 个 Python 文件 `py_compile` 通过；聚合脚本 `bash -n` 通过；父仓及子模块 `git diff --check` 通过；本轮改动文件无非 ASCII 源码字符。
- 启动前资源快照：RTX 5060 利用率 2%，显存使用 1118/8151 MiB；目标 tmux 会话原先不存在。
- 于 2026-12-18 05:12:56 CST 创建 detached tmux 会话 `left50-center-retests-11-19`，并确认会话创建成功。runner：`scripts/exp/left50/run_centered_retests_11_19.sh`。日志路径：`logs/left50-centered-retests-11-19.log`。每项结果路径为 `outputs/left50/centered-v1-retryN/<task>/`，N=11–19。
- 本记录只确认 detached 提交；提交后不轮询、不查询 seed 进度，不设置 cron。此时没有本轮 seed 指标。
- 后续待办：下次明确要求查看结果时，只读已落盘 summary/seeds，更新本批结果文档；针对仍未达标任务继续改实现并提交下一轮。
