# Hanging Mug retry20 结果与新一轮布局

- 检查时间：2026-12-19 12:33 CST
- 代号：left50/centered-v1，任务 `hanging_mug`
- 批次：`outputs/left50/centered-v1-retry20/hanging_mug`
- 状态：100 seeds 完成；规划 0/100；六张视角已发布，画面质量指标 5/6。
- 远端：BAAI-desktop，`/home/user/Projects/EMIX`，RoboTwin/emix。

## 实测诊断

retry20 使用 `constrain=free` 后仍 0/100。原判据 0/100，右臂静止 100/100。六视角质量是独立视觉指标，不影响规划结论。100/100 失败 seed 都记录首个规划失败动作组：59 个是两次 move 加 gripper 的三动作组，其中 57 个组内目标位置更接近 Rack 的包围盒、2 个距离相近；41 个为单 move，均对应 Mug 正 x 侧。历史记录未保存 move 调用序号，因此不能进一步推断单 move 是抬升还是撤退。

## 调整

源数据支持两个定位方向：Rack 目标组是主要失败类型，正 x Mug 的单 move 失败集中。下一版把 Rack 移到 `x=[-0.13,-0.08]`, `y=[-0.02,0.02]`，Mug 固定在左侧 `x=[-0.20,-0.16]`, `y=[-0.15,-0.10]`；保持 Rack 直立、底面贴桌、初始物体分离、原任务谓词与预设六相机不变。规划失败记录新增 `move_index`，继续诊断失败动作序号。

## 下一步与边界

新配置批次 retry21 以 seed 0–99 固定分母重测，随后验收六张视角。retry20 仅作为未达标历史，不能因更改布局而合并统计；retry21 未完成前，表中保留 0/100。
