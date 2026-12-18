# Place Fan 规划失败分析

- 检查时间：2026-12-19 01:21 CST
- 代号：left50/centered-v1，任务 `place_fan`
- 当前最好完整批次：centered-v1 规划 2/100；retry13 规划 1/100。
- 远端：BAAI-desktop，`/home/user/Projects/EMIX`，分支 `dev/ev-dg`。

## 测得现象

从两份固定 seed JSONL 汇总：主批 36/100、retry13 48/100 触发精确断言 `target_pose cannot be None for move action.`；主批另有 62/100、retry13 另有 51/100 规划返回 false。原图像和 seed 判定分离。规划成功 seed 72、88 与 retry13 seed 64 的目标分布覆盖正、负 x 侧，因此两侧并非绝对不可达。

## 当前判断和边界

旧 seed 明细没有首次失败动作字段，无法将全部 false 进一步归因于抓取阶段或放置阶段；断言记录提示无有效 move target pose，但不据此推断其余失败原因。最近提交的 pilot 诊断字段将保存首次失败动作及目标位置，用于下一批逐项判定。相机可见性不是规划失败原因或成功率条件。

## 下一步

等 hanging_mug retry20 完成后，使用新诊断字段对 Place Fan 固定 seed 0–99 复测并分析风扇姿态、模型与失败动作分布，再选择保持原判据的初始化/规划调整。
