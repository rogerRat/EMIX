# left50/diagnostic-retry21

## 基础信息

- 批次代号：left50/diagnostic-retry21。
- 问题：三个根据 retry19/20 首败动作调整的左臂专家是否达到 10/100 规划成功门槛；柜子任务的失败抓取对象是什么。
- 测试内容：Place Shoe、Rotate QR Code、Stack Bowls Three、Put Object Cabinet；固定 seed 0–99。
- 状态：21:55 的启动脚本因 source 不存在的 `/root/anaconda3/etc/profile.d/conda.sh` 在 Python 前退出，四项没有结果。修正为可读的 `/home/user/anaconda3/etc/profile.d/conda.sh` 后，于 2026-12-20 22:53:24 CST 通过 detached tmux session `emix-left50-retry21-condafix` 重新提交四项串行测试。提交后不查询进程或中间进度。
- 创建时间：2026-12-20；本次实际启动时间 2026-12-20 22:53:24 CST；日志由 scripts/temp/run_left50_retry21.sh 写入 logs/left50-diagnostic-retry21.log。
- 固定目标：每项规划成功至少 10/100。每项原始 check_success、右臂静止和六视角像素质量独立记录。规划成功率只由全知仿真规划结果计算，与相机遮挡无关。六个预设相机位姿保持原样。

## 环境与方法

远端主机 BAAI-desktop，项目 /home/user/Projects/EMIX，Conda 环境 emix-twin、Python 3.10、RoboTwin/SAPIEN 与双 Piper 配置。实验配置 configs/scripts/left50.yaml：camera=left_oppo_cam、seeds=100、minimum_successes=10、need_plan=true、save_data=false、dual_arm_embodied=false。seed JSONL 保存布局、规划状态、源判据、右臂状态和首败动作。六视角输出由 scripts/exp/left50/views.py 生成。

本批相对已推送代码 revision 的变更：
- RoboTwin 09dcc08：Place Shoe 放置前距离由 0.12 m 降至 0.04 m，针对 retry20 的 move_index=2 高位预放置动作失败。
- RoboTwin 09dcc08：Rotate QR Code 目标 x 恢复原始专家规则，按初始物体 x 正负选择 -0.2 m 或 +0.2 m，其他目标坐标与任务判据不变。
- RoboTwin 09dcc08：Stack Bowls Three 放置前距离由 0.09 m 降至 0.03 m，针对 retry20 常见的 move_index=2 放置规划失败。
- EMIX 1ca86e2：seed 追踪器在抓取规划抛出空目标断言时记录 actor 与 arm，定位 Cabinet 的首个失败抓取对象。此项只增加诊断记录。
- Cabinet 本批保留布局、动作和原判据；后续根据 planner_failure_actor 决定是否调整。

## 参数与输出

| 参数 | 固定值 | 状态 |
|---|---|---|
| 任务 | place_shoe、rotate_qrcode、stack_bowls_three、put_object_cabinet | 已提交；不轮询 |
| seed | 0–99，每任务全部 100 次 | 已提交；不轮询 |
| 规划成功门槛 | 至少 10/100 | 固定 |
| 主规划相机 | left_oppo_cam | 固定 |
| 验收视角 | 六个既有居中预设，位姿不变 | 每任务输出后检查 |
| 输出 | outputs/left50/centered-v1-retry21/<task>/ | 待完整发布 |
| 日志 | logs/left50-diagnostic-retry21.log | 执行日志；不读取 |
| launcher | 忽略文件 scripts/temp/run_left50_retry21.sh；入口 scripts/exp/left50/pilot.py --mode run | Conda 路径已修复并提交 |

单项命令形态：LEFT50_RETEST_TASK=<task> LEFT50_RETEST_NUMBER=21 python -u scripts/exp/left50/pilot.py --mode run。四项通过 tmux 串行执行；项目脚本每 30 秒输出心跳与 ETA。每项结束写入 summary.json、seeds.jsonl、六张视角 PNG、.complete 与 views/.published。

## 决策确认

用户已确认固定 seed 0–99、以 10/100 规划成功为门槛、保留严格原任务判据并独立列出不可单臂任务、六个相机沿用预设。retry21 不改变通用随机位置范围或相机设置。物体随机化区域围绕机械臂基座的定量中心此前待确认；本批仅修改三个 planner 目标/动作参数。
