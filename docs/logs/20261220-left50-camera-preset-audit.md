# 2026-12-20 固定相机预设与旧图审计

- 检查时间：2026-12-20 17:15:43 CST
- 子模块历史：初始六机位提交 `4640cc4`；临时正面变更 `7306d3c`、`6dfce74`；恢复预设 `a725cd2`。当前 `6aabc49` 中六个 CameraSpec 与 `4640cc4` 相同；原正面位姿为 `(0, -0.30, 0.8)`。
- 主表 41 个完整输出的 front revision 统计：28 个 `preset-front-v1`、13 个 `raised-front-v1`。13 个过期正面图中 10 个有 `cen_arm_front_cam-original.png`，3 个无备份；不可把图文件存在误写为相机位置验收完成。
- 已在 `scripts/temp/restore_original_front_views.py` 准备定点恢复脚本。它检查当前 CameraSpec 必须等于初始预设，仅用已记录 seed 重渲染过期正面图并更新独立像素报告/文档，不运行规划，不改机位，不重跑 seed。脚本通过 Python 语法检查，尚未运行。
- 为避免与 seed runner 的仿真竞争，等当前批次完成后再运行；期间不查看 runner 状态。
