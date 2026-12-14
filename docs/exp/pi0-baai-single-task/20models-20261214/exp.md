# PI0 十任务单任务 Base/EMIX 训练

最后修改：2026-12-14 16:28 CST。批次代号：pi0-baai-single-task/20models-20261214。状态：队列已启动，首个 Baseline 模型初始化中。

## 目标与范围

针对十个 RoboTwin 任务分别训练 PI0 Base 和 PI0 EMIX。每个模型只读取一个任务的数据；Base 与 EMIX 是两个独立模型变体，不跨任务混合、不共享训练数据或候选配对。总计 10 个任务 × 2 个变体 = 20 个模型。

此前的 pi0-baai-baseline 和 pi0-baai-emix 各完成了一次十任务联合训练。它们不是本批次的单任务模型，保留原产物且不纳入本批次比较。

## 模型与训练参数

- 模型：lerobot/pi0_base；全参数微调，不使用 LoRA，不冻结视觉编码器，不限制为 expert-only。
- 环境：BAAI A800-SXM4-80GB，复用 /tmp/emix-env；PyTorch/CUDA 版本沿用该环境归档。
- 每个模型 seed=0，steps=40,000，batch_size=32，grad_accum_steps=1，num_workers=8，save_freq=10,000，log_freq=100。
- 精度与执行：bfloat16、gradient_checkpointing=true、compile_model=true、video_backend=torchcodec。
- AdamW：learning rate=2.5e-5，weight decay=0.01，warmup=1,000，cosine decay=40,000，末端 learning rate=2.5e-6。
- 观测与动作：n_obs_steps=1，chunk_size=50，n_action_steps=50；归一化沿用 PI0 LeRobot 配置。

## 数据与 EMIX 规则

数据根目录：data/lerobot_v3。每个任务使用对应的单个 LeRobot 数据集目录；十个任务按各自 dataset.repo_id 单独加载。

EMIX 变体与 Baseline 使用同一任务、同一训练超参数。只在该任务内部选择 donor/anchor，不读取其他任务的帧，不创建跨任务配额或跨任务配对。图像/视频采用线性混合，alpha~Beta(2,2)，状态与语言使用 anchor，loss_weight=1.0；EMIX batch 概率按 logarithmic schedule 从 0.6 降至 0，detect_overlap=false。

每任务的 pooled_pairs.npy 单独保存于 data/pi0-baai-single-task/<task>/。此处 pooled 实现的来源列表只有当前任务一个 repo_id，因此不发生跨任务混合。索引使用项目已有 pooled_mix_index 逻辑，不执行数据哈希校验。首个任务预检生成 296,729 个配对，来自 blocks_ranking_rgb_left_oppo_cam 单任务数据；其他任务配对数待实际生成后记录。

## 执行与产物

人工队列配置：configs/scripts/pi0_baai_single_task_suite.yaml。单模型配置由 scripts/run_pi0_baai_single_task.py 生成。队列入口：bash scripts/baai_train_pi0.sh pi0-baai-single-task-suite，通过 scripts/experiment.py 运行。队列在 tmux 会话 pi0-baai-single-task 中运行；每个模型日志位于 logs/pi0-baai-single-task-suite/。

输出根目录：outputs/pi0-baai-single-task/<task>/<baseline|emix>/。每个模型完成后检查 040000 检查点并写入 .complete；队列全部完成后写 outputs/pi0-baai-single-task-suite/.complete。续跑时跳过已有有效完成标记的模型，并从各模型 last 检查点恢复未完成训练。

任务顺序按任务列表执行，每个任务先 baseline 后 emix。按此前十任务 PI0 日志估算，每个 baseline 约 11 小时、每个 EMIX 约 13.5 小时，20 个模型总耗时约 245 小时；实际时间以运行日志为准。

## 方法与状态

| 任务 | 变体 | 步数 | seed | 状态 |
|---|---|---:|---:|---|
| blocks_ranking_rgb_left_oppo_cam | baseline | 40,000 | 0 | 16:28 CST 已启动，模型初始化中 |
| blocks_ranking_rgb_left_oppo_cam | emix | 40,000 | 0 | 待启动 |
| blocks_ranking_size_left_oppo_cam | baseline | 40,000 | 0 | 待启动 |
| blocks_ranking_size_left_oppo_cam | emix | 40,000 | 0 | 待启动 |
| place_bread_basket_left_oppo_cam | baseline | 40,000 | 0 | 待启动 |
| place_bread_basket_left_oppo_cam | emix | 40,000 | 0 | 待启动 |
| place_bread_skillet_left_oppo_cam | baseline | 40,000 | 0 | 待启动 |
| place_bread_skillet_left_oppo_cam | emix | 40,000 | 0 | 待启动 |
| place_burger_fries_left_oppo_cam | baseline | 40,000 | 0 | 待启动 |
| place_burger_fries_left_oppo_cam | emix | 40,000 | 0 | 待启动 |
| place_can_basket_left_oppo_cam | baseline | 40,000 | 0 | 待启动 |
| place_can_basket_left_oppo_cam | emix | 40,000 | 0 | 待启动 |
| place_cans_plasticbox_left_oppo_cam | baseline | 40,000 | 0 | 待启动 |
| place_cans_plasticbox_left_oppo_cam | emix | 40,000 | 0 | 待启动 |
| place_dual_shoes_left_oppo_cam | baseline | 40,000 | 0 | 待启动 |
| place_dual_shoes_left_oppo_cam | emix | 40,000 | 0 | 待启动 |
| stack_blocks_two_left_oppo_cam | baseline | 40,000 | 0 | 待启动 |
| stack_blocks_two_left_oppo_cam | emix | 40,000 | 0 | 待启动 |
| stack_bowls_two_left_oppo_cam | baseline | 40,000 | 0 | 待启动 |
| stack_bowls_two_left_oppo_cam | emix | 40,000 | 0 | 待启动 |

## 决策记录

用户已明确确认单任务训练范围、十个任务、Base/EMIX 两种变体，共 20 个模型。训练参数继承 BAAI PI0 Base 与 EMIX 协议，seed 0。执行顺序采用按任务逐对运行（Base 后接同任务 EMIX）；任务与配置值记录在本文件和唯一人工配置中。

复现命令：tmux new-session -d -s pi0-baai-single-task 'cd /home/wushihan/EMIX && bash scripts/baai_train_pi0.sh pi0-baai-single-task-suite'
