# PI0.5 原始 Mix 训练完成

最后修改：2026-12-07 16:43 CST。

训练已于 2026-12-06 06:24:57 CST 成功结束，退出码 0，40000/40000 optimizer steps，最终日志 loss=0.0175。优化器训练进度条耗时 18:15:58。10k、20k、30k、40k 权重均存在，每个权重文件的张量头数据偏移与文件大小相符。last 指向 040000，.complete 存在，最终 optimizer、scheduler、RNG 和 training_step 状态已保存。检查时无训练进程。尚无本批次评估结果。

产物目录：outputs/pi05-baai-emix/checkpoints/。
日志：logs/pi05-baai-emix/pi05-baai-emix-20261204T160110Z-2809.log。

本次为单次完成状态核验，未设置轮询。


2026-12-08 单次核验：四个完整检查点已成功上传到 longRat/emix-pi05-ckpt-emix-1207。33 个文件，43,365,919,090 字节，远端清单和大小校验通过，退出码 0。详见 docs/logs/20261207-modelscope-emix-upload.md。
