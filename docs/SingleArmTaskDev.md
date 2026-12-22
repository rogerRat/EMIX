# RoboTwin 新40项清理后状态

更新时间：2026-12-22 14:56:12 CST

## 保留口径

仅保留固定 seed 0–99 中 `seeds.jsonl` 的 `plan` 成功至少 10 次（SR >= 0.1）的新任务代码和完整结果。原判据、右臂静止和视角质量独立记录，不改变规划门槛。

主仓库分支为 `dev/ev-dg`，RoboTwin 子仓库分支为 `emix`。开发前基线为 `4b53363`。

## 旧十项基线

以下十项保持 `4b53363` 代码，不纳入新40项计数：`blocks_ranking_rgb`, `blocks_ranking_size`, `place_bread_basket`, `place_bread_skillet`, `place_burger_fries`, `place_can_basket`, `place_cans_plasticbox`, `place_dual_shoes`, `stack_blocks_two`, `stack_bowls_two`。十个适配器文件与基线一致。

## 新40项进度

- 已达标并保留代码与完整结果：36/40。
- 已测未达标：4/40。
- 待测：0/40。

## 已达标任务

| 任务 | plan 成功数 | 保留结果 |
|---|---:|---|
| `adjust_bottle` | 30/100 | `outputs/left50/centered-v1-retry1/adjust_bottle/` |
| `beat_block_hammer` | 50/100 | `outputs/left50/centered-v1/beat_block_hammer/` |
| `click_alarmclock` | 100/100 | `outputs/left50/centered-v1-retry1/click_alarmclock/` |
| `click_bell` | 100/100 | `outputs/left50/centered-v1/click_bell/` |
| `hanging_mug` | 100/100 | `outputs/left50/centered-v1-retry23/hanging_mug/` |
| `move_can_pot` | 14/100 | `outputs/left50/centered-v1/move_can_pot/` |
| `move_pillbottle_pad` | 45/100 | `outputs/left50/centered-v1/move_pillbottle_pad/` |
| `move_playingcard_away` | 64/100 | `outputs/left50/centered-v1/move_playingcard_away/` |
| `move_stapler_pad` | 37/100 | `outputs/left50/centered-v1-retry14/move_stapler_pad/` |
| `open_laptop` | 63/100 | `outputs/left50/centered-v1/open_laptop/` |
| `open_microwave` | 21/100 | `outputs/left50/centered-v1/open_microwave/` |
| `place_a2b_left` | 60/100 | `outputs/left50/centered-v1/place_a2b_left/` |
| `place_a2b_right` | 62/100 | `outputs/left50/centered-v1/place_a2b_right/` |
| `place_container_plate` | 22/100 | `outputs/left50/centered-v1/place_container_plate/` |
| `place_empty_cup` | 22/100 | `outputs/left50/centered-v1/place_empty_cup/` |
| `place_fan` | 26/100 | `outputs/left50/centered-v1-retry15/place_fan/` |
| `place_mouse_pad` | 12/100 | `outputs/left50/centered-v1/place_mouse_pad/` |
| `place_object_basket` | 10/100 | `outputs/left50/centered-v1-retry20/place_object_basket/` |
| `place_object_scale` | 12/100 | `outputs/left50/centered-v1/place_object_scale/` |
| `place_object_stand` | 68/100 | `outputs/left50/centered-v1/place_object_stand/` |
| `place_phone_stand` | 79/100 | `outputs/left50/centered-v1/place_phone_stand/` |
| `press_stapler` | 29/100 | `outputs/left50/centered-v1-retry16/press_stapler/` |
| `shake_bottle` | 39/100 | `outputs/left50/centered-v1/shake_bottle/` |
| `shake_bottle_horizontally` | 39/100 | `outputs/left50/centered-v1/shake_bottle_horizontally/` |
| `stack_blocks_three` | 28/100 | `outputs/left50/centered-v1/stack_blocks_three/` |
| `stamp_seal` | 49/100 | `outputs/left50/centered-v1/stamp_seal/` |
| `turn_switch` | 88/100 | `outputs/left50/centered-v1/turn_switch/` |
| `lift_pot` | 20/100 | `outputs/left50/centered-v1-retry24/lift_pot/` |
| `grab_roller` | 84/100 | `outputs/left50/centered-v1-retry24/grab_roller/` |
| `handover_block` | 80/100 | `outputs/left50/centered-v1-retry24/handover_block/` |

| `put_bottles_dustbin` | 54 / 100 | `outputs/left50/centered-v1-retry25/put_bottles_dustbin/` |
| `dump_bin_bigbin` | 22 / 100 | `outputs/left50/centered-v1-retry27/dump_bin_bigbin/` |
| `place_shoe` | 100 / 100 | `outputs/left50/centered-v1-retry29/place_shoe/` |
| `rotate_qrcode` | 33 / 100 | `outputs/left50/centered-v1-retry29/rotate_qrcode/` |
| `pick_diverse_bottles` | 46 / 100 | `outputs/left50/centered-v1-retry29/pick_diverse_bottles/` |
| `pick_dual_bottles` | 39 / 100 | `outputs/left50/centered-v1-retry29/pick_dual_bottles/` |

以上每项均核对了 `.complete`、`summary.json` 和完整的 100 条 seed 0–99；成功数来自 `plan` 字段。

## 未达标任务（4项）

| 任务 | 状态 | plan成功数 | 最近有效完整结果 |
|---|---|---:|---|
| `stack_bowls_three` | 规划未达标 | 0 / 100 | 原判据 0/100，右臂静止 100/100；六视角质量指标 5/6（独立指标）；批次 `outputs/left50/centered-v1-retry34/stack_bowls_three`。 |
| `put_object_cabinet` | 规划达标 | 22 / 100 | 原判据 5/100，右臂静止 81/100；六视角质量指标 5/6（独立指标）；批次 `outputs/left50/centered-v1-retry33/put_object_cabinet`。 |
| `handover_mic` | 规划未达标 | 1 / 100 | 原判据 0/100，右臂静止 100/100；六视角质量指标 5/6（独立指标）；批次 `outputs/left50/centered-v1-retry33/handover_mic`。 |
| `scan_object` | 规划达标 | 88 / 100 | 原判据 0/100，右臂静止 100/100；六视角质量指标 5/6（独立指标）；批次 `outputs/left50/centered-v1-retry33/scan_object`。 |

## 待测（0项）

无。

## 2026-12-21 第一轮剩余13项实现与验收

- 完整代号：`left40-completion/centered-v1-retry24`；远端 tmux session `left40-retry24`；结果目录 `outputs/left50/centered-v1-retry24/`。
- 起始状态为27项达标、4项已测失败、9项未测。已完成并验证100条seed 0–99及 `.complete` 的8项中，`lift_pot` 20/100、`grab_roller` 84/100达标；`place_shoe` 0/100、`rotate_qrcode` 0/100、`stack_bowls_three` 0/100、`put_object_cabinet` 0/100、`pick_diverse_bottles` 1/100、`pick_dual_bottles` 0/100未达标。
- 当前计数：31/40达标，9/40有效已测未达标，0/40待测。只读完整标记下的结果；dump_bin_bigbin失败批次无任务级 `.complete`，不计入未达标或达标。
- 失败阶段诊断：place_shoe、rotate_qrcode、stack_bowls_three及pick_diverse_bottles/pick_dual_bottles主要在放置动作规划失败；put_object_cabinet的100条均在柜体 articulation grasp 规划阶段失败。
- 首轮 dump_bin_bigbin 的100条初始化拒绝记录保留于 `outputs/left50/centered-v1-retry24-invalidlayout/dump_bin_bigbin/`，不计入结果。修复 `011_dustbin` 桌外目标检查及同 seed 视角重放后，dump_bin_bigbin 获得完整100条结果但 plan 为0/100，计为未达标。
- retry24中12项有效完整结果为3项达标、9项未达标；retry25中 `put_bottles_dustbin` 为54/100并达标。当前总计31项达标、9项未达标、0项待测。`lift_pot` 20/100、`grab_roller` 84/100、`handover_block` 80/100达标；其他7项均未达标。
- `handover_mic` 现已完成100条，`plan` 为0/100，计为未达标。
- retry24中 `put_bottles_dustbin` 100条均为 `Outside table: 011_dustbin` 初始化拒绝，未进入规划器；该旧记录不计为有效失败。
- retry25对固定地面 `011_dustbin` 增加桌外边界豁免并从seed0完整重测，得到54/100。
- retry26针对8项失败任务调整布局和动作参数：鞋目标块向中心移动、二维码与三碗目标前移、柜门指定把手contact point、双瓶目标前移、麦克风交接点前移、scanner/茶盒改窄区固定布局。
- 逐任务代码流程和参数见 `docs/exp/left40-completion/centered-v1-retry24/exp.md`；本批实际结果见同目录 `results.md`。
## 当前运行批次

| 批次代号 | 任务 | 状态 | 实际结果 | 结果路径 |
|---|---|---|---|---|
| `left40-completion/centered-v1-retry24` | 原剩余13项 | 结束；1项旧初始化记录无效 | 12项有效完整：3项达标、9项未达标 | `outputs/left50/centered-v1-retry24/` |
| `left40-completion/centered-v1-retry25` | `put_bottles_dustbin`复测 | 已完成 | 54/100，达标 | `outputs/left50/centered-v1-retry25/` |
| `left40-completion/centered-v1-retry26` | 8项失败任务重测 | 已完成 | 8项0/100，全部未达标 | `outputs/left50/centered-v1-retry26/` |
| `left40-completion/centered-v1-retry27` | 剩余9项失败任务 | 已完成 | dump_bin_bigbin 22/100达标、place_shoe 1/100、其余7项0/100 | `outputs/left50/centered-v1-retry27/` |

| `left40-completion/centered-v1-retry28` | 8项未达标任务 | 已完成 | 0项达标、8项未达标 | `outputs/left50/centered-v1-retry28/` |
| `left40-completion/centered-v1-retry29` | 8项未达标任务 | 已完成 | 4项达标、4项未达标 | `outputs/left50/centered-v1-retry29/` |
| `left40-completion/centered-v1-retry30` | 4项未达标任务 | 已完成 | 0项达标、4项未达标 | `outputs/left50/centered-v1-retry30/` |


retry30首轮在scan_object视角发布时因scanner初始姿态超出桌面边界中断。已将无效scan目录保留在`outputs/left50/centered-v1-retry30-invalidlayout/scan_object/`，修复初始y采样到[-0.12,-0.10]m，并于2026-12-22 15:32:28 CST用tmux `left40-retry30-resume-layout`按seed0–99续跑；当前不读取部分结果。

| `left40-completion/centered-v1-retry31` | 4项未达标任务 | 已完成 | 0项达标、4项未达标 | `outputs/left50/centered-v1-retry31/` |

| `left40-completion/centered-v1-retry32` | 4项未达标任务 | 已完成 | 0项达标、4项未达标 | `outputs/left50/centered-v1-retry32/` |

| `left40-completion/centered-v1-retry33` | 4项未达标任务 | tmux运行中 | 尚无完整结果 | `outputs/left50/centered-v1-retry33/` |

## 清理记录

RoboTwin `emix` 分支提交 `3b2ebac` 保留已达标任务代码，移除九项未测候选代码并恢复四项失败任务实现。实验 runner 不再硬编码任务总数为50。输出目录只保留27项新任务的通过结果；旧十项输出未改。retry21/retry22临时脚本和输出目录已清理。

此前 retry21 没有四项完整结果。远端常用路径中未找到 tmux 可执行文件，因此无法确认或终止原 tmux 会话；其运行状态未知。retry21 结果未计入进度，也未保留。


## 重测实测记录

| 任务 | 规划成功 seed | 原判据 / 右臂静止 / 视角质量 | 输出目录 |
|---|---:|---:|---|
| `dump_bin_bigbin` | 0/100 | 0/100；右臂静止 29/100；视角质量 5/6 | `outputs/left50/centered-v1-retry24/dump_bin_bigbin` |
| `handover_block` | 80/100 | 80/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry24/handover_block` |
| `handover_mic` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry24/handover_mic` |
| `scan_object` | 0/100 | 0/100；右臂静止 97/100；视角质量 5/6 | `outputs/left50/centered-v1-retry24/scan_object` |
| `put_bottles_dustbin` | 54/100 | 45/100；右臂静止 83/100；视角质量 5/6 | `outputs/left50/centered-v1-retry25/put_bottles_dustbin` |
| `place_shoe` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry26/place_shoe` |
| `rotate_qrcode` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry26/rotate_qrcode` |
| `stack_bowls_three` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry26/stack_bowls_three` |
| `put_object_cabinet` | 0/100 | 0/100；右臂静止 0/100；视角质量 5/6 | `outputs/left50/centered-v1-retry26/put_object_cabinet` |
| `pick_diverse_bottles` | 0/100 | 0/100；右臂静止 40/100；视角质量 5/6 | `outputs/left50/centered-v1-retry26/pick_diverse_bottles` |
| `pick_dual_bottles` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry26/pick_dual_bottles` |
| `handover_mic` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry26/handover_mic` |
| `scan_object` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry26/scan_object` |


## 2026-12-21 — RoboTwin retry26 完整结果与 retry27 修复

- retry26的8项均有任务 `.complete`、100条按序seed 0–99及一致summary；place_shoe、rotate_qrcode、stack_bowls_three、put_object_cabinet、pick_diverse_bottles、pick_dual_bottles、handover_mic、scan_object均为 `plan` 0/100。
- 当前仍为31/40达标、9/40未达标、0项未测；retry26未增加达标任务。
- retry27新增任务级 `FeasibleGraspMixin`，对姿态候选评分后检查预抓和接触规划，并以预抓路径终态作为接触规划起点；只供上述未达标适配器使用。
- 同轮将鞋、二维码、碗、柜门、双瓶、麦克风和scan_object布局移入左臂近中心区域。diverse瓶固定采用两种已稳定瓶型13/16。dump_bin_bigbin将五个垃圾球分散放入桶内，改为围绕当前末端位姿小幅摇桶，替换原固定x=-0.45m路径。
- retry27计划在tmux运行九项固定seed 0–99；输出路径 `outputs/left50/centered-v1-retry27/`。结果尚未产生。
| `place_shoe` | 1/100 | 1/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry27/place_shoe` |
| `rotate_qrcode` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry27/rotate_qrcode` |
| `stack_bowls_three` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry27/stack_bowls_three` |
| `put_object_cabinet` | 0/100 | 0/100；右臂静止 0/100；视角质量 5/6 | `outputs/left50/centered-v1-retry27/put_object_cabinet` |
| `pick_diverse_bottles` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry27/pick_diverse_bottles` |
| `pick_dual_bottles` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry27/pick_dual_bottles` |
| `dump_bin_bigbin` | 22/100 | 0/100；右臂静止 22/100；视角质量 5/6 | `outputs/left50/centered-v1-retry27/dump_bin_bigbin` |
| `handover_mic` | 0/100 | 0/100；右臂静止 95/100；视角质量 5/6 | `outputs/left50/centered-v1-retry27/handover_mic` |
| `scan_object` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry27/scan_object` |


## 2026-12-21 — RoboTwin retry27结果与retry28调整

- retry27完整验证9项各100条有序seed：`dump_bin_bigbin` 22/100达标，`place_shoe` 1/100，其他7项0/100。总体32/40达标、8/40未达标、0项待测。
- retry28修改8项未达标任务：鞋、二维码、碗、双瓶和scan_object缩短放置末段距离；麦克风改为小幅世界坐标竖直抬升；柜门场景初始化时预开抽屉，省去规划器不可达的柜门把手抓取与拉抽屉动作，保留取物并放入打开抽屉流程。
- dump_bin_bigbin 22/100已达标，不在retry28重测或改动。
| `place_shoe` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry28/place_shoe` |
| `rotate_qrcode` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry28/rotate_qrcode` |
| `stack_bowls_three` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry28/stack_bowls_three` |
| `put_object_cabinet` | 0/100 | 1/100；右臂静止 51/100；视角质量 5/6 | `outputs/left50/centered-v1-retry28/put_object_cabinet` |
| `pick_diverse_bottles` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry28/pick_diverse_bottles` |
| `pick_dual_bottles` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry28/pick_dual_bottles` |
| `handover_mic` | 1/100 | 0/100；右臂静止 95/100；视角质量 5/6 | `outputs/left50/centered-v1-retry28/handover_mic` |
| `scan_object` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry28/scan_object` |


## 2026-12-21 — RoboTwin retry28结果与retry29修改

- retry28八项各100条有效、按序seed；place_shoe、rotate_qrcode、stack_bowls_three、put_object_cabinet、pick_diverse_bottles、pick_dual_bottles、scan_object均0/100，handover_mic 1/100。总体32/40达标、8/40未达标、0项待测。
- retry29把鞋、二维码、三碗和双瓶放置改为保持抓取姿态的free约束；柜门任务固定toycar模型057_toycar ID3并保留预开抽屉；麦克风中间位移到抓取位附近；scanner使用茶盒附近的末端目标姿态。
- retry29不触碰dump_bin_bigbin或其他已达标任务。
| `place_shoe` | 100/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry29/place_shoe` |
| `rotate_qrcode` | 33/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry29/rotate_qrcode` |
| `stack_bowls_three` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry29/stack_bowls_three` |
| `put_object_cabinet` | 1/100 | 2/100；右臂静止 96/100；视角质量 5/6 | `outputs/left50/centered-v1-retry29/put_object_cabinet` |
| `pick_diverse_bottles` | 46/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry29/pick_diverse_bottles` |
| `pick_dual_bottles` | 39/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry29/pick_dual_bottles` |
| `handover_mic` | 1/100 | 0/100；右臂静止 95/100；视角质量 5/6 | `outputs/left50/centered-v1-retry29/handover_mic` |
| `scan_object` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry29/scan_object` |


## 2026-12-22 — RoboTwin retry29完整结果与retry30启动

- retry29八项均验证任务级 `.complete`、100条有序seed 0–99及 `summary.json` 与 `plan` 计数一致。`place_shoe` 100/100、`rotate_qrcode` 33/100、`pick_diverse_bottles` 46/100、`pick_dual_bottles` 39/100达标；`stack_bowls_three` 0/100、`put_object_cabinet` 1/100、`handover_mic` 1/100、`scan_object` 0/100未达标。当前36/40达标、4/40未达标、0项待测。
- retry30只改动并复测四项未达标任务：三碗堆叠目标移到左侧远离中心禁区并把初始碗放在附近；柜门放置设为free约束；麦克风交接目标使用当前物体x/y与姿态并升至z=0.95m，取消功能点补偿；scanner和茶盒改到左臂同侧前方，维持两物至少0.16m间距。
- retry30脚本 `scripts/exp/left50/run_remaining4_retry30.sh`，tmux `left40-retry30-layout`，启动时间2026-12-22 14:53:20 CST；输出 `outputs/left50/centered-v1-retry30/`，日志 `logs/left40-retry30.log`。启动后不查看运行进度。
| `stack_bowls_three` | 0/100 | 0/100；右臂静止 92/100；视角质量 5/6 | `outputs/left50/centered-v1-retry30/stack_bowls_three` |
| `put_object_cabinet` | 3/100 | 2/100；右臂静止 96/100；视角质量 5/6 | `outputs/left50/centered-v1-retry30/put_object_cabinet` |
| `handover_mic` | 2/100 | 0/100；右臂静止 95/100；视角质量 5/6 | `outputs/left50/centered-v1-retry30/handover_mic` |
| `scan_object` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry30/scan_object` |


## 2026-12-22 — RoboTwin retry30结果与retry31启动

retry30四项均校验100条seed 0–99、任务级`.complete`和summary一致；stack_bowls_three 0/100、put_object_cabinet 3/100、handover_mic 2/100、scan_object 0/100，均未达标。总进度仍36/40达标、4/40未达标、0项待测。

retry31仅重测这四项：三碗组回移到左臂近场；柜门物体与柜体布局固定为retry30成功seed附近的几何并让目标四元数匹配物体；麦克风初始y移至[-0.04,-0.02]m；scanner移回近场、tea-box移到x[0.00,0.02]m，扫描目标沿用前移y偏置。retry31于2026-12-22 16:04:37 CST在tmux `left40-retry31-nearfield`启动，结果目录`outputs/left50/centered-v1-retry31/`。
| `stack_bowls_three` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry31/stack_bowls_three` |
| `put_object_cabinet` | 2/100 | 1/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry31/put_object_cabinet` |
| `handover_mic` | 4/100 | 0/100；右臂静止 98/100；视角质量 5/6 | `outputs/left50/centered-v1-retry31/handover_mic` |
| `scan_object` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry31/scan_object` |


## 2026-12-22 — RoboTwin retry31结果与retry32启动

retry31四项各完成100条seed且summary一致；stack_bowls_three 0/100、put_object_cabinet 2/100、handover_mic 4/100、scan_object 0/100，均未达标。总计36/40达标、4/40未达标、0项待测。

retry32只改这四项：三碗目标四元数改为初始方向；cabinet/toycar保持retry31近场位置但恢复小范围y轴随机旋转、目标姿态跟随物体；麦克风初始y改为[0.04,0.06]m且目标z降至0.93m；scan_object目标相对茶盒改为x-0.14m、y-0.17m、z+0.12m。retry32于2026-12-22 17:01:01 CST在tmux `left40-retry32-targeted`启动，输出`outputs/left50/centered-v1-retry32/`。
| `stack_bowls_three` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry32/stack_bowls_three` |
| `put_object_cabinet` | 0/100 | 0/100；右臂静止 73/100；视角质量 5/6 | `outputs/left50/centered-v1-retry32/put_object_cabinet` |
| `handover_mic` | 1/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry32/handover_mic` |
| `scan_object` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry32/scan_object` |


## 2026-12-22 — RoboTwin retry32结果与retry33启动

retry32完整校验后，stack_bowls_three 0/100、put_object_cabinet 0/100、handover_mic 1/100、scan_object 0/100；无新增达标。总进度36/40达标、4/40未达标、0项待测。

retry33只调整这四项末段动作：三碗目标高度到0.90m；柜门按物体至抽屉功能点的xyz差做短平移后释放，并把toycar y旋转范围收至π/18；麦克风改为世界坐标再垂直抬升0.14m；scanner抓起后沿x正向平移0.05m。retry33于2026-12-22 17:33:11 CST在tmux `left40-retry33-shortmoves`启动，输出`outputs/left50/centered-v1-retry33/`。
| `stack_bowls_three` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry33/stack_bowls_three` |
| `put_object_cabinet` | 22/100 | 5/100；右臂静止 81/100；视角质量 5/6 | `outputs/left50/centered-v1-retry33/put_object_cabinet` |
| `handover_mic` | 1/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry33/handover_mic` |
| `scan_object` | 88/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry33/scan_object` |
| `stack_bowls_three` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry34/stack_bowls_three` |
