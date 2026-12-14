# PI0.5 BAAI 40k checkpoint: ten-task RoboTwin evaluation

Completed 2026-12-04 on `emix` (RTX 5090). Checkpoint: `outputs/pi05-baai-baseline/checkpoints/040000/pretrained_model` from ModelScope `longRat/emix-pi05-ckpt-base-1130`. Evaluation seed 0; 100 expert-filtered episodes per task; Piper distance 0.6 m. The runner completed all ten tasks and wrote `outputs/pi05-baai-eval-40k/.complete`. Raw metrics and videos are under `outputs/pi05-baai-eval-40k/eval/`; logs are under `outputs/pi05-baai-eval-40k/logs/`.

| Task | Successes / episodes | Success rate |
|---|---:|---:|
| blocks_ranking_rgb_left_oppo_cam | 81/100 | 81% |
| blocks_ranking_size_left_oppo_cam | 53/100 | 53% |
| place_bread_basket_left_oppo_cam | 60/100 | 60% |
| place_bread_skillet_left_oppo_cam | 89/100 | 89% |
| place_burger_fries_left_oppo_cam | 46/100 | 46% |
| place_can_basket_left_oppo_cam | 39/100 | 39% |
| place_cans_plasticbox_left_oppo_cam | 32/100 | 32% |
| place_dual_shoes_left_oppo_cam | 17/100 | 17% |
| stack_blocks_two_left_oppo_cam | 70/100 | 70% |
| stack_bowls_two_left_oppo_cam | 77/100 | 77% |
| **Total** | **564/1000** | **56.4%** |

The BAAI parent repository references a RoboTwin submodule revision unavailable from its remote. This evaluation used the fork `emix` branch with last source revision date 2026-10-28, as recorded in `docs/EXP.md`; retain this source difference when comparing with other results. Evaluation disabled torch compilation at runtime. The checkpoint and training settings were unchanged.

---

# SmolVLA 微调步数探索结果

批次：`multi-v0-searchparam`  
状态：完成  
训练日期：2026-11-05 至 2026-11-06（按输出目录中的评估时间戳）

## 目的与协议

评估十任务 SmolVLA Baseline 的成功率是否随微调步数增加而改善。本批次从 `lerobot/smolvla_base` 初始化，并从已完成的 100k Baseline checkpoint 续训至 400k。训练 seed 为 0；batch size 为 8，`num_workers` 为 16；其余优化器、策略、数据和评估配置沿用 multi-v0 Baseline。本实验只改变训练总步数，未使用 EMIX。每个检查点对十项任务各评估 100 episodes，共 4 个步数 × 10 项任务 × 100 回合 = 4,000 回合。

## 逐任务结果

数值为成功回合数/100（成功率）。

| 任务 | 100k | 200k | 300k | 400k |
|---|---:|---:|---:|---:|
| blocks_ranking_rgb | 1/100 (1%) | 4/100 (4%) | 3/100 (3%) | 2/100 (2%) |
| blocks_ranking_size | 0/100 (0%) | 1/100 (1%) | 0/100 (0%) | 0/100 (0%) |
| place_bread_basket | 0/100 (0%) | 0/100 (0%) | 0/100 (0%) | 0/100 (0%) |
| place_bread_skillet | 11/100 (11%) | 13/100 (13%) | 15/100 (15%) | 14/100 (14%) |
| place_burger_fries | 4/100 (4%) | 3/100 (3%) | 6/100 (6%) | 6/100 (6%) |
| place_can_basket | 12/100 (12%) | 21/100 (21%) | 16/100 (16%) | 14/100 (14%) |
| place_cans_plasticbox | 0/100 (0%) | 0/100 (0%) | 0/100 (0%) | 0/100 (0%) |
| place_dual_shoes | 1/100 (1%) | 0/100 (0%) | 0/100 (0%) | 0/100 (0%) |
| stack_blocks_two | 0/100 (0%) | 2/100 (2%) | 0/100 (0%) | 1/100 (1%) |
| stack_bowls_two | 31/100 (31%) | 44/100 (44%) | 39/100 (39%) | 33/100 (33%) |
| **合计** | **60/1000 (6.0%)** | **88/1000 (8.8%)** | **79/1000 (7.9%)** | **70/1000 (7.0%)** |

## 结果解读

在本次单训练 seed 的观测中，200k 的十任务平均成功率最高（8.8%）；继续训练至 300k 和 400k 后，平均成功率分别为 7.9% 和 7.0%。200k 相比重新评估的 100k 高 2.8 个百分点，但优势没有随训练延长而保持。任务间表现差异明显：`stack_bowls_two` 在四个步数下均有成功（31%–44%），`place_bread_skillet` 为 11%–15%；`place_bread_basket` 与 `place_cans_plasticbox` 在所有步数均为 0%。因此，这批结果不支持“单纯增加微调步数即可稳定改善十任务总体表现”的判断。若选择 checkpoint，200k 是本批次观测到的总体最佳点，但需要额外训练 seed 验证其稳定性。

## 证据与限制

- 原始逐回合指标：`outputs/multi-v0-searchparam/eval/<步数>/<任务>/.../metrics.json`。每个步数均核对到 10 份 metrics，每份记录 100 episodes；汇总成功数分别为 60、88、79、70。
- 实验协议与执行记录：`docs/EXP.md`、`configs/scripts/multi_v0_searchparam.yaml`；执行入口：`scripts/run_multi_v0_searchparam.py`。
- 本报告为单训练 seed、每任务每检查点 100 回合的描述性结果；没有跨 seed 方差估计或显著性检验。不同 checkpoint 的评估回合也不构成严格配对比较。
- 原始 400k 模型与训练状态 checkpoint 已在结果归档后按用户指示删除；逐任务 metrics、日志和本报告保留。

---

# Experiment Results

正式实验结果汇总索引。每个结果页记录协议、数据来源、逐任务 metrics 和结论边界。

## 统一结果汇报格式

对于包含 Baseline、Mix、Patch 三个实验臂的实验，每个任务及总体汇总都必须同时报告五项：Baseline 原始结果、Mix 原始结果、Patch 原始结果、Mix − Baseline、Patch − Baseline。不得只报三种原始结果或只报差值。原始结果需包含成功次数/总评估次数及成功率；差值以百分点（pp）表示，正值代表高于 Baseline，负值代表低于 Baseline，零代表持平。其他实验臂也按同一规则报告：给出每个实验臂自身的结果，并给出该实验臂减去 Baseline 的差值。后续口头进度和结果汇报沿用此格式，并说明汇总样本数。

| 实验 | 日期 | 状态 / 结论 | 详情 |
|---|---|---|---|
| v0-pi05-paramsearch：π0.5 batch 1 试运行 | 2026-11-07–09 | 已停止并归档；10k 为 0.4%，20k 为 0.7%，30k 仅五任务完成；旧权重已删除。 | [结果报告](results/20261109-pi05-batch1-pilot.md)；原始指标：`outputs/v0-pi05-paramsearch/eval/` |
| v0-pi05-accum300k：π0.5 有效 batch 32 + LR 修复 | 2026-11-15– | 训练中；100k/200k/300k 各十任务 100ep；尚无正式结果。 | [结果报告](results/20261115-pi05-accum300k.md)；原始指标：`outputs/v0-pi05-accum300k/eval/` |
| multi-v0-searchparam：SmolVLA 微调步数探索 | 2026-11-05–06 | 已完成；200k 的十任务平均成功率最高，为 8.8%；单 seed 描述性结果。 | [结果报告](RESULT.md)；原始指标：`outputs/multi-v0-searchparam/eval/` |
| sin-v0-patch，left_oppo_cam | 2026-10-30 | 有效十任务批次；BaselineDP 38.7%，Mix DP 38.3%，Patch DP 38.3%。单 seed 描述性结果。 | [Patch 批次结果](results/20261030-sin-v0-patch-results.md) |
| sin-v0-patch，场景背景被误当作 Patch 前景 | 2026-10-22 | 无效批次，已作废，不纳入比较。 | [错误批次记录](results/20261022-sin-v0-patch-scene-background-bug-invalid-run.md) |
| sin-v0-patch，早期掩码错误运行 | 2026-10-22 | 无效批次，已作废，不纳入比较。 | [早期错误记录](results/20261022-sin-v0-patch-bug-invalid-run.md) |
| 10-task 500ep EMIX 回归审计 | 2026-09-11 | 完成；结果限制和逐任务分析见报告。 | [回归审计](results/20260911-top500-emix-regression-audit.md) |
| EMIX 历史结果比较 | 2026-09-11 | 历史跨批次比较，受配置差异限制。 | [历史比较](results/20260911-emix-historical-comparison.md) |
| 消融任务级结果 | 2026-09-16 | 完成；描述性结果。 | [消融结果](results/20260916-ablation-task-level-results.md) |
| 视角实验汇总 | 历史 | 汇总见报告。 | [视角实验](results/viewpoint_experiment_summary.md) |
| TorchCodec / FFmpeg 运行环境 | 2026-10-29 | 环境修复记录，非实验结果。 | [运行环境记录](results/20261029-torchcodec-ffmpeg-runtime.md) |
# sin-v0 实验结果

最后修改：2026-11-02 19:22 CST。

## 统计口径与条件

- 成功率差值为实验组成功率减去同任务 Baseline 成功率，单位为百分点（pp），不是相对百分比。每份正式评估均为 100 回合。
- Patch 正式批次使用 left_oppo_cam、每任务 300 条专家轨迹、训练 seed 0、30,000 步、评估 seed 0；Baseline DP、图像 Mix DP 和实例掩码 Patch DP 各有 10 个任务的完整评估。Patch 使用修正后的任务物体实例掩码。
- Seg 批次使用相同的视角、训练步数和评估回合数；Seg-Mix 与 Seg-Patch 启用 segment_wise。Overlap 0.33 两组还启用重叠检测与 refuse_ratio=0.33。2026-11-02 在 place_burger_fries 两项 Overlap 评估完成后停止任务队列，不再运行后续单任务。

## 有效正式结果：sin-v0-patch-oppo

| 任务 | Baseline DP | 图像 Mix DP | Mix − Baseline | Patch DP | Patch − Baseline |
|---|---:|---:|---:|---:|---:|
| blocks_ranking_rgb | 11/100 (11%) | 14/100 (14%) | +3 pp | 11/100 (11%) | 0 pp |
| blocks_ranking_size | 6/100 (6%) | 2/100 (2%) | -4 pp | 2/100 (2%) | -4 pp |
| place_bread_basket | 22/100 (22%) | 31/100 (31%) | +9 pp | 18/100 (18%) | -4 pp |
| place_bread_skillet | 87/100 (87%) | 93/100 (93%) | +6 pp | 94/100 (94%) | +7 pp |
| place_burger_fries | 18/100 (18%) | 11/100 (11%) | -7 pp | 18/100 (18%) | 0 pp |
| place_can_basket | 56/100 (56%) | 50/100 (50%) | -6 pp | 52/100 (52%) | -4 pp |
| place_cans_plasticbox | 12/100 (12%) | 11/100 (11%) | -1 pp | 4/100 (4%) | -8 pp |
| place_dual_shoes | 30/100 (30%) | 44/100 (44%) | +14 pp | 37/100 (37%) | +7 pp |
| stack_blocks_two | 65/100 (65%) | 43/100 (43%) | -22 pp | 59/100 (59%) | -6 pp |
| stack_bowls_two | 80/100 (80%) | 84/100 (84%) | +4 pp | 88/100 (88%) | +8 pp |
| **10 任务合计** | **387/1000 (38.7%)** | **383/1000 (38.3%)** | **-0.4 pp** | **383/1000 (38.3%)** | **-0.4 pp** |

来源：/root/autodl-tmp/outputs/sin-v0-patch-oppo/formal/eval/ 下 30 份 metrics.json；批次配置见 configs/scripts/run_sin_v0_patch_oppo.yaml，既有归档说明见 docs/results/20261030-sin-v0-patch-results.md。

## 有效正式结果：sin-v0-seg

Seg 没有重新训练 Baseline；下表的 Baseline 均取自上方有效 Patch 正式批次。— 表示没有完整的 100 回合 metrics.json。

| 任务 | 历史 Baseline | Seg-Mix | 差值 | Seg-Patch | 差值 | Seg-Mix + Overlap 0.33 | 差值 | Seg-Patch + Overlap 0.33 | 差值 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| blocks_ranking_rgb | 11/100 (11%) | 12/100 (12%) | +1 pp | 12/100 (12%) | +1 pp | 11/100 (11%) | 0 pp | 5/100 (5%) | -6 pp |
| blocks_ranking_size | 6/100 (6%) | — | — | — | — | — | — | — | — |
| place_bread_basket | 22/100 (22%) | — | — | — | — | — | — | — | — |
| place_bread_skillet | 87/100 (87%) | 84/100 (84%) | -3 pp | — | — | — | — | — | — |
| place_burger_fries | 18/100 (18%) | 20/100 (20%) | +2 pp | 16/100 (16%) | -2 pp | 14/100 (14%) | -4 pp | 11/100 (11%) | -7 pp |
| place_can_basket | 56/100 (56%) | 45/100 (45%) | -11 pp | — | — | — | — | — | — |
| place_cans_plasticbox | 12/100 (12%) | — | — | — | — | — | — | — | — |
| place_dual_shoes | 30/100 (30%) | — | — | — | — | — | — | — | — |
| stack_blocks_two | 65/100 (65%) | 52/100 (52%) | -13 pp | — | — | — | — | — | — |
| stack_bowls_two | 80/100 (80%) | — | — | — | — | — | — | — | — |

| Seg 实验组 | 完整任务数 | 成功回合／评估回合（成功率） | 对应任务历史 Baseline | 差值 |
|---|---:|---:|---:|---:|
| Seg-Mix | 5 | 213/500 (42.6%) | 237/500 (47.4%) | -4.8 pp |
| Seg-Patch | 2 | 28/200 (14.0%) | 29/200 (14.5%) | -0.5 pp |
| Seg-Mix + Overlap 0.33 | 2 | 25/200 (12.5%) | 29/200 (14.5%) | -2.0 pp |
| Seg-Patch + Overlap 0.33 | 2 | 16/200 (8.0%) | 29/200 (14.5%) | -6.5 pp |

同两个已完成任务（blocks_ranking_rgb、place_burger_fries）内，Seg-Mix 无 Overlap 为 32/200（16.0%），Overlap 0.33 为 25/200（12.5%），差值 −3.5 pp；Seg-Patch 无 Overlap 为 28/200（14.0%），Overlap 0.33 为 16/200（8.0%），差值 −6.0 pp。这是单次运行的描述性比较。

Seg-Mix 的 stack_bowls_two 已训练但评估中断，仅有 48 段回合视频，没有完整 metrics.json；不计入成功率。其余未出现在表中的 Seg 任务未取得完整结果。

来源：/root/autodl-tmp/outputs/sin-v0-seg/formal/ 下 11 份 metrics.json；配置见 configs/scripts/run_sin_v0_seg_formal_seg_mix.yaml、configs/scripts/run_sin_v0_seg_formal_seg_patch.yaml 及两个 overlap033 配置。

## 作废批次（不得进入方法比较）

| 批次 | 错误原因 | 停止前的完整评估（仅识别作废运行） |
|---|---|---|
| 2026-10-22 首次错误运行 | Patch 只复制单个 patch_target 的像素，与要求的对象集合不符 | place_bread_skillet：Baseline 89/100、Mix 84/100、错误 Patch 87/100；place_can_basket：Baseline 56/100 |
| 2026-10-22 第二次错误运行 | labels != 0 将桌面、地面和机械臂等场景像素也选入，Patch 近似整张 B 图替换 | place_bread_skillet：Baseline 85/100、Mix 95/100、错误 Patch 94/100；place_can_basket：Baseline 50/100 |

来源：docs/results/20261022-sin-v0-patch-bug-invalid-run.md 与 docs/results/20261022-sin-v0-patch-scene-background-bug-invalid-run.md。两批均整体作废；上方所有有效结果不包含这些数字。

## 可比性与证据边界

- 所有正式指标均为单训练 seed 0 和单评估 seed 0 的结果，不支持跨 seed 的稳定性或显著性结论。
- Seg 使用 lerobot_v3 数据目录与重建环境，Patch 正式批次使用较早的 lerobot 数据目录；评估实际接受的场景 seed 也不完全相同。Seg 对历史 Baseline 的百分点差值是跨批次参考，不是严格配对消融。
- 各 Seg 组的完整任务数不同。汇总行各自只统计已有完整评估的任务，不应将不同任务集合的均值直接排序。

## 收尾与产物状态

- 两项 place_burger_fries Overlap 0.33 评估分别于 2026-11-02 17:41 和 18:07 CST 生成完整 metrics.json；两条评估及其 run.py 子进程均已退出，任务队列已停止，未启动后续单任务。
- scripts/run.py 在每项评估完成后自动删除 7 个模型／优化器大文件，每组 8,351,776,600 字节，包含最终 030000 的 model.safetensors 和 optimizer_state.safetensors。因此这两组最终模型权重在人工清理前已不存在，无法按原计划保留；最终模型配置仍在。
- 2026-11-02 收尾时，另清理这两组各 5 个中间检查点目录及最终训练状态元数据。完整 metrics.json、评估视频、配置、日志、原始数据和索引保留。
