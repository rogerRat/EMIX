# 2026-12-20 Basket retry17 最终结果与回退修正

- 检查时间：2026-12-20 16:00 CST；批次：left50/centered-v1-retry17。
- 会话 left50-basket17 已不存在；place_object_basket 输出有 .complete、100 行 seed 记录及 summary.json。规划 0/100、源判据 0/100、右臂静止 93/100；6 个 PNG 齐全，视角质量 5/6。当前值由 seeds.jsonl 的 plan 字段直接计数。
- 失败动作：首次 move_index=1 有 31 seed、move_index=2 有 62 seed；93 seed 进入 fallback，其 move_index=3 末端目标 z 为 1.17619–1.20259 m，均失败。旧回退向负 x 平移 0.15 m 并抬高 0.15 m，目标落在篮子外且过高。
- 修复：place_object_basket 现在保留最近功能点为主目标，首次规划失败后转向另一个功能点；布局日志新增两个功能点。源 check_success 与六相机不变。
- Cabinet 修复：retry17 实测为规划 1/100，源 0/100，右臂 92/100，视角 5/6。对 0ec504c 代码核对确认没有打开抽屉或显式设置关节；将旧文档错误更正。retry20 改为左臂先抓把手、拉四次、释放后再抓放物体。
- 下一步：脚本 scripts/exp/left50/run_low_success_diagnostics.sh 将 Basket、Shoe、Cabinet、QR、Stack Bowls 串行执行固定 seed 0–99；启动前语法与 emix-twin 导入准备已通过。暂未启动，待代码与文档推送完成。
