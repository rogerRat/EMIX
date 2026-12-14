# PI0.5 多任务原始 Mix

最后修改：2026-12-05。状态：后台启动任务已提交，最近确认处于全局索引构建。

## 用户确认的语义

将全部十任务数据合并为一个数据池后执行 EMIX 和训练。任务标签仅用于来源追踪和 anchor 语言，不用于配对分流或采样配额。任务内与任务间候选使用同一规则。用户已授权按此定义启动。

数据读取使用 Baseline 相同的 MultiLeRobotDataset，保留十任务原始语言和汇总归一化统计。EMIX 在全量合并数据上重建全局 KD-tree 候选配对，复用原有位姿和动作过滤、全局候选上限及 HDBSCAN 聚类和噪声筛选。采用随机优先级均匀保留全局候选，沿用每 episode 1000 对的已有上限，3000 episodes 对应全局最多 3,000,000 对，任务标签不参与该过程。配对完成后随机交换 anchor 与 donor，语言和状态使用交换后的 anchor。动作窗口沿用 LeRobot 边界填充，EMIX 采用两来源有效窗口交集。

配对阈值：位置 0.02m，姿态 0.26rad，不同 episode，夹爪状态符号一致，尾部排除 2 帧，当前动作差异至少 0.05，未来 8 帧位移至少 0.002m、方向夹角至少 pi/6。没有任务比例或步幅抽样。HDBSCAN 沿用 min_cluster_size_ratio=0.01、min_samples=3、epsilon=0.05、alpha=1、eom。

## 训练配置

唯一人工配置为 configs/scripts/pi05_baai_emix.yaml。training 字段逐项与已完成 Baseline YAML 相同。初始化 lerobot/pi05_base，所有参数微调，batch 32，梯度累积 1，workers 8，seed 0，40,000 optimizer steps，每 10,000 步保存。bfloat16、torch.compile、gradient checkpointing 开启。AdamW 峰值学习率 2.5e-5，weight decay 0.075，warmup 1,000，cosine decay 40,000，末值 2.5e-6。单观测，action chunk 50。

线性图像混合，alpha~Beta(2,2)，状态与语言使用 anchor。两个动作分支共享输入、噪声和时间，损失为 alpha*L_A+(1-alpha)*L_B，整体权重 1。EMIX batch 概率继续使用已确认的对数调度 0.6 到 0。

数据为 /share/project/emix-zylong/EmixData1122/lerobot_v3，1,407,234 帧。
环境从迁移的 Baseline conda-pack 恢复至 /tmp/emix-env，PyTorch 2.10.0+cu128。
启动入口 bash scripts/baai_train_pi05_emix.sh，内部调用 scripts/experiment.py pi05-baai-emix --mode run。使用 tmux 会话 pi05-baai-emix。输出 outputs/pi05-baai-emix，日志 logs/pi05-baai-emix/latest.log。本批次仅训练，10k/20k/30k/40k 为后续评估交接点。


启动时间：2026-12-05 00:01:10 CST。按用户要求脱手，已停止启动日志事件监听，不设置轮询或自动巡检。全局索引生成及真实样本预处理验证通过后，同一启动任务将自动进入 40k 训练。尚未确认实际优化器步数。


2026-12-07 单次核验：训练于 2026-12-06 06:24:57 CST 成功完成。40k steps，退出码 0，四个里程碑权重完整，详见 results.md。
