# BAAI 项目与数据目录调整

最后修改：2026-12-07。

项目实际目录为 /home/wushihan/EMIX，代码、Git 元数据、配置、脚本、文档和日志均迁入该用户级目录。原共享项目目录 /share/project/emix-zylong/EMIX 已移除。

项目 data/ 软链接到 /share/project/emix-zylong/data。data/lerobot_v3、data/emix_index_v3、data/EmixData1122 和 data/hf-cache 分别访问共享数据及缓存。项目 outputs/ 软链接到 /share/project/emix-zylong/outputs，包含 Baseline 与 EMIX 全部检查点。代码迁移采用文件相对路径、大小及软链接目标核对。训练历史快照内的旧路径用于记录原始执行环境。当前人工配置、生成配置、全局配对 manifest 和启动脚本已适配新布局。

待上传仓库为 longRat/emix-pi05-ckpt-emix-1207，服务地址 https://modelscope.ai。用户将在 /home/wushihan/EMIX/ms_token.txt 创建 token 文件。上传脚本 scripts/upload_pi05_emix_modelscope.py 直接读取该文件，校验登录用户 longRat，再上传 10k/20k/30k/40k 完整检查点目录，并通过远端文件清单和大小验证。已存在且清单大小匹配的检查点会跳过。

当前状态：目录修复与上传脚本准备完成，等待用户创建 token 文件后执行上传。
