# RoboTwin 单左臂任务开发与验收

更新于 2026-12-20 22:46 CST。RoboTwin 共 50 项任务均已有单左臂候选入口；已有完整 seed 结果的 41 项中，37 项 plan_success 达到至少 10/100，4 项未达标，9 项新候选待测。九项待测为 lift_pot、grab_roller、pick_diverse_bottles、pick_dual_bottles、dump_bin_bigbin、handover_block、handover_mic、put_bottles_dustbin、scan_object。旧十项按用户约定默认计为达标后，新 40 项当前为：27/40 达标；13/40 未达标，其中4项已有完整结果但低于门槛、9项候选已实现待seed测试。retry21 四项在最近结果门禁检查时均无完整发布标记，故未纳入新结果。九个待测候选的导入与配置准备检查通过，不代表 seed 达标。

## 2026-12-19 当前验收口径

本节为当前有效口径；下方带日期的较早记录保留当时实验过程与历史统计，不作为当前成功率定义。`seeds.jsonl` 中 `plan` 是 seed 成功字段；`original`、`stationary` 独立汇总。相机的 `camera_quality_passed` 和 `object_image_fraction` 仅作为视角/遮挡数据质量指标，不影响规划 seed 成功率。

所有任务保留原相机位姿。每个视角目录中的六张以 `CENTERED_BATCH_VARIANTS` 命名的 PNG 是本批视角输出；逐相机像素数及物体像素占比写入 `views/summary.json`。规划派生摘要写入 `summary-planning.json`，既有 `summary.json` 与 seed 明细保留作历史记录。

## 2026-12-19 操作记录

修正验收实现，使 `success`、`successes`、`passed` 和文档主表状态只由规划结果决定。原判据、右臂静止与六视角质量分别记录。已从各任务最新的完整 seed 0–99 批次重新派生规划摘要和主表数据；未覆盖原始 seed 明细及历史 summary。

单臂任务包装器也已统一为调用 RoboTwin 源任务 `check_success` 原判据，不再把右臂静止附加到原判据。此前自行重写判据的 11 个实现改为直接委托源任务方法；订书机/摆放类的右臂静止仍由单独指标记录。`place_cans_plasticbox` 补齐 `object1`/`object2` 源字段别名以兼容原检查器。该改动不变更规划序列或相机，因此已有 plan seed 统计仍有效。 低成功率任务的新 seed 记录会保存首个导致规划失败的动作组和目标摘要，供逐任务定位失败阶段；历史 seed 记录没有此字段。

### Hanging Mug 规划失败分析与重测

固定 seed 0 的旧版逐动作追踪显示抓取和抬升成功，首次失败在放置组。改用 `constrain=free` 后，完整 retry20 为规划 0/100、原判据 0/100、右臂静止 100/100；六张视角图像齐全，质量指标 5/6。retry20 的首次失败组分布是 59 个三动作组、41 个单 move；当时没有记录 move 调用序号。

retry21 按负 x Mug 和左移 Rack 布局完成固定 seed 0–99，仍为规划 0/100、原判据 0/100、右臂静止 100/100。所有 100 个首次失败都发生在 `move_index=2` 的 `place_actor` 三动作组（两次 move 加 gripper），确认布局调整未解决放置规划。六张预设相机图像齐全，画面质量指标 5/6；逐相机物体像素占比 2.81%–3.35%。输出 `outputs/left50/centered-v1-retry21/hanging_mug`。

基于 100/100 都在放置阶段失败、而源判据不检查 Mug 朝向，retry22 保留抓取后的 Mug 功能点姿态，把目标姿态四元数设为当前 Mug 功能点四元数，并沿当前抓取方向接近。Rack 与 Mug 初始化范围、Rack 直立贴桌、原谓词、六个预设机位均不变。retry22 正在验收 seed 0–99，未完成前不计入主表。
### Place Object Basket 规划失败分析

centered-v1-retry17 已完整运行 seed 0–99：规划 0/100、源判据 0/100、右臂静止 93/100；六张预设视角齐全，质量指标 5/6。首次失败中 31 个在抬升组（move_index=1），62 个在首次放置组（move_index=2）；93 个进入回退，回退首个末端目标 z 为 1.17619–1.20259 m，全部失败。篮子两个功能点的局部 x 间距约 0.11 m；旧回退把目标再向负 x 移 0.15 m 并抬高 0.15 m，既离开篮子，又产生过高末端目标。下一批改为尝试另一个篮子功能点，记录两个功能点位姿，并继续独立记录原判据、右臂静止和图像质量。源 check_success 与预设相机不变。

### Put Object Cabinet 规划失败分析

retry17 的固定 seed 0–99 规划 1/100、源判据 0/100、右臂静止 92/100，六张预设视角齐全且质量指标 5/6。该批所用实现仅抓取物体、抬升并尝试放入柜内；代码没有抓柜把手、拉抽屉或显式设置柜体关节。此前批次文档“抽屉预先打开”的描述未经代码支持，现已更正。下一批保留物体采样，改为左臂先抓抽屉把手、沿原任务方向拉开四次、释放把手，再抓取并放置物体；原 check_success 与六个预设机位不变，源判据、右臂静止和图像质量分别记录。

### Stack Bowls Three 规划失败分析

centered-v1-retry19 的固定 seed 0–99 规划成功 0 个，源判据 0 个，右臂静止 99 个，六视角质量 5/6。该批 seed 明细没有记录首次失败动作组，因此无法判定失败集中在第一次抓碗、第一次放置，还是后续叠放步骤。seed 0 的三个碗位置覆盖了目标周边较宽区域，但单个 seed 不能解释全批失败。

下一轮诊断保留现有三碗采样、排序、目标和动作流程；在每个 seed 中保存三个碗的初始位置/四元数、首个堆叠目标和接触点编号。pilot 已具备记录首次 plan_success 失败动作组的能力。固定 seed 0–99 完成后再按失败动作阶段调整规划或采样；不改变源谓词及六个相机位姿。

### Place Shoe 规划失败分析

centered-v1-retry15 的固定 100 个 seed 中，规划成功 1 个（seed 52），源判据 0 个，右臂静止 84 个，六视角图像齐全且质量指标 5/6。按鞋 actor 的 AABB 中心位置分象限后，x<0 且 y<-0.125 m 为 0/23，x<0 且 y>=-0.125 m 为 0/30，x>=0 且 y<-0.125 m 为 0/24，x>=0 且 y>=-0.125 m 为 1/23；唯一成功 seed 的中心约为 (0.144, -0.122) m。只有一个成功样本，不能据此判定位置是失败主因或据此缩小采样区域。

下一轮 place_shoe 诊断记录将保留现有任务动作和随机采样，并在每个 seed 中附加鞋模型 ID、鞋初始位置/四元数、目标块位姿及失败动作组。完成新一轮固定 seed 0–99 后，先按实际失败动作阶段和布局统计定位问题，再决定是否调整随机化。历史 retry15 未保存上述布局字段。相机位置、源 check_success 与规划成功定义均不变。

### Place Fan 规划失败分析

已有固定 seed 结果中，`centered-v1` 为规划 2/100，其中 36/100 记录了精确断言 `target_pose cannot be None for move action.`；`centered-v1-retry13` 为规划 1/100，其中同一断言出现 48/100。其余未成功 seed 记为规划失败，不等于相机遮挡失败。成功 seed 72、88（原批）和 64（retry13）分别覆盖正、负 x 侧，说明两侧目标存在可达例子；仅凭历史字段无法区分随机风扇朝向、模型与后续动作各自贡献。下一批诊断将记录失败动作组和目标位姿，再据实调整姿态采样或规划步骤。历史输出位于 `outputs/left50/centered-v1/place_fan` 与 `outputs/left50/centered-v1-retry13/place_fan`。

| 原任务 | 规划状态 | 规划成功数 / 已测 seed | 原判据、右臂和视觉质量指标 |
|---|---|---:|---|
| `adjust_bottle` | 规划达标 | 30 / 100 | 原判据 18/100；右臂静止 80/100；六视角质量指标 6/6（独立于规划成功率）；批次 `outputs/left50/centered-v1-retry1/adjust_bottle`。 |
| `beat_block_hammer` | 规划达标 | 50 / 100 | 原判据 35/100；右臂静止 100/100；六视角质量指标 6/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/beat_block_hammer`。 |
| `blocks_ranking_rgb` | 规划达标 | 40 / 100 | 原判据 10/100；右臂静止 100/100；六视角质量指标 6/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/blocks_ranking_rgb`。 |
| `blocks_ranking_size` | 规划达标 | 40 / 100 | 原判据 7/100；右臂静止 98/100；六视角质量指标 6/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/blocks_ranking_size`。 |
| `click_alarmclock` | 规划达标 | 100 / 100 | 原判据 55/100；右臂静止 100/100；六视角质量指标 6/6（独立于规划成功率）；批次 `outputs/left50/centered-v1-retry1/click_alarmclock`。 |
| `click_bell` | 规划达标 | 100 / 100 | 原判据 81/100；右臂静止 100/100；六视角质量指标 6/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/click_bell`。 |
| `dump_bin_bigbin` | 候选已实现，seed待测 | 待测 | 原流程遇正 x 桶位时右臂搬桶并交给左臂；候选全范围由左臂抓点1并沿用抖桶动作，保留源桌面偏移[0.3,0]、采样与倾倒判据。 |
| `grab_roller` | 候选已实现，seed待测 | 待测 | 源流程左右臂分别抓接触点0/1并共同抬升；候选改为左臂抓点0并抬至0.85 m，判据为左夹爪闭合且滚筒 z>0.8 m；保留源模型选择、采样和旋转范围。 |
| `handover_block` | 候选已实现，seed待测 | 待测 | 源双臂交接改为左臂经原中间位直接放到目标箱，保留源终态判据；箱体与目标 x/y 采样均围绕 x=0。 |
| `handover_mic` | 候选已实现，seed待测 | 待测 | 源双臂传递改为左臂抓取并举至原交接位保持；x采样为[-0.20,0.20]；判据保留接触、左夹爪闭合和高度条件，删除交接侧条件。 |
| `hanging_mug` | 规划达标 | 100 / 100 | 原判据 0/100，右臂静止 100/100；六视角质量指标 5/6（独立指标）；批次 `outputs/left50/centered-v1-retry23/hanging_mug`。 |
| `lift_pot` | 候选已实现，seed待测 | 待测 | 源流程双臂分别抓锅接触点0/1并共同抬升；候选改为左臂抓点0并抬至0.88 m，判据为左臂接触点、锅 z>0.82 m且直立；保留锅模型与中心小范围采样。 |
| `move_can_pot` | 规划达标 | 14 / 100 | 原判据 10/100；右臂静止 99/100；六视角质量指标 6/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/move_can_pot`。 |
| `move_pillbottle_pad` | 规划达标 | 45 / 100 | 原判据 40/100；右臂静止 100/100；六视角质量指标 6/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/move_pillbottle_pad`。 |
| `move_playingcard_away` | 规划达标 | 64 / 100 | 原判据 39/100；右臂静止 92/100；六视角质量指标 6/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/move_playingcard_away`。 |
| `move_stapler_pad` | 规划达标 | 37 / 100 | 原判据 37/100，右臂静止 90/100；六视角质量指标 5/6（独立指标）；批次 `outputs/left50/centered-v1-retry14/move_stapler_pad`。 |
| `open_laptop` | 规划达标 | 63 / 100 | 原判据 61/100；右臂静止 71/100；六视角质量指标 6/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/open_laptop`。 |
| `open_microwave` | 规划达标 | 21 / 100 | 原判据 21/100；右臂静止 68/100；六视角质量指标 6/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/open_microwave`。 |
| `pick_diverse_bottles` | 候选已实现，seed待测 | 待测 | 源流程双臂并行抓放两种随机瓶；候选改为左臂依次抓放并释放两瓶，仍使用原左右目标位姿和原成功判据。 |
| `pick_dual_bottles` | 候选已实现，seed待测 | 待测 | 源流程双臂并行抓放固定型号13/16的两瓶；候选改为左臂依次抓放并释放两瓶，初始化只打开左夹爪，仍使用原目标位姿和成功判据。 |
| `place_a2b_left` | 规划达标 | 60 / 100 | 原判据 60/100；右臂静止 77/100；六视角质量指标 6/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/place_a2b_left`。 |
| `place_a2b_right` | 规划达标 | 62 / 100 | 原判据 62/100；右臂静止 79/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/place_a2b_right`。 |
| `place_bread_basket` | 规划达标 | 23 / 100 | 原判据 21/100；右臂静止 98/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/place_bread_basket`。 |
| `place_bread_skillet` | 规划达标 | 40 / 100 | 原判据 0/100；右臂静止 100/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/place_bread_skillet`。 |
| `place_burger_fries` | 规划达标 | 11 / 100 | 原判据 10/100；右臂静止 99/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/place_burger_fries`。 |
| `place_can_basket` | 规划达标 | 66 / 100 | 原判据 0/100；右臂静止 98/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/place_can_basket`。 |
| `place_cans_plasticbox` | 规划达标 | 26 / 100 | 原判据 15/100；右臂静止 37/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/place_cans_plasticbox`。 |
| `place_container_plate` | 规划达标 | 22 / 100 | 原判据 22/100；右臂静止 91/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/place_container_plate`。 |
| `place_dual_shoes` | 规划达标 | 24 / 100 | 原判据 0/100；右臂静止 58/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/place_dual_shoes`。 |
| `place_empty_cup` | 规划达标 | 22 / 100 | 原判据 45/100；右臂静止 100/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/place_empty_cup`。 |
| `place_fan` | 规划达标 | 26 / 100 | 原判据 19/100，右臂静止 86/100；六视角质量指标 5/6（独立指标）；批次 `outputs/left50/centered-v1-retry15/place_fan`。 |
| `place_mouse_pad` | 规划达标 | 12 / 100 | 原判据 12/100；右臂静止 81/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/place_mouse_pad`。 |
| `place_object_basket` | 规划达标 | 10 / 100 | 原判据 0/100，右臂静止 67/100；六视角质量指标 5/6（独立指标）；批次 `outputs/left50/centered-v1-retry20/place_object_basket`。 |
| `place_object_scale` | 规划达标 | 12 / 100 | 原判据 12/100；右臂静止 87/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/place_object_scale`。 |
| `place_object_stand` | 规划达标 | 68 / 100 | 原判据 68/100；右臂静止 77/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/place_object_stand`。 |
| `place_phone_stand` | 规划达标 | 79 / 100 | 原判据 74/100；右臂静止 100/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/place_phone_stand`。 |
| `place_shoe` | 规划未达标 | 1 / 100 | 原判据 0/100，右臂静止 84/100；六视角质量指标 5/6（独立指标）；批次 `outputs/left50/centered-v1-retry20/place_shoe`。 |
| `press_stapler` | 规划达标 | 29 / 100 | 原判据 29/100；右臂静止 30/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1-retry16/press_stapler`。 |
| `put_bottles_dustbin` | 候选已实现，seed待测 | 待测 | 三瓶原终态不变；正 x 瓶子不再由右臂搬运交接，左臂依次抓放并在原落瓶位置释放；x采样改为[-0.20,0.20]。 |
| `put_object_cabinet` | 规划未达标 | 0 / 100 | 原判据 0/100，右臂静止 0/100；六视角质量指标 5/6（独立指标）；批次 `outputs/left50/centered-v1-retry20/put_object_cabinet`。 |
| `rotate_qrcode` | 规划未达标 | 0 / 100 | 原判据 0/100，右臂静止 100/100；六视角质量指标 5/6（独立指标）；批次 `outputs/left50/centered-v1-retry19/rotate_qrcode`。 |
| `scan_object` | 候选已实现，seed待测 | 待测 | 物体静置桌面，左臂持扫描器对准；判据保留源投影几何和距离条件，要求左夹爪闭合。 |
| `shake_bottle` | 规划达标 | 39 / 100 | 原判据 39/100；右臂静止 58/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/shake_bottle`。 |
| `shake_bottle_horizontally` | 规划达标 | 39 / 100 | 原判据 37/100；右臂静止 58/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/shake_bottle_horizontally`。 |
| `stack_blocks_three` | 规划达标 | 28 / 100 | 原判据 28/100；右臂静止 100/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/stack_blocks_three`。 |
| `stack_blocks_two` | 规划达标 | 62 / 100 | 原判据 65/100；右臂静止 100/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/stack_blocks_two`。 |
| `stack_bowls_three` | 规划未达标 | 0 / 100 | 原判据 0/100，右臂静止 100/100；六视角质量指标 5/6（独立指标）；批次 `outputs/left50/centered-v1-retry20/stack_bowls_three`。 |
| `stack_bowls_two` | 规划达标 | 11 / 100 | 原判据 30/100；右臂静止 58/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/stack_bowls_two`。 |
| `stamp_seal` | 规划达标 | 49 / 100 | 原判据 48/100；右臂静止 100/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/stamp_seal`。 |
| `turn_switch` | 规划达标 | 88 / 100 | 原判据 77/100；右臂静止 98/100；六视角质量指标 5/6（独立于规划成功率）；批次 `outputs/left50/centered-v1/turn_switch`。 |


## 2026-12-16 验收口径校正

校正前程序将 planning success 直接当作任务 success。保留的 seed 明细含 plan、original 和 stationary，已将派生 success 改为三者同时为真，并按固定分母重算 summary.json。旧规划口径汇总保存在各输出目录的 `summary-plan-only.json`；源 seed、场景和判据均未删改。当前中心视角批次已完成 19 项 100-seed 记录，其中 12 项达到 10/100；adjust_bottle、blocks_ranking_size 和 click_alarmclock 重测后达标，hanging_mug 与 move_stapler_pad 重测后仍未达标。

## 2026-12-16 19:50 进度快照

已完整记录 26/41 个候选任务；含 `centered-v1-retry1` 后 19 项达到 10/100。仍未达标：`hanging_mug`、`move_stapler_pad`、`place_bread_skillet`、`place_can_basket`、`place_dual_shoes`、`place_fan`、`place_object_basket`。`place_object_scale` 为 88/100、10 次固定判据成功，在姿态矩阵转换的 arccos 数值边界处中断。

## 2026-12-15 恢复记录

远端连接恢复后确认没有验收进程存活。`blocks_ranking_size` 已写入 seed 0–38，3 次满足原判据。seed 39 在 `grasp_actor` 中因预抓取位姿规划返回空值触发断言，导致原队列退出。修改 `scripts/exp/left50/pilot.py`：仅将该精确断言记为本 seed 失败并继续；其他断言和异常仍会终止，以免隐藏程序错误。重启时从已保存 JSONL 继续，固定分母仍为 seed 0–99。

Tmux 使用项目随附二进制启动时缺少 `libutempter.so.0` 动态库；该库已存在于 `scripts/temp/runtime/usr/lib/x86_64-linux-gnu/`，通过设置 `LD_LIBRARY_PATH` 启动成功。恢复会话名为 `left50-accept`，运行 `emix-twin` 环境下的 `scripts/exp/left50/resume.sh`。启动后已确认 tmux 会话和 runner 进程存在；本记录不代表新一轮 seed 已完成。

## 2026-12-15 低成功率修复与重测

首轮 `click_alarmclock` 为 0/100，`hanging_mug` 为 0/100，`move_stapler_pad` 为 5/100。首轮结果保留在 `outputs/left50/centered-v1/`。闹钟改用左臂可达抓取姿态，保留源任务接触判据；挂杯改为左臂直接将杯子移动至架子，保留功能点和高度判据；订书机将放置姿态改为符合源判据的等绝对值四元数。以上修复仍待实测。

在远端 tmux 会话 `left50-repair` 中依次运行三项固定 seed 0–99 和六视角验收。结果写入 `outputs/left50/centered-v1-retry1/`，日志写入 `logs/left50-repair.log`。主队列继续运行。重测完成后依据实际结果继续调整未达标任务。

## 重测实测记录

| 任务 | 成功 seed | 视角初始帧 | 输出目录 |
|---|---:|---:|---|
| `click_alarmclock` | 达标 | 55 / 100 | 规划 100/100，原判据 55/100，右臂静止 100/100；六视角初始画面 6/6。输出 `outputs/left50/centered-v1-retry1/click_alarmclock`。 |
| `hanging_mug` | 改造后待验收 | 旧版 0 / 100 | Rack 竖直且底面贴桌；Mug 与 Rack 按左臂基座 x=0 的共享中心工作区采样。 |
| `move_stapler_pad` | 中心范围改造后待验收 | 旧版 0 / 100 | Stapler 与 Pad 保持正负对称，x 范围收至共享中心工作区 ±0.20；新结果待 `centered-v1-retry3`。 |

## 正面机位复核

同 seed 对比发现左夹爪遮挡正面画面。提高机位后，`move_playingcard_away` 的物体可见像素从 23 增至 151，`beat_block_hammer` 从 7 增至 210，`open_laptop` 从 494 变为 361。采用新机位，已完成任务通过 `scripts/exp/left50/refresh_front.py` 重新生成正面图，原图保留为 `cen_arm_front_cam-original.png`。重生成不改变 seed 成功率。

## 2026-12-16 临时流程改造记录（重叠旧十任务部分已撤回）

用户确认 Hanging Mug 可改为直接左臂挂杯并调整 Rack 初始化姿态/位置，要求 Rack 竖直且底面贴桌；同时确认 `place_bread_skillet`、`place_can_basket`、`place_dual_shoes` 可按当前单臂方案改动。已修改既有实现模块并建立 `left50/centered-v1-retry2` 串行验收批次。`place_cans_plasticbox` 既有实现已达标，保持复用且不重复开发。

## 2026-12-16 中心基座澄清与旧十项恢复

用户明确说明：活动左臂基座应在桌面中心 x=0，任务物体围绕该真实基座位置构造初始化范围；以先前十项为蓝本，不采用“原任务左侧分支”作为单臂采样原则。左臂中心批次在 `left_task_base.py` 中已补偿至 x=0，通用工作区 `CENTERED_WIDE_WORKSPACE` 为 x [-0.20,0.20]、y [-0.15,0.15]。Hanging Mug 已改用该共享工作区。

旧十项中发现本轮临时改动：`place_bread_skillet`、`place_can_basket`、`place_dual_shoes` 的未提交改动已恢复；`place_cans_plasticbox` 别名提交以 `7e1f4f1` 撤销，`blocks_ranking_size` 间距/判据提交以 `4b53363` 撤销。相关历史实验输出未删除。

曾提交的四任务 retry2 队列包含三项旧十任务，已取消；取消时 `outputs/left50/centered-v1-retry2/` 无新结果文件。本批现在仅保留 Hanging Mug，单项队列已重新提交。
| `hanging_mug` | 0/100 | 5/6 | `outputs/left50/centered-v1-retry2/hanging_mug` |
| `move_stapler_pad` | 0/100 | 5/6 | `outputs/left50/centered-v1-retry3/move_stapler_pad` |
| `place_fan` | 1/100 | 5/6 | `outputs/left50/centered-v1-retry4/place_fan` |
| `place_object_basket` | 0/100 | 5/6 | `outputs/left50/centered-v1-retry5/place_object_basket` |
| `place_shoe` | 0/100 | 5/6 | `outputs/left50/centered-v1-retry6/place_shoe` |
| `press_stapler` | 4/100 | 5/6 | `outputs/left50/centered-v1-retry7/press_stapler` |
| `put_object_cabinet` | 0/100 | 5/6 | `outputs/left50/centered-v1-retry8/put_object_cabinet` |
| `rotate_qrcode` | 0/100 | 5/6 | `outputs/left50/centered-v1-retry9/rotate_qrcode` |
| `stack_bowls_three` | 0/100 | 5/6 | `outputs/left50/centered-v1-retry10/stack_bowls_three` |
| `hanging_mug` | 0/100 | 5/6 | `outputs/left50/centered-v1-retry11/hanging_mug` |
| `move_stapler_pad` | 0/100 | 5/6 | `outputs/left50/centered-v1-retry12/move_stapler_pad` |
| `place_fan` | 1/100 | 5/6 | `outputs/left50/centered-v1-retry13/place_fan` |
| `place_object_basket` | 0/100 | 5/6 | `outputs/left50/centered-v1-retry14/place_object_basket` |
| `place_shoe` | 0/100 | 5/6 | `outputs/left50/centered-v1-retry15/place_shoe` |
| `press_stapler` | 29/100 | 5/6 | `outputs/left50/centered-v1-retry16/press_stapler` |
| `put_object_cabinet` | 0/100 | 5/6 | `outputs/left50/centered-v1-retry17/put_object_cabinet` |
| `rotate_qrcode` | 0/100 | 5/6 | `outputs/left50/centered-v1-retry18/rotate_qrcode` |
| `stack_bowls_three` | 0/100 | 5/6 | `outputs/left50/centered-v1-retry19/stack_bowls_three` |
| `hanging_mug` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry20/hanging_mug` |
| `hanging_mug` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry21/hanging_mug` |
| `hanging_mug` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry22/hanging_mug` |
| `hanging_mug` | 验收中 | retry23；固定 seed 0–99；六视角；目标点改为源判据使用的架子中心点 | `outputs/left50/centered-v1-retry23/hanging_mug` |


## 2026-12-19 Hanging Mug retry23

retry22 已完成固定 seed 0–99：规划成功 0/100，源任务判据成功 0/100，右臂静止 100/100，六张视角图已生成，像素质量为 5/6。100 个规划失败的首个失败点均在 `place_actor`（`move_index=2`），此前把 mug 功能点送到 rack 功能点，产生约 1.03–1.13 m 的高位放置路径并全部规划失败。

retry23 将放置目标平移到 `(rack_base + rack_functional_point) / 2`，即源任务判据所计算的架子中点；保持 mug 当前功能点四元数，源 `check_success`、初始化分布、六个预设相机及右臂行为均不修改。该变更只调整放置目标，不改成功判据。结果输出到 `outputs/left50/centered-v1-retry23/hanging_mug/`，运行日志到 `logs/left50-hanging-mug-retry23.log`。验收口径为规划成功至少 10/100；源判据、右臂静止和六视角像素质量分别记录，不参与规划成功率计算。retry23 于 2026-12-19 14:12:54 CST 在 tmux 会话 `left50-hang23` 启动并已完成：规划 100/100（通过阈值 10/100），源判据 0/100，右臂静止 100/100，六视角图文件 6/6，像素质量 5/6。结果见 `outputs/left50/centered-v1-retry23/hanging_mug/summary.json`；`.complete` 已生成。图像质量和源判据均独立记录，不计入规划成功率。
| `hanging_mug` | 100/100 | 源判据 0/100；右臂静止 100/100；六视角图 6/6；像素质量 5/6 | `outputs/left50/centered-v1-retry23/hanging_mug` |


## place_fan 后续诊断安排

`centered-v1-retry4`、`retry13` 和诊断批 `retry14` 的规划成功均为 1/100；retry14 源判据 1/100、右臂静止 52/100、六张视角图 6/6、像素质量 5/6。retry14 保存了初始布局：型号 4 共 42 个 seed，规划成功 0；型号 5 共 58 个 seed，规划成功 1。唯一成功 seed 64 使用型号 5，四元数 `[-0.283216, -0.283216, 0.647794, 0.647794]`。这只是单个成功样本，方向关联需复测。

retry15 固定型号 5 和 retry14 唯一成功 seed 的初始四元数，保持原始 fan/pad 位置抽样代码和动作不变；创建 pose 前仍消耗原有随机朝向与型号抽样，从而让固定 seed 下的位置布局与 retry14 配对一致。该方向由一条成功样本提出，retry15 以 100 个固定 seed 实测，成功阈值仍为规划成功至少 10/100，源判据、右臂静止和像素质量分别记录；六个预设相机不修改。实现已提交并推送 RoboTwin `emix` 的 `5b4f714`。retry15 于 2026-12-19 22:42:14 CST 在 tmux `left50-fan15` 启动并已完成：规划 26/100、源判据 19/100、右臂静止 86/100、六视角图 6/6、像素质量 5/6。汇总见 `outputs/left50/centered-v1-retry15/place_fan/summary.json` 和 `views/summary.json`；`.complete` 已生成。结果写入 `outputs/left50/centered-v1-retry15/place_fan/`，日志写入 `logs/left50-place-fan-retry15.log`。

| 批次 | 规划成功 | 源判据 | 右臂静止 | 六视角图 | 像素质量 | 输出目录 |
|---|---:|---:|---:|---:|---:|---|
| retry14 | 1/100 | 1/100 | 52/100 | 6/6 | 5/6 | `outputs/left50/centered-v1-retry14/place_fan` |
| retry15 | 26/100 | 19/100 | 86/100 | 6/6 | 5/6 | `outputs/left50/centered-v1-retry15/place_fan` |
| `place_fan` | 26/100 | 19/100；右臂静止 86/100；视角质量 5/6 | `outputs/left50/centered-v1-retry15/place_fan` |


## move_stapler_pad 后续诊断安排

`centered-v1-retry12` 的 100 个 seed 规划成功 0/100、源判据 0/100、右臂静止 90/100、六视角质量 5/6。retry13 加入布局和失败动作诊断，结果仍为规划 0/100、源判据 0/100、右臂静止 90/100、六张视角图 6/6、像素质量 5/6。首次失败分布为 `move_index=2` 放置 88 次、抓取/抬升各 1 次，另有 10 次预抓取位姿空值异常。88 个放置失败里有 69 个末端目标 z 低于桌面高度 0.741 m。

定位到 centered wrapper 的 `pad_pose` 目标四元数为 `[0.5, 0.5, 0.5, 0.5]`，而源专家的 target frame 是 `[0.707, 0, 0, 0.707]`。现已将 wrapper 改为使用源专家目标 frame（RoboTwin `emix` commit `c1ec161`）；原 `check_success`、左右位置范围、随机姿态、型号和六个相机保持不变。retry14 于 2026-12-20 09:25:43 CST 在 tmux `left50-stapler14` 启动并已完成：规划 37/100、源判据 37/100、右臂静止 90/100、六视角图 6/6、像素质量 5/6。阈值为 10/100，结果见 `outputs/left50/centered-v1-retry14/move_stapler_pad/summary.json`；`.complete` 已生成。输出 `outputs/left50/centered-v1-retry14/move_stapler_pad/`，日志 `logs/left50-move-stapler-retry14.log`。

| 批次 | 规划成功 | 源判据 | 右臂静止 | 六视角图 | 像素质量 | 输出目录 |
|---|---:|---:|---:|---:|---:|---|
| retry13 | 0/100 | 0/100 | 90/100 | 6/6 | 5/6 | `outputs/left50/centered-v1-retry13/move_stapler_pad` |
| retry14 | 37/100 | 37/100 | 90/100 | 6/6 | 5/6 | `outputs/left50/centered-v1-retry14/move_stapler_pad` |
| `move_stapler_pad` | 0/100 | 0/100；右臂静止 90/100；视角质量 5/6 | `outputs/left50/centered-v1-retry13/move_stapler_pad` |


## place_object_basket 恢复路径

retry14、retry15 和 retry16 均为规划 0/100、源判据 0/100、右臂静止 93/100；各批六张视角图 6/6，像素质量 5/6。retry15/16 保留源恢复动作。retry16 首次失败分布为放置 `move_index=2` 62 次、抬升 `move_index=1` 31 次，另有 7 次预抓取空目标异常；93 个恢复案例随后都在 `move_index=3` 再次失败。

恢复动作将篮子位置 `place_pose` 直接当成末端位姿。多事件记录显示该恢复末端目标范围为 x [-0.1894, 0.00282]、y [-0.21548, -0.00552]、z [0.99199, 1.04357]。retry17 将恢复阶段两个物体目标都通过 `get_place_pose` 按当前 grasp 变换换算成末端位姿。左臂动作、初始分布、原 `check_success`、机位和阈值不变。实现已推送至 RoboTwin `emix` commit `23bcc54`；固定 seed 0–99 验收于 2026-12-20 15:12:07 CST 在 tmux `left50-basket17` 启动。15:14:45 的中途快照为 60/100 seeds、规划成功 0；失败事件累计 move1=16、move2=38、move3=54。该快照不是完整验收结果，最终指标待 100 seeds 完成。成功阈值为 10/100。输出 `outputs/left50/centered-v1-retry17/place_object_basket/`，日志 `logs/left50-place-object-basket-retry17.log`。

| 批次 | 规划成功 | 源判据 | 右臂静止 | 六视角图 | 像素质量 | 输出目录 |
|---|---:|---:|---:|---:|---:|---|
| retry14 | 0/100 | 0/100 | 93/100 | 6/6 | 5/6 | `outputs/left50/centered-v1-retry14/place_object_basket` |
| retry15 | 0/100 | 0/100 | 93/100 | 6/6 | 5/6 | `outputs/left50/centered-v1-retry15/place_object_basket` |
| retry16 | 0/100 | 0/100 | 93/100 | 6/6 | 5/6 | `outputs/left50/centered-v1-retry16/place_object_basket` |
| `place_object_basket` | 0/100 | 0/100；右臂静止 93/100；视角质量 5/6 | `outputs/left50/centered-v1-retry17/place_object_basket` |


## rotate_qrcode 失败布局诊断

`centered-v1-retry18/rotate_qrcode` 的规划和源判据均为 0/100，右臂静止 100/100；六个视角图已生成，像素质量 5/6。该历史批次没有首败动作和物体模型/姿态元数据，不能从其 0/100 结果区分抓取、搬运和放置失败。

retry19 保持二维码位置范围、随机角度、目标位姿、规划动作、原 `check_success` 与六个相机不变，只将 model id、二维码初始位置/四元数和 target pose 写入 seed JSONL，由 pilot 同时记录首败动作。固定 seed 0–99，规划成功阈值仍为 10/100；输出 `outputs/left50/centered-v1-retry19/rotate_qrcode/`，日志 `logs/left50-rotate-qrcode-retry19.log`。诊断实现已推送，retry19 尚未启动且无新测量结果。
| `place_object_basket` | 10/100 | 0/100；右臂静止 67/100；视角质量 5/6 | `outputs/left50/centered-v1-retry20/place_object_basket` |

## 2026-12-20 六视角覆盖静态复核

检查时间：2026-12-20 16:35 CST。RoboTwin 的 `description/task_instruction/` 顶层包含任务原始说明和生成变体；排除视角后缀文件，再去掉 11 个已存在的左臂兼容名称，得到 50 个原始任务名。11 个兼容名称为 `blocks_ranking_rgb_left`、`blocks_ranking_size_left`、`hanging_mug_left`、`place_bread_basket_left`、`place_bread_skillet_left`、`place_burger_fries_left`、`place_can_basket_left`、`place_cans_plasticbox_left`、`place_dual_shoes_left`、`stack_blocks_two_left`、`stack_bowls_two_left`。

41 个原始任务名与左臂 `cen_arm_top_cam` 任务入口逐项一致；与其余五个视角目录的任务名集合也一致。六个目录各有 41 个任务入口，缺失入口数为 0。`task_config/left/<camera>/` 中与这些任务及视角对应的配置缺失数为 0。与原始 50 项相比，未列入候选实现的 9 项是 `dump_bin_bigbin`、`grab_roller`、`handover_block`、`handover_mic`、`lift_pot`、`pick_diverse_bottles`、`pick_dual_bottles`、`put_bottles_dustbin`、`scan_object`，与本表受限任务一致。

本次是入口、任务名和配置的静态覆盖核对，不代表 seed 成功率或像素质量验收；既有及进行中的实测结果仍按各自 100-seed 输出记录。

交叉计数补充：再按 RoboTwin 的 `envs/*.py` 顶层模块核对，54 个模块中排除 3 个框架模块（`_GLOBAL_CONFIGS`、`_base_task`、`model_utils`）及额外的历史单左臂 `click_bell_left` 模块后，得到 50 个原始任务模块。41 个候选入口与这 50 项逐项匹配，差集仍是表中 9 个受限任务。此交叉计数不依赖指令 JSON 中的生成变体命名。

成功判据静态复核：41 个候选实现的 `check_success` 都通过原任务类的继承链委托给原始 RoboTwin 任务方法，或显式调用原任务类的 `check_success(self)`。验收脚本另行计算 `plan_success`、原始 `check_success` 与右臂静止；主成功率只累计 `plan_success`。本次复核没有改动任何判据。
| `place_shoe` | 1/100 | 0/100；右臂静止 84/100；视角质量 5/6 | `outputs/left50/centered-v1-retry20/place_shoe` |
| `put_object_cabinet` | 0/100 | 0/100；右臂静止 0/100；视角质量 5/6 | `outputs/left50/centered-v1-retry20/put_object_cabinet` |
| `rotate_qrcode` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry19/rotate_qrcode` |

## 2026-12-20 固定相机预设复核（当前有效）

相机代码历史核验显示：六个居中机位的 `CameraSpec` 与原始子模块提交 `4640cc4` 完全一致；当前子模块包含恢复提交 `a725cd2`。此前 `7306d3c` 与 `6dfce74` 临时改变了正面机位，最终 raised 位姿为 `(0, -0.85, 1.60)`；当前固定预设已恢复为 `(0, -0.30, 0.8)`。规划 seed 结果不依赖机位。

对主表当前指向的 41 个完整输出目录核对相机版本时，28 个正面报告标记为 `preset-front-v1`，13 个仍标记为 `raised-front-v1`，因此“文件齐全”不能等同于“机位已验收”。13 项中 10 项保留有 `cen_arm_front_cam-original.png`，另外 3 项没有备份；全部计划用当前原始预设按已记录 seed 重新生成正面图及像素报告。其他五张视角图与规划 seed 结果不需重测。恢复脚本 `scripts/temp/restore_original_front_views.py` 已准备并通过语法检查，尚未运行；等待当前诊断 runner 结束后再执行，避免竞争仿真资源。历史相机调整记录保留在 `docs/logs/20261215-left50-front.md`，本段覆盖其“采用新机位”的当前状态。

上述 28/13 是相机审计时主表对应输出的快照，不代表 runner 后续替换输出后的实时数量；下一次定时检查后，应按当时主表重新核验 `raised-front-v1` 项并只重渲染仍被主表引用的过期正面图。
| `stack_bowls_three` | 0/100 | 0/100；右臂静止 100/100；视角质量 5/6 | `outputs/left50/centered-v1-retry20/stack_bowls_three` |

## 2026-12-20 远程范围、旧十项与语义改动复核

- 操作范围：SSH 别名 BAAI-desktop，项目 /home/user/Projects/EMIX，主分支 dev/ev-dg；仅涉及其 third_party/RoboTwin 子仓库 emix 分支。
- 旧十项核对：RoboTwin 当前代码与 50 项开发前基线 4b53363 对比时，十个旧任务适配器文件均有差异。已按此前授权将这十个文件恢复至 4b53363 内容，并推送恢复提交 d45bbf1。旧十项未重新开发；此次是恢复此前被改动的文件。
- 当前验收统计：主表为 37/41 个候选任务达到规划门槛（固定 seed 0–99 中至少 10 个 plan_success），4/41 未达标；另有 9 项受限。按旧十项默认达标，新 40 项拆分为 27 项规划达标、4 项未达标、9 项未测。该规划口径不代表原任务 check_success 通过。
- 语义口径：源任务目标判据被改写的新增任务数为 0；但相对源任务动作序列有流程级变化的新增任务为 3 项：
  - hanging_mug：改为左臂直接挂杯，并调整 Rack 初始化姿态/位置；用户此前明确允许。
  - place_object_basket：主放置失败时改试篮子的另一功能点，并由左臂继续处理篮子；retry20 规划 10/100、源判据 0/100。该流程含重新进入回退规划的 plan_success 状态处理，不能把规划达标解读成目标完成。
  - put_object_cabinet：原任务由两臂分别处理物体和抽屉；当前改为左臂先开抽屉并释放，再抓物体放入。retry20 规划 0/100。
- retry21：全局索引仍记为四项固定 seed 验收运行中，结果待发布；本次未查询进程或轮询结果。
- 除上述恢复提交和本范围内的文档记录外，没有操作其他本地或远程项目。

## 2026-12-20 两项流程改动的用户确认

用户已阅读并批准 place_object_basket 与 put_object_cabinet 的单臂改造，要求所有涉及右臂回退或按物体位置选择左右臂的路径统一使用左臂。静态核对当前实际 left-oppo-cam 入口：两项入口分别继承 PlaceObjectBasketCenteredLeft 与 PutObjectCabinetCenteredLeft。篮子任务的 arm_tag 在初始化中固定为 left，主放置与回退路径均复用该值；柜子任务在完整 play_once 中固定 ArmTag('left')，开抽屉和放物体均用左臂。物体位于左/右侧的采样只决定物体初始化位置，不切换机械臂。未发现右臂回退或按位置选择左右臂的执行分支，因此无需新增代码修改。RoboTwin 原始双臂任务定义保持原样，单臂运行入口使用上述 left-only 覆盖实现。

## 2026-12-20 23:06:38 CST 旧任务适配器基线复核

RoboTwin 子仓库 `emix` 分支当前提交 `e08ea70`，与50项开发前基线 `4b53363` 对比，`envs/left/cen_arm_top_cam/` 下的42个基线文件没有任何修改或删除；子仓库工作区干净。该检查只证明此任务适配器目录内的基线文件保持原样，不外推到其他共享配置路径。

## 2026-12-20 23:14:25 CST 九项待测实现左臂调用静态审计

静态核对 lift_pot、grab_roller、pick_diverse_bottles、pick_dual_bottles、dump_bin_bigbin、handover_block、handover_mic、put_bottles_dustbin、scan_object 的 left_cen_arm_top_cam 入口及其实现模块。九项操纵调用均显式指定 ArmTag("left")；扫描的 ArmTag、arm_tag、move、actions_by_arm2 和 right_arm 相关路径未发现右臂动作分支。此项为静态代码检查，不等于动态执行验证，也不计入 seed SR。

## 2026-12-20 23:15:34 CST retry21 四项单左臂实现静态复核

retry21 使用的四个实际实现模块中，place_shoe、rotate_qrcode、stack_bowls_three、put_object_cabinet 的操纵调用均固定 ArmTag("left")。针对 ArmTag、arm_tag、actions_by_arm2、right_arm 和 move 的静态扫描未发现右臂动作路径。此项不改变实现、不代表 seed SR 结果；四项当前实现保持不变以免影响本批验收。

## 2026-12-20 23:26:09 CST 九项未测任务居中采样静态复核

LeftTaskBase 将活动左臂基座补偿至 x=0。九项候选的源/覆写初始化范围核对结果：lift_pot 的 pot x[-0.05,0.05]；grab_roller x[-0.15,0.15]；handover_block 的 box 与 target x[-0.15,0.15]；handover_mic x[-0.20,0.20]；scan_object 的 scanner 与 tea box 均 x[-0.15,0.15]；dump_bin_bigbin 的 desk bin x[-0.20,0.20]；put_bottles_dustbin 的 bottle x[-0.25,0.30]，中心0.025；两项双瓶任务分别在 x[-0.25,-0.05] 与 [0.05,0.25] 采样，瓶对范围关于 x=0 对称。dump_bin_bigbin 与 put_bottles_dustbin 的 table_xy_bias=[0.3,0] 是桌面位置，不改左臂基座坐标。此为静态采样检查，不证明可达性或 seed SR；本次不改采样。

## 2026-12-20 23:30 retry21 结果门禁

23:30 的完整产物检查中，place_shoe、rotate_qrcode、stack_bowls_three、put_object_cabinet 均无 .complete、summary.json、seeds.jsonl。没有新增 seed 指标，统计保持新40项27达标、13未达标或未测（4项已测未达标，9项未测）。未检查进程或中间输出，不推断批次状态；retry22 不启动，等待下一次定时完整结果门禁。

## 2026-12-20 23:35:58 CST 定时 SSH 连接配置修复

定时任务22:30运行记录显示本地 SSH 配置错误导致未接触远端。核验本机配置目录/文件权限为700/600，交互环境解析 BAAI-desktop 成功；两个自动化已改用显式配置路径 /Users/rogers/.ssh/config，并恢复半点任务为 active。错峰时点为00:00/00:30。此项不涉及任务代码或seed结果。
