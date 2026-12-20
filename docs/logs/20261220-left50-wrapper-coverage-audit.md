# 2026-12-20 左臂任务入口覆盖核验

- 检查时间：2026-12-20 16:35 CST
- 代号：left50/centered-v1
- 远端状态：EMIX 分支 `dev/ev-dg`，RoboTwin 子模块分支 `emix`；检查时根仓库 HEAD 为 `1096b36`，子模块 HEAD 为 `6aabc49`，两边工作树干净。
- 原任务数量：从 `third_party/RoboTwin/description/task_instruction/` 的原始说明名称去除相机生成变体与 11 个既有左臂兼容别名后得到 50 项。
- 候选数量：41 项；六个相机目录各有 41 个入口，六目录的任务名集合完全一致，缺失数 0。
- 配置：41 项与六视角对应的 `task_config/left/<camera>/` 文件缺失数 0。
- 受限清单：`dump_bin_bigbin`、`grab_roller`、`handover_block`、`handover_mic`、`lift_pot`、`pick_diverse_bottles`、`pick_dual_bottles`、`put_bottles_dustbin`、`scan_object`；与 `docs/SingleArmTaskDev.md` 表格一致。
- 本次只做只读静态核验并补充文档，没有启动或查询 seed 进程，未改任务实现、成功谓词或相机位姿。静态覆盖不能替代每项 100-seed 与画面验收。
- 远端命令：Python 3 统计各相机目录任务包装器集合与配置文件；读取 `description/task_instruction` 名称集合并与候选实现对照；检查分支与工作树状态。
- 独立任务数交叉核验：RoboTwin 顶层 `envs/*.py` 共 54 个模块；剔除 `_GLOBAL_CONFIGS`、`_base_task`、`model_utils` 三个框架模块及另存的 `click_bell_left` 单左臂实验模块后，得到 50 个原始任务模块。41 个候选名与其完全匹配，差集为同一组 9 项。
