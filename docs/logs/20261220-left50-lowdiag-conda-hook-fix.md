# 2026-12-20 低成功率验收批次 Conda hook 修复

- 操作时间：2026-12-20 16:20 CST。
- 批次：left50/diagnostic-retries-19-20。
- 第二次 detached 会话已启动 runner，但在 Conda activate.d/~cuda-nvcc_activate.sh 第 41 行退出：NVCC_PREPEND_FLAGS 未绑定。seed 文件尚未产生；这是 activation hook 对继承 shell nounset 的兼容问题。
- 修复：runner 启动时显式 set +u，并在 conda activate 前保留或初始化 NVCC_PREPEND_FLAGS、NVCC_APPEND_FLAGS。项目随附 tmux library path 仍由 runner 设置，tmux 本体启动时也会带该路径。
- 影响：第二次运行未开始任何 seed，没有输出覆盖。
- 下一步：确认旧 detached session 已退出，再以同一批次启动；成功启动后不轮询，按半小时节奏检查。
