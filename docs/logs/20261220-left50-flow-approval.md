# 2026-12-20 left50 两项流程改动用户确认

- 确认时间：2026-12-20 21:34 CST。
- 代号：left50/diagnostic-retry21。
- 用户确认并批准 place_object_basket 与 put_object_cabinet 的流程改动，要求涉及右臂回退或位置选臂的逻辑全部只使用左臂。
- 核验范围：远程 BAAI-desktop，EMIX /home/user/Projects/EMIX 的 dev/ev-dg；RoboTwin 子仓库 emix。当前工作区干净。
- 实际左臂入口静态核对：place_object_basket_left_oppo_cam 继承 PlaceObjectBasketCenteredLeft；该类将 arm_tag 固定为 left，主流程和篮子回退均沿用该 arm_tag，没有 opposite 或位置选臂分支。put_object_cabinet_left_oppo_cam 继承 PutObjectCabinetCenteredLeft；该类固定 ArmTag('left')，开抽屉与放物体均使用左臂。
- 两类任务的物体左右侧仅用于初始化采样，不用于选择机械臂。RoboTwin 原始双臂源任务保留不变，实际 left-oppo-cam 入口使用 left-only 覆盖实现。
- 结果：当前两项实现已符合用户批准版本，无需再改代码；未运行测试或实验，未轮询 retry21。
- 下一步：retry21 仍按现有记录等待既定验收结果；不改变本批运行。
