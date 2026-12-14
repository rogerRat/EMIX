# PI0 多任务全数据池 EMIX

最后修改：2026-12-12。状态：配置与 mock 验证已完成，准备在 `pi0-baai-baseline` 之后串行启动。

## 基础信息
- 代号：`pi0-baai-emix`
- 目标：在与 `pi0-baai-baseline` 完全相同的十任务数据池、全参数微调与优化器设置下，验证默认 EMIX（直接视频线性叠加 + `Beta(2, 2)`）对 PI0 的微调效果。
- 配置文件：`configs/scripts/pi0_baai_emix.yaml`（生成 `configs/scripts/pi0_baai_emix/train.yaml`）
- 启动入口：`bash scripts/baai_train_pi0.sh pi0-baai-emix`（或 `pi0-baai-all` 串行队列）
- 输出目录：`outputs/pi0-baai-emix/`
- 日志目录：`logs/pi0-baai-emix/latest.log`

## EMIX 配置（默认实践）
- 混合方式：`image_mode: linear`（直接视频/图像帧线性叠加，非 `patch` 实现）
- 混合系数分布：`alpha_mode: beta`，`beta: 2.0`（即 $\text{Beta}(2, 2)$）
- 状态与损失：`state_mode: anchor`，`loss_weight: 1.0`，`detect_overlap.enable: false`
- 批概率调度：`scheduler.type: logarithmic`，`start_batch_prob: 0.6`，`end_batch_prob: 0.0`
- 池化索引：`pair_scope: pooled`，复用 `data/pi05-baai-emix/pooled_pairs.npy`（符号链接至 `data/pi0-baai-emix/pooled_pairs.npy`，2,858,977 组全池配对）

## 训练配置
- 与 `pi0-baai-baseline` 逐项一致：`lerobot/pi0_base`、全参数微调、`batch_size: 32`、`steps: 40000`、`save_freq: 10000`、`optimizer_lr: 2.5e-5`、`optimizer_weight_decay: 0.01`、`bfloat16`、`gradient_checkpointing: true`、`compile_model: true`。
