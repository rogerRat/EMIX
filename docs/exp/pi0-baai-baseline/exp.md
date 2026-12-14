# PI0 多任务全参数 Baseline

最后修改：2026-12-12。状态：配置与 mock 验证已完成，准备启动。

## 基础信息
- 代号：`pi0-baai-baseline`
- 目标：在十个 `*_left_oppo_cam` 任务（共 1,407,234 帧，3000 episodes）上完成 `lerobot/pi0_base` 的全参数微调基线，产出 10k/20k/30k/40k 里程碑权重用于后续评估。
- 配置文件：`configs/scripts/pi0_baai_baseline.yaml`（生成 `configs/scripts/pi0_baai_baseline/train.yaml`）
- 启动入口：`bash scripts/baai_train_pi0.sh pi0-baai-baseline`（或 `pi0-baai-all` 串行队列）
- 输出目录：`outputs/pi0-baai-baseline/`
- 日志目录：`logs/pi0-baai-baseline/latest.log`

## 训练配置（严格对齐 PI0.5 全参数方式，优化器采用 LeRobot PI0 官方默认）
- 初始化权重：`lerobot/pi0_base`
- 训练方式：全参数微调（无 LoRA，`freeze_vision_encoder: false`，`train_expert_only: false`）
- 设备与精度：1x NVIDIA A800-SXM4-80GB，`bfloat16`，`gradient_checkpointing: true`，`compile_model: true`
- 步数与保存：`steps: 40000`，`save_freq: 10000`，`log_freq: 100`
- 批大小与数据：`batch_size: 32`，`grad_accum_steps: 1`，`num_workers: 8`，`video_backend: torchcodec`，`seed: 0`
- 优化器与调度：`optimizer_lr: 2.5e-5`，`optimizer_weight_decay: 0.01`（LeRobot `PI0Config` 官方默认），`scheduler_warmup_steps: 1000`，`scheduler_decay_steps: 40000`，`scheduler_decay_lr: 2.5e-6`
- 动作与观测：`n_obs_steps: 1`，`chunk_size: 50`，`n_action_steps: 50`，`MEAN_STD` 归一化
