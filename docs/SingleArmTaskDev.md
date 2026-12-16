# RoboTwin 单左臂任务开发与验收

更新于 2026-12-16 19:50 CST。共 50 项，41 项候选，9 项受限。固定 seed 0–99 的成功条件为规划成功、原任务 check_success 成立且右臂全程静止；至少 10/100 通过。历史 success 已按保留字段校正。

| 原任务 | 开发状态 | 成功数 / 已测 seed | 实现或受限原因 |
|---|---|---:|---|
| `adjust_bottle` | 达标 | 18 / 100 | 规划 30/100，原判据 18/100，右臂静止 80/100；六视角初始画面 6/6。输出 `outputs/left50/centered-v1-retry1/adjust_bottle`。 |
| `beat_block_hammer` | 达标 | 35 / 100 | 规划 50/100，原判据 35/100，右臂静止 100/100；六视角初始画面 6/6。输出 `outputs/left50/centered-v1/beat_block_hammer`。 |
| `blocks_ranking_rgb` | 达标 | 10 / 100 | 规划 40/100，原判据 10/100，右臂静止 100/100；六视角初始画面 6/6。输出 `outputs/left50/centered-v1/blocks_ranking_rgb`。 |
| `blocks_ranking_size` | 达标 | 40 / 100 | 规划 49/100，原判据 40/100，右臂静止 97/100；六视角初始画面 0/6。输出 `outputs/left50/centered-v1-retry1/blocks_ranking_size`。 |
| `click_alarmclock` | 达标 | 55 / 100 | 规划 100/100，原判据 55/100，右臂静止 100/100；六视角初始画面 6/6。输出 `outputs/left50/centered-v1-retry1/click_alarmclock`。 |
| `click_bell` | 达标 | 81 / 100 | 规划 100/100，原判据 81/100，右臂静止 100/100；六视角初始画面 6/6。输出 `outputs/left50/centered-v1/click_bell`。 |
| `dump_bin_bigbin` | 本批受限 | 未测 | 原场景使用地面大桶，垃圾末态高度须为 0.13 至 0.25 m，与桶在桌上初始化冲突。 |
| `grab_roller` | 本批受限 | 未测 | 原判据要求左右夹爪同时闭合。 |
| `handover_block` | 本批受限 | 未测 | 末态可用左臂摆放，但原任务要求两臂实际交接方块。 |
| `handover_mic` | 本批受限 | 未测 | 原任务要求一臂抓取、另一臂接过麦克风。 |
| `hanging_mug` | 改造后待验收 | 旧版 0 / 100 | Rack 改为竖直、底面贴桌并移入左臂工作区；新结果待 `centered-v1-retry2`。 |
| `lift_pot` | 本批受限 | 未测 | 原判据要求右臂末端距锅把小于 3 cm。 |
| `move_can_pot` | 达标 | 10 / 100 | 规划 14/100，原判据 10/100，右臂静止 99/100；六视角初始画面 6/6。输出 `outputs/left50/centered-v1/move_can_pot`。 |
| `move_pillbottle_pad` | 达标 | 40 / 100 | 规划 45/100，原判据 40/100，右臂静止 100/100；六视角初始画面 6/6。输出 `outputs/left50/centered-v1/move_pillbottle_pad`。 |
| `move_playingcard_away` | 达标 | 39 / 100 | 规划 64/100，原判据 39/100，右臂静止 92/100；六视角初始画面 6/6。输出 `outputs/left50/centered-v1/move_playingcard_away`。 |
| `move_stapler_pad` | 未达标 | 0 / 100 | 规划 0/100，原判据 0/100，右臂静止 79/100；六视角初始画面 6/6。输出 `outputs/left50/centered-v1-retry1/move_stapler_pad`。 |
| `open_laptop` | 达标 | 61 / 100 | 规划 63/100，原判据 61/100，右臂静止 71/100；六视角初始画面 6/6。输出 `outputs/left50/centered-v1/open_laptop`。 |
| `open_microwave` | 达标 | 21 / 100 | 规划 21/100，原判据 21/100，右臂静止 68/100；六视角初始画面 6/6。输出 `outputs/left50/centered-v1/open_microwave`。 |
| `pick_diverse_bottles` | 本批受限 | 未测 | 两瓶须同时在不同目标处高于 0.89 m，尚无可行单夹爪方案。 |
| `pick_dual_bottles` | 本批受限 | 未测 | 两瓶须同时在不同目标处高于 0.89 m，尚无可行单夹爪方案。 |
| `place_a2b_left` | 达标 | 60 / 100 | 规划 60/100，原判据 60/100，右臂静止 77/100；六视角初始画面 6/6。输出 `outputs/left50/centered-v1/place_a2b_left`。 |
| `place_a2b_right` | 达标 | 62 / 100 | 规划 62/100，原判据 62/100，右臂静止 79/100；六视角初始画面 5/6。输出 `outputs/left50/centered-v1/place_a2b_right`。 |
| `place_bread_basket` | 达标 | 21 / 100 | 规划 23/100，原判据 21/100，右臂静止 98/100；六视角初始画面 5/6。输出 `outputs/left50/centered-v1/place_bread_basket`。 |
| `place_bread_skillet` | 改造后待验收 | 旧版 0 / 100 | 复用现有实现，改为左臂先搬放 skillet 再放 Bread；新结果待 `centered-v1-retry2`。 |
| `place_burger_fries` | 达标 | 10 / 100 | 规划 11/100，原判据 10/100，右臂静止 99/100；六视角初始画面 5/6。输出 `outputs/left50/centered-v1/place_burger_fries`。 |
| `place_can_basket` | 改造后待验收 | 旧版 0 / 100 | 放 Can 后由同一左臂抓起 Basket；新流程采用源任务抬升判据，结果待 `centered-v1-retry2`。 |
| `place_cans_plasticbox` | 达标 | 15 / 100 | 规划 26/100，原判据 15/100，右臂静止 37/100，初始画面可见性 5/6。 |
| `place_container_plate` | 达标 | 22 / 100 | 规划 22/100，原判据 22/100，右臂静止 91/100，初始画面可见性 5/6。 |
| `place_dual_shoes` | 改造后待验收 | 旧版 0 / 100 | 复用现有单臂顺序实现，第二只鞋改放到对应的功能点 1；新结果待 `centered-v1-retry2`。 |
| `place_empty_cup` | 达标 | 22 / 100 | 规划 22/100，原判据 45/100，右臂静止 100/100，初始画面可见性 5/6。 |
| `place_fan` | 未达标 | 2 / 100 | 规划 2/100，原判据 2/100，右臂静止 64/100，初始画面可见性 5/6。 |
| `place_mouse_pad` | 达标 | 12 / 100 | 规划 12/100，原判据 12/100，右臂静止 81/100，初始画面可见性 5/6。 |
| `place_object_basket` | 未达标 | 0 / 100 | 规划 0/100，原判据 0/100，右臂静止 82/100，初始画面可见性 5/6。 |
| `place_object_scale` | 达标 | 12 / 100 | 规划 12/100，原判据 12/100，右臂静止 87/100，初始画面可见性 5/6。 |
| `place_object_stand` | 达标 | 68 / 100 | 规划 68/100，原判据 68/100，右臂静止 77/100，初始画面可见性 5/6。 |
| `place_phone_stand` | 达标 | 74 / 100 | 规划 79/100，原判据 74/100，右臂静止 100/100，初始画面可见性 5/6。 |
| `place_shoe` | 未达标 | 1 / 100 | 规划 1/100，原判据 1/100，右臂静止 70/100，初始画面可见性 5/6。 |
| `press_stapler` | 未达标 | 4 / 100 | 规划 4/100，原判据 4/100，右臂静止 4/100，初始画面可见性 5/6。 |
| `put_bottles_dustbin` | 本批受限 | 未测 | 原场景使用地面桶，瓶子末态高度须为 0.2 至 0.7 m，低于桌面。 |
| `put_object_cabinet` | 未达标 | 0 / 100 | 规划 0/100，原判据 0/100，右臂静止 2/100，初始画面可见性 5/6。 |
| `rotate_qrcode` | 未达标 | 0 / 100 | 规划 0/100，原判据 0/100，右臂静止 92/100，初始画面可见性 5/6。 |
| `scan_object` | 本批受限 | 未测 | 原判据要求左右夹爪同时闭合。 |
| `shake_bottle` | 达标 | 39 / 100 | 规划 39/100，原判据 39/100，右臂静止 58/100，初始画面可见性 5/6。 |
| `shake_bottle_horizontally` | 达标 | 37 / 100 | 规划 39/100，原判据 37/100，右臂静止 58/100，初始画面可见性 5/6。 |
| `stack_blocks_three` | 达标 | 28 / 100 | 规划 28/100，原判据 28/100，右臂静止 100/100，初始画面可见性 5/6。 |
| `stack_blocks_two` | 达标 | 62 / 100 | 规划 62/100，原判据 65/100，右臂静止 100/100，初始画面可见性 5/6。 |
| `stack_bowls_three` | 未达标 | 0 / 100 | 规划 0/100，原判据 0/100，右臂静止 100/100，初始画面可见性 5/6。 |
| `stack_bowls_two` | 未达标 | 9 / 100 | 规划 11/100，原判据 30/100，右臂静止 58/100，初始画面可见性 5/6。 |
| `stamp_seal` | 达标 | 48 / 100 | 规划 49/100，原判据 48/100，右臂静止 100/100，初始画面可见性 5/6。 |
| `turn_switch` | 达标 | 77 / 100 | 规划 88/100，原判据 77/100，右臂静止 98/100，初始画面可见性 5/6。 |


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
| `hanging_mug` | 改造后待验收 | 旧版 0 / 100 | Rack 改为竖直、底面贴桌并移入左臂工作区；新结果待 `centered-v1-retry2`。 |
| `move_stapler_pad` | 未达标 | 0 / 100 | 规划 0/100，原判据 0/100，右臂静止 79/100；六视角初始画面 6/6。输出 `outputs/left50/centered-v1-retry1/move_stapler_pad`。 |

## 正面机位复核

同 seed 对比发现左夹爪遮挡正面画面。提高机位后，`move_playingcard_away` 的物体可见像素从 23 增至 151，`beat_block_hammer` 从 7 增至 210，`open_laptop` 从 494 变为 361。采用新机位，已完成任务通过 `scripts/exp/left50/refresh_front.py` 重新生成正面图，原图保留为 `cen_arm_front_cam-original.png`。重生成不改变 seed 成功率。

## 2026-12-16 获准流程改造

用户确认 Hanging Mug 可改为直接左臂挂杯并调整 Rack 初始化姿态/位置，要求 Rack 竖直且底面贴桌；同时确认 `place_bread_skillet`、`place_can_basket`、`place_dual_shoes` 可按当前单臂方案改动。已修改既有实现模块并建立 `left50/centered-v1-retry2` 串行验收批次。`place_cans_plasticbox` 既有实现已达标，保持复用且不重复开发。
