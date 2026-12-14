# PI0 单任务 20 模型队列启动记录

检查时间：2026-12-14 16:28 CST。
批次：pi0-baai-single-task/20models-20261214。
队列：tmux pi0-baai-single-task。
代码版本：tr 分支 e2dcb1c。

## 发现与处置

此前 pi0-baai-baseline 和 pi0-baai-emix 两个十任务联合训练均已成功完成 40,000 步，退出码 0；最终 loss 分别为 0.0255 和 0.0222，10k/20k/30k/40k 检查点齐全，.complete 存在。GPU 空闲是因为原队列已结束。两次运行各自产生一个使用十任务数据的联合模型，不符合用户确认的十任务分别训练 Base/EMIX、共 20 个单任务模型的目标；旧模型保留，不计入新批次。

新增按任务串行的 Base/EMIX 队列，唯一配置为 configs/scripts/pi0_baai_single_task_suite.yaml。每个模型有独立输出目录和日志，EMIX 配对索引按单任务生成，来源列表仅含当前任务。首个任务的单任务 EMIX 预检已完成，生成 296,729 个配对；抽样来源均为 blocks_ranking_rgb_left_oppo_cam。该索引未执行哈希校验。

2026-12-14 16:28 CST 启动命令：bash scripts/baai_train_pi0.sh pi0-baai-single-task-suite，tmux 会话 pi0-baai-single-task。首个 Base 任务 blocks_ranking_rgb_left_oppo_cam 已进入 train.py 初始化，输入数据 217,402 帧，seed 0，目标 40,000 步。初始确认时 GPU 利用率 0%、显存 4 MiB；日志尚未出现首个训练 step。启动器日志为 logs/pi0-baai-single-task-suite/latest.log，单模型日志为 logs/pi0-baai-single-task-suite/01-baseline-blocks_ranking_rgb_left_oppo_cam.log。

状态：队列运行中。其他 19 个模型排队；尚无单任务训练指标。成功完成后每个模型写入 .complete，全部完成后队列写入 outputs/pi0-baai-single-task-suite/.complete。


## 16:32 CST 启动复核

train.py 主进程仍在运行，约 3.6 CPU 核负载，8 个数据 worker 存活；GPU 已分配约 9.2 GiB，但训练进度仍停在 0/40,000。对照此前同环境 PI0 联合训练日志，torch.compile 启动后首个 step 用时约 9 分 19 秒。因此当前处于模型初始化/编译阶段，暂未判定为卡死；按长任务规则不继续轮询。
