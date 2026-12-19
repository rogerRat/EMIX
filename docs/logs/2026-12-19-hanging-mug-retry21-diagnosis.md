# Hanging Mug retry21 结果分析与 retry22

- 检查时间：2026-12-19 13:09 CST
- 代号：left50/centered-v1，任务 `hanging_mug`
- retry21 状态：seed 0–99 完成；规划 0/100；原判据 0/100；右臂静止 100/100；六视角图像齐全，像素质量 5/6。
- 输出：`outputs/left50/centered-v1-retry21/hanging_mug`
- 远端：BAAI-desktop，`/home/user/Projects/EMIX`，RoboTwin/emix。

## 实测结果

100 个 seed 的首次失败均为 `move_index=2`，对应 `play_once` 中 `place_actor` 组的两次 move 加 release gripper；抓取与抬升步骤没有先报告失败。此记录将 retry20 的诊断定位收紧到放置阶段。Retry21 的六张预设视角齐全，独立相机质量指标 5/6；每张图物体像素占比在 2.81%–3.35% 之间。视觉指标不参与规划成功率。

## 分析与调整

retry20 放宽 `align` 为 `free` 后仍 0/100；retry21 再把 Rack 移近左臂工作区并限制 Mug 在负 x 侧，仍 0/100。因此目前证据指向放置末端姿态/接近轴，而不是可见性或初始抓取。源 `check_success` 只按 Mug 功能点位置、高度和右夹爪打开状态判定，不要求 Mug 四元数与 Rack 对齐。

RoboTwin/emix 提交 `488a515206abaebeb87bea0382e386732fe2d234` 将 target pose 的四元数改为抓取后 Mug 功能点当前四元数，并使用 `pre_dis_axis='grasp'`，保持规划目标位置、物体与 Rack 初始化及相机不变。此改动只放宽 source predicate 未要求的姿态对齐。

## 下一步

retry22 固定 seed 0–99 与六视角验收已启动。待完整 summary 出现后比较 move_index 失败分布；若仍为 0/100，再据末端目标和 planner 输出调整，不更改源谓词或预设相机。
