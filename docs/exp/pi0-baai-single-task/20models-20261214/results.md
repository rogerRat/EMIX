# PI0 十任务单任务 Base/EMIX 训练结果

最后修改：2026-12-14 16:28 CST。批次：pi0-baai-single-task/20models-20261214。状态：运行中（首个 Baseline 模型初始化）。

共 20 个单任务模型，目前尚无训练结果指标。首次 Base 与 EMIX 预检均通过；blocks_ranking_rgb_left_oppo_cam 的 EMIX 配对索引已独立生成并验证，两侧来源都属于该任务。队列于 2026-12-14 16:28 CST 在 tmux pi0-baai-single-task 中启动。16:32 CST 复核时 train.py 主进程约 3.6 CPU 核负载，8 个数据 worker 活跃，GPU 已分配约 9.2 GiB，进度仍为 0/40,000。此前同环境 PI0 训练在 compile_model 启动后首步耗时约 9 分 19 秒，故当前视为模型编译初始化阶段。

此前十任务联合训练的两个模型及指标记录在相邻批次的结果文档中，不纳入本批次。

| 任务 | 变体 | 状态 | 实际步数 | 最终 loss | 检查点 |
|---|---|---|---:|---:|---|
| blocks_ranking_rgb_left_oppo_cam | baseline | 初始化中 | 0 | - | 待生成 |
| blocks_ranking_rgb_left_oppo_cam | emix | 待启动 | - | - | - |
| blocks_ranking_size_left_oppo_cam | baseline | 待启动 | - | - | - |
| blocks_ranking_size_left_oppo_cam | emix | 待启动 | - | - | - |
| place_bread_basket_left_oppo_cam | baseline | 待启动 | - | - | - |
| place_bread_basket_left_oppo_cam | emix | 待启动 | - | - | - |
| place_bread_skillet_left_oppo_cam | baseline | 待启动 | - | - | - |
| place_bread_skillet_left_oppo_cam | emix | 待启动 | - | - | - |
| place_burger_fries_left_oppo_cam | baseline | 待启动 | - | - | - |
| place_burger_fries_left_oppo_cam | emix | 待启动 | - | - | - |
| place_can_basket_left_oppo_cam | baseline | 待启动 | - | - | - |
| place_can_basket_left_oppo_cam | emix | 待启动 | - | - | - |
| place_cans_plasticbox_left_oppo_cam | baseline | 待启动 | - | - | - |
| place_cans_plasticbox_left_oppo_cam | emix | 待启动 | - | - | - |
| place_dual_shoes_left_oppo_cam | baseline | 待启动 | - | - | - |
| place_dual_shoes_left_oppo_cam | emix | 待启动 | - | - | - |
| stack_blocks_two_left_oppo_cam | baseline | 待启动 | - | - | - |
| stack_blocks_two_left_oppo_cam | emix | 待启动 | - | - | - |
| stack_bowls_two_left_oppo_cam | baseline | 待启动 | - | - | - |
| stack_bowls_two_left_oppo_cam | emix | 待启动 | - | - | - |

设计文档：[exp.md](exp.md)。
