# 2026-12-20 left50 范围、旧十项与语义改动审计

- 检查时间：2026-12-20 21:16 CST。
- 代号：left50/diagnostic-retry21。
- 远程范围：SSH 别名 BAAI-desktop；EMIX 路径 /home/user/Projects/EMIX、分支 dev/ev-dg；RoboTwin 子仓库 third_party/RoboTwin、分支 emix。
- 验收口径：主任务表 41 项候选中 37 项达到固定 seed 0–99 至少 10 次 plan_success，4 项未达标，9 项受限。旧十项按用户约定默认达标，则新 40 项为 27 项规划达标、4 项规划未达标、9 项受限未测。源 check_success、右臂静止、相机质量均独立于规划门槛；不得将 27 项表述为完整任务成功。
- 旧十项基线复核：RoboTwin HEAD 相对 50 项开发前基线 4b53363 的十个旧任务适配器全部不同。依此前授权恢复这十个文件到 4b53363，提交并推送 d45bbf1。当前恢复后的旧十项文件内容与该基线一致。
- 语义审计：新增任务中源目标判据改写数为 0；流程级语义变更 3 项：hanging_mug（直接左臂挂杯并调整 Rack 初态，用户已明确允许）、place_object_basket（改用另一篮子功能点与左臂回退处理，retry20 规划 10/100、源判据 0/100）、put_object_cabinet（左臂先开抽屉、释放、再抓物体放入，retry20 规划 0/100）。后两项的流程变化现向用户明确披露。
- 运行状态：docs/EXP.md 将 retry21 记为运行中，四项 seed 结果待验收。本次没有检查进程或继续轮询。
- 文件变更范围：本次远端只恢复 third_party/RoboTwin 的上述十个适配器，并记录本项目文档；未操作其他目录或服务器。
