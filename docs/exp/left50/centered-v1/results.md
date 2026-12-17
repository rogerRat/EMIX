# left50/centered-v1 结果

2026-12-15 运行中，adjust_bottle 前 19 个 seed 成功 2 个，初始化拒绝 5 个，未满 100，尚未验收。数据 outputs/left50/centered-v1/adjust_bottle/seeds.jsonl。其他任务待测。41 族共 246 个入口已导入并找到相应配置，未逐机位检查渲染。首次启动未生成结果，第二次定位位移接口错误，修复后重新从 0 开始。

adjust_bottle 初轮 7/100。57 次规划失败，20 次初始化拒绝，16 次末态不达标。前视角左臂像素为零，其他五个视角通过。重测批次 centered-v1-retry1 保留 seed 0–99 与原判据，缩短横向移动，改为竖直抬升，并后移前视相机。原数据保留在 centered-v1。

2026-12-15 01:10 检查：两套环境隔离验收通过。内核记录两个仿真进程在 00:56:38、00:56:40 段错误。初轮锤击保留 34 条，瓶子重测保留 10 条。改为单进程序列，分组重启释放原生图形资源，原生异常退出后按存档恢复，同一进度连续三次崩溃则停止。见 logs/left50-serial.log。

2026-12-15 01:25：adjust_bottle 重测成功 18/100（首轮 7/100），beat_block_hammer 首轮成功 35/100。分别核对 centered-v1-retry1/adjust_bottle/views 与 centered-v1/beat_block_hammer/views 的六张头部相机初始帧及分割检查结果。六机位均通过现有可见性门槛，正面图夹爪与物体有部分重叠。以上为初始帧可见性，不是整段轨迹无遮挡率。资产解压完成。主队列正在执行 blocks_ranking_rgb。


## 2026-12-16 验收口径校正与恢复

核查发现旧运行器的 `success` 字段只反映规划成功，和批次约定的“规划成功、原任务 `check_success` 成立、右臂全程静止”不一致。保留的逐 seed JSONL 已按三个独立字段重算；原规划口径汇总另存为各输出目录的 `summary-plan-only.json`，未改种子、源判据或原始仿真记录。代码修复位于 `scripts/exp/left50/pilot.py` 和 `scripts/exp/left50/views.py`。

| 任务 | 固定判据成功 / 100 | 状态 | 结果路径 |
|---|---:|---|---|
| adjust_bottle | 18 | 重测达标 | outputs/left50/centered-v1-retry1/adjust_bottle |
| beat_block_hammer | 35 | 达标 | outputs/left50/centered-v1/beat_block_hammer |
| blocks_ranking_rgb | 10 | 达标 | outputs/left50/centered-v1/blocks_ranking_rgb |
| blocks_ranking_size | 40 | 重测达标 | outputs/left50/centered-v1-retry1/blocks_ranking_size |
| click_alarmclock | 55 | 重测达标 | outputs/left50/centered-v1-retry1/click_alarmclock |
| click_bell | 81 | 达标 | outputs/left50/centered-v1/click_bell |
| hanging_mug | 0 | 未达标 | outputs/left50/centered-v1-retry1/hanging_mug |
| move_can_pot | 10 | 达标 | outputs/left50/centered-v1/move_can_pot |
| move_pillbottle_pad | 40 | 达标 | outputs/left50/centered-v1/move_pillbottle_pad |
| move_playingcard_away | 39 | 达标 | outputs/left50/centered-v1/move_playingcard_away |
| move_stapler_pad | 0 | 未达标 | outputs/left50/centered-v1-retry1/move_stapler_pad |
| open_laptop | 61 | 达标 | outputs/left50/centered-v1/open_laptop |
| open_microwave | 21 | 达标 | outputs/left50/centered-v1/open_microwave |
| place_a2b_left | 60 | 达标 | outputs/left50/centered-v1/place_a2b_left |
| place_a2b_right | 62 | 达标 | outputs/left50/centered-v1/place_a2b_right |
| place_bread_basket | 21 | 达标 | outputs/left50/centered-v1/place_bread_basket |
| place_bread_skillet | 0 | 未达标 | outputs/left50/centered-v1/place_bread_skillet |
| place_burger_fries | 10 | 达标 | outputs/left50/centered-v1/place_burger_fries |
| place_can_basket | 0 | 未达标 | outputs/left50/centered-v1/place_can_basket |

`place_cans_plasticbox` 已写入 4/100 个 seed 后因单臂适配对象名 `can1/can2` 与源判据对象名 `object1/object2` 不匹配而退出。适配类现提供同一 actor 的源字段别名；续跑会从 seed 4 开始。表中未把尚未完成的结果计入通过。


## 2026-12-16 18:29 续跑安排

`emix-twin` 下 41 项入口与配置核对通过。已修复固定判据计算和 `place_cans_plasticbox` 源对象别名，并在远端 `left50-accept` tmux 中提交断点续跑。每小时 `0 * * * *` 运行一次 `scripts/exp/left50/ensure_acceptance.sh`：活动任务不重复启动；任务退出且批次未完成时从保存的 seed 续跑一次；批次完成后自动移除此 cron。此次启动仅确认会话建立，未轮询运行进度。


## 2026-12-16 19:50 第二次进度快照与中断

远端 cron 已按用户要求移除，crontab 为空。本次快照时未发现 tmux session 或 left50 runner。41 个候选中 26 项已有完整 100-seed 记录；计入重测后 19 项达标，7 项仍未达标；另有 14 项尚未开始。

| 新完成任务 | 固定判据成功 / 100 | 状态 | 结果路径 |
|---|---:|---|---|
| place_cans_plasticbox | 15 | 达标 | outputs/left50/centered-v1/place_cans_plasticbox |
| place_container_plate | 22 | 达标 | outputs/left50/centered-v1/place_container_plate |
| place_dual_shoes | 0 | 未达标 | outputs/left50/centered-v1/place_dual_shoes |
| place_empty_cup | 22 | 达标 | outputs/left50/centered-v1/place_empty_cup |
| place_fan | 2 | 未达标 | outputs/left50/centered-v1/place_fan |
| place_mouse_pad | 12 | 达标 | outputs/left50/centered-v1/place_mouse_pad |
| place_object_basket | 0 | 未达标 | outputs/left50/centered-v1/place_object_basket |

`place_object_scale` 已记录 88/100 seed，10 次满足三项固定判据；seed 88 遇到 `get_align_matrix` 中归一化点积越出 `arccos` 定义域，产生 NaN 并触发 `numpy.linalg.LinAlgError`。在 `third_party/RoboTwin/envs/utils/transforms.py` 对点积裁剪到 [-1, 1]，只处理浮点舍入边界，不改任务目标或动作顺序。


## 2026-12-16 19:56 CST 修复后续跑

`get_align_matrix` 数值边界修复已提交。通过 `scripts/exp/left50/ensure_acceptance.sh` 手动提交 `resume.sh`，确认 `left50-accept` tmux 会话已建立；启动前快照为 `place_object_scale` 88/100，续跑从 seed 88 开始。按用户要求没有设置 cron，也没有检查启动后的进度。


## 2026-12-16 获准单臂流程改造

用户确认对 Hanging Mug、平底锅放面包、罐子放篮并提篮、双鞋入盒四项按既有模块改造。原输出保留为旧实现记录，不覆写。新批次 `left50/centered-v1-retry2` 固定 seed 0–99，待既有 41 项队列退出后依次执行；目前无新结果。塑料盒装罐沿用既有单臂实现及其 15/100 结果，不重开发、不重测。


## 2026-12-16 22:15:24 CST 下一轮静态审查

本次只读取已归档输出，不读取 retry2 队列的运行状态。归档的固定判据数据表明，以下三个适配器沿用了双臂任务的左右侧初始化，而专家流程固定左臂：

| 任务 | 归档批次结果 | 可复核的初始化冲突 | 候选方案（待用户确认） |
|---|---|---|---|
| `place_fan` | 2/100 成功，规划 2/100，原判据 2/100，右臂静止 64/100；36 条 planner_error | Fan x 在 [-0.1,0.1]，Pad 按 fan 正负选择左右目标；适配动作固定左臂 | 仅采样源任务左侧分支（Fan x<0，Pad x<0），保留原动作和 `check_success` |
| `move_stapler_pad` | retry1 0/100，规划 0/100，原判据 0/100，右臂静止 79/100；21 条 planner_error | Stapler 仍采样 x [-0.25,0.25]，Pad 跟随同侧；适配动作固定左臂 | 将 Stapler 与 Pad 限定到源左侧分支，保留源姿态判据和左臂动作 |
| `place_shoe` | 1/100 成功，规划 1/100，原判据 1/100，右臂静止 70/100；30 条 planner_error | Shoe 仍采样 x [-0.25,0.25]；适配动作固定左臂，目标盒在桌面中心 | 将 Shoe 限定到左臂可达的负 x 区，保留目标盒、动作与原 `check_success` |

上述方案会改变初始场景采样范围，属于任务内容变更；尚未修改代码或启动重测，等待用户确认。`place_object_basket` 和 `press_stapler` 的旧记录显示规划成功极少，但现有材料不足以支持单一初始化修复，暂不改动。


## 2026-12-16 中心基座方案更正与旧十项恢复

根据用户澄清，撤回上一节“限制为原任务左侧分支”的建议；Fan、Stapler、Shoe 原有分布围绕 x=0 对称，不按源双臂的左右分支切片。中心基座已在 x=0；既有十项的中心工作区提供类比基准。旧十项中的三个未提交改动已还原，两个已提交改动已通过 revert commits 还原；未删除其历史验收文件。此前的 retry2 四任务队列已取消，当前 retry2 仅测试 Hanging Mug。取消时没有生成 retry2 输出文件。


## 2026-12-17 move_stapler_pad 中心范围调整

依照用户明确的基座 x=0 与十项任务中心工作区方案，非旧十任务 `move_stapler_pad` 的 Stapler 初始 x 范围由 [-0.25,0.25] 改为 [-0.20,0.20]；Pad 仍按相同正负侧并保持对称。y 范围、动作及源成功判据未变。新结果单独写入 `left50/centered-v1-retry3`，等待串行验收。


## 2026-12-17 place_fan Pad 中心范围调整

归档结果为 2/100 固定判据成功、2/100 规划成功、36 条 planner_error。Fan 初始 x 已在中心附近；Pad 目标对称分布延伸至 x ±0.25。本轮将 Pad 收到共享中心工作区 x ±0.20，保留正负两侧、y、动作和源判据，独立重测至 retry4。


## 2026-12-17 达标数量口径更正

此前按当前 41 项输出摘要直接计数得到 28/41；该统计错误地把既有十项在本批次的历史运行结果当成有效状态。按用户规则，既有十项默认沿用原验收并计为达标；它们不以本批次重新开发或覆盖，其本批次输出不作为原验收依据。其余 31 项按主批次及 retry1 的固定判据输出统计，22 项达到至少 10/100，9 项未达到。因此本清单按当前验收口径合计 **32/41 达标、9/41 未达标**。这与原始 41 项输出逐文件的 28 项 `passed` 字段不同，原始输出保持不改。


## 九项未达标任务的迭代队列

按旧十项默认达标的口径，剩余九项首次验收未达标。Hanging Mug、Move Stapler Pad、Place Fan、Place Object Basket 已分别排入 retry2–retry5；本次新增 Place Shoe、Press Stapler、Put Object Cabinet、Rotate QR Code、Stack Bowls Three，排入 retry6–retry10。每项独立使用 seed 0–99 和输出目录，严格串行。历史失败率见各批 `exp.md`，新结果尚未生成。
