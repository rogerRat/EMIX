# 2026-12-20 left50 retry21 实际启动更正

- 检查时间：2026-12-20 21:55 CST。
- 代号：left50/diagnostic-retry21。
- 核验依据：远程目标 tmux session emix-left50-retry21 不存在；项目 tmux 二进制返回 cannot find session。原记载的 logs/left50-diagnostic-retry21.log 不存在，Place Shoe、Rotate QR Code、Stack Bowls Three、Put Object Cabinet 四项输出与完成标记也不存在。原日志登记已启动但没有对应执行证据，按未实际启动更正。
- 实际操作：使用项目自带 tmux 和 scripts/temp/run_left50_retry21.sh，以 detached session emix-left50-retry21 提交同一 retry21 串行批次；tmux new-session 命令退出码 0。运行任务为四项固定 seed 0–99，顺序与 exp.md 一致，实验代码保持 RoboTwin emix 已推送版本。
- 本次执行之后不查询会话或 seed 中途进度。正式结果以四项各自 summary.json、100 条 seeds.jsonl、.complete 和六视角结果为准。
- 本轮代码改动：0；语义改动：0。原因：补启动已登记但实际不存在的同一批次，无新代码变更。
- 后续：按已设置的定时触发检查完整结果；未完整时不启动重叠批次。
