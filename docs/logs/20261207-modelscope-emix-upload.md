# PI0.5 EMIX ModelScope 上传

最后修改：2026-12-07。

仓库：https://modelscope.ai/models/longRat/emix-pi05-ckpt-emix-1207。

已使用项目根目录 ms_token.txt 直接传入 SDK token 参数，账号验证为 longRat。上传四个完整检查点 010000、020000、030000、040000，包含各自 pretrained_model 和现存 training_state 文件。凭证内容未写入日志。

启动会话为 emix-modelscope-upload。入口 scripts/upload_pi05_emix_modelscope.sh，日志 logs/modelscope-emix-1207/upload.log，退出码文件 upload.exit，成功且远端文件清单大小校验全部通过后生成 .complete。当前已创建仓库并开始上传 010000。上传程序对已有且文件清单大小一致的检查点跳过重传。


按用户要求，确认账号校验成功、仓库已创建、010000 检查点上传开始后脱手。已停止完成通知监听，不轮询。后台 tmux 上传任务继续执行，最终远端校验结果尚未确认。


2026-12-08 12:24 CST 单次核验：上传已完成。最终日志 COMPLETE，退出码 0，成功标记存在。四个检查点共 33 个文件、43,365,919,090 字节，上传程序已对远端文件清单及大小完成验证。完成标记时间为 2026-12-08 04:35 CST。仓库 https://modelscope.ai/models/longRat/emix-pi05-ckpt-emix-1207。
