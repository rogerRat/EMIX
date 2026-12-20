# 2026-12-20 低成功率验收批次启动修复

- 操作时间：2026-12-20 16:15 CST。
- 批次：left50/diagnostic-retries-19-20。
- 首次 tmux 调用未执行，报 libutempter.so.0 缺失；按项目既有脚本将 scripts/temp/runtime/usr/lib/x86_64-linux-gnu 加入 LD_LIBRARY_PATH 后创建会话。
- 随后的 session 在 Conda 激活前退出，原因是 runner 的 set -u 触发环境脚本中 NVCC_PREPEND_FLAGS 未绑定错误。没有 seed 行产生。
- 修复：runner 采用项目既有 set -eo pipefail，并自行设置项目 tmux 运行库目录。已知 prepare 检查无需 set -u；seed 任务将由 emix-twin 正常激活后再启动。
- 输出路径：logs/left50-low-success-diagnostics-retry20.log；本次失败发生在实验启动前。
- 下一步：使用修正后的 runner 重新建立 detached tmux 会话；确认启动后停止检查，按半小时节奏再取一次状态。
