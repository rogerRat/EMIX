# PI0.5 多任务原始 Mix 评测

最后修改：2026-12-08。

来源仓库 longRat/emix-pi05-ckpt-emix-1207。严格按 40k、30k、20k、10k 顺序；每个检查点完成全部十任务后再进入下一检查点。每任务 100 episodes，seed 0，共 40 次任务评测、4000 episodes。sources、提示词和全部仿真参数已逐项核对与现有 Baseline 40k 协议一致。piper_distance=0.6，保存视频，视频帧率10。评测实现版本 robotwin-main-aligned-20261105。推理沿用 Baseline eager 模式，不进行训练时的数据增强。

复用策略环境 /root/autodl-tmp/conda-envs/emix 与仿真环境 emix-twin。GPU RTX 5090 32GB。代码在 /root/EMIX，outputs/ 软链接到 /root/autodl-tmp/EMIX/outputs。

只下载评测所需的 pretrained_model 文件，包含模型、配置、dataset_stats 和 train_config。下载采用断点续传及有限失败重试，校验来源文件大小及 safetensors 头与载荷长度，不执行额外哈希校验。下载目标 outputs/pi05-baai-emix/checkpoints/<step>/pretrained_model。

入口 bash scripts/start_pi05_baai_emix_eval.sh，内部调用 scripts/experiment.py pi05-baai-emix-eval --mode run。人工配置 configs/scripts/pi05_baai_emix_eval.yaml。tmux 会话 pi05-emix-eval-40-to-10k。日志 logs/pi05-baai-emix-eval/runner.log 与 <step>/<task>.log，产物 outputs/pi05-baai-emix-eval/<step>/eval/<task>。已有完成任务按 checkpoint 路径及100回合指标跳过。全部完成时生成 outputs/pi05-baai-emix-eval/.complete。

首次启动先拉取 40k，校验后自动评测十任务；其后依次拉取、评测30k、20k、10k。按用户要求提交并确认运行后脱手，不设置轮询、自动巡检或关机。

| 检查点 | 任务 | 状态 | 结果 |
|---|---|---|---|
| 40k | blocks_ranking_rgb_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 40k | blocks_ranking_size_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 40k | place_bread_basket_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 40k | place_bread_skillet_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 40k | place_burger_fries_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 40k | place_can_basket_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 40k | place_cans_plasticbox_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 40k | place_dual_shoes_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 40k | stack_blocks_two_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 40k | stack_bowls_two_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 30k | blocks_ranking_rgb_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 30k | blocks_ranking_size_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 30k | place_bread_basket_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 30k | place_bread_skillet_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 30k | place_burger_fries_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 30k | place_can_basket_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 30k | place_cans_plasticbox_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 30k | place_dual_shoes_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 30k | stack_blocks_two_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 30k | stack_bowls_two_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 20k | blocks_ranking_rgb_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 20k | blocks_ranking_size_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 20k | place_bread_basket_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 20k | place_bread_skillet_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 20k | place_burger_fries_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 20k | place_can_basket_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 20k | place_cans_plasticbox_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 20k | place_dual_shoes_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 20k | stack_blocks_two_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 20k | stack_bowls_two_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 10k | blocks_ranking_rgb_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 10k | blocks_ranking_size_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 10k | place_bread_basket_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 10k | place_bread_skillet_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 10k | place_burger_fries_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 10k | place_can_basket_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 10k | place_cans_plasticbox_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 10k | place_dual_shoes_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 10k | stack_blocks_two_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |
| 10k | stack_bowls_two_left_oppo_cam | 已提交，按顺序执行 | 尚无结果 |


启动网络修复：直连 resolve/master 速度约18KB/s，国内域名对应仓库404，学术加速SSL连接超时。已验证同仓库下载 API 的 1MiB Range 响应与原始文件片段一致，切换到 modelscope.ai 下载 API，对大文件使用 aria2 的16连接断点续传。原直连日志保存在 runner-direct-network.log。
