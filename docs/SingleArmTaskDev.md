# RoboTwin 单左臂任务开发与验收

更新于 2026-12-15 15:50:40。共 50 项，41 项已接入六个居中视角，9 项受限。固定 0–99 seed 全量验收已启动，使用 emix-twin 环境；原成功判据为规划成功、原任务判据成功且右臂静止。六个入口均已通过导入与配置检查。表中计数来自 outputs/left50/centered-v1；在 left_oppo_cam 上固定测试 seed 0–99，以原判据、规划成功且右臂静止为成功，至少成功 10 次通过。其他五机位的实际画面待验收。

| 原任务 | 开发状态 | 成功数 / 已测 seed | 实现或受限原因 |
|---|---|---:|---|
| `adjust_bottle` | 达标 | 18 / 100 | 六视角初始帧通过 6/6。 |
| `beat_block_hammer` | 达标 | 35 / 100 | 六视角初始帧通过 6/6。 |
| `blocks_ranking_rgb` | 达标 | 10 / 100 | 六视角初始帧通过 6/6。 |
| `blocks_ranking_size` | 需复核 | 7 / 100 | 六视角初始帧通过 6/6。 |
| `click_alarmclock` | 达标 | 55 / 100 | 六视角初始帧通过 6/6。 |
| `click_bell` | 达标 | 81 / 100 | 六视角初始帧通过 6/6。 |
| `dump_bin_bigbin` | 本批受限 | 未测 | 原场景使用地面大桶，垃圾末态高度须为 0.13 至 0.25 m，与桶在桌上初始化冲突。 |
| `grab_roller` | 本批受限 | 未测 | 原判据要求左右夹爪同时闭合。 |
| `handover_block` | 本批受限 | 未测 | 末态可用左臂摆放，但原任务要求两臂实际交接方块。 |
| `handover_mic` | 本批受限 | 未测 | 原任务要求一臂抓取、另一臂接过麦克风。 |
| `hanging_mug` | 需复核 | 0 / 100 | 六视角初始帧通过 6/6。 |
| `lift_pot` | 本批受限 | 未测 | 原判据要求右臂末端距锅把小于 3 cm。 |
| `move_can_pot` | 达标 | 10 / 100 | 六视角初始帧通过 6/6。 |
| `move_pillbottle_pad` | 达标 | 40 / 100 | 六视角初始帧通过 6/6。 |
| `move_playingcard_away` | 达标 | 39 / 100 | 六视角初始帧通过 6/6。 |
| `move_stapler_pad` | 需复核 | 0 / 100 | 六视角初始帧通过 6/6。 |
| `open_laptop` | 达标 | 61 / 100 | 六视角初始帧通过 6/6。 |
| `open_microwave` | 达标 | 21 / 100 | 六视角初始帧通过 6/6。 |
| `pick_diverse_bottles` | 本批受限 | 未测 | 两瓶须同时在不同目标处高于 0.89 m，尚无可行单夹爪方案。 |
| `pick_dual_bottles` | 本批受限 | 未测 | 两瓶须同时在不同目标处高于 0.89 m，尚无可行单夹爪方案。 |
| `place_a2b_left` | 达标 | 60 / 100 | 六视角初始帧通过 6/6。 |
| `place_a2b_right` | 需复核 | 62 / 100 | 六视角初始帧通过 5/6。 |
| `place_bread_basket` | 规划达标 | 23 / 100 | 原判据及右臂静止 21/100，初始画面可见性 5/6。 |
| `place_bread_skillet` | 规划达标 | 40 / 100 | 原判据及右臂静止 0/100，初始画面可见性 5/6。 |
| `place_burger_fries` | 规划达标 | 11 / 100 | 原判据及右臂静止 10/100，初始画面可见性 5/6。 |
| `place_can_basket` | 规划达标 | 66 / 100 | 原判据及右臂静止 0/100，初始画面可见性 5/6。 |
| `place_cans_plasticbox` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `place_container_plate` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `place_dual_shoes` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `place_empty_cup` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `place_fan` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `place_mouse_pad` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `place_object_basket` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `place_object_scale` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `place_object_stand` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `place_phone_stand` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `place_shoe` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `press_stapler` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `put_bottles_dustbin` | 本批受限 | 未测 | 原场景使用地面桶，瓶子末态高度须为 0.2 至 0.7 m，低于桌面。 |
| `put_object_cabinet` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `rotate_qrcode` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `scan_object` | 本批受限 | 未测 | 原判据要求左右夹爪同时闭合。 |
| `shake_bottle` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `shake_bottle_horizontally` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `stack_blocks_three` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `stack_blocks_two` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `stack_bowls_three` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `stack_bowls_two` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `stamp_seal` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |
| `turn_switch` | 可开发，已接入 | 未测 | 已实现六视角，等待完整仿真验收。 |


## 2026-12-15 恢复记录

远端连接恢复后确认没有验收进程存活。`blocks_ranking_size` 已写入 seed 0–38，3 次满足原判据。seed 39 在 `grasp_actor` 中因预抓取位姿规划返回空值触发断言，导致原队列退出。修改 `scripts/exp/left50/pilot.py`：仅将该精确断言记为本 seed 失败并继续；其他断言和异常仍会终止，以免隐藏程序错误。重启时从已保存 JSONL 继续，固定分母仍为 seed 0–99。

Tmux 使用项目随附二进制启动时缺少 `libutempter.so.0` 动态库；该库已存在于 `scripts/temp/runtime/usr/lib/x86_64-linux-gnu/`，通过设置 `LD_LIBRARY_PATH` 启动成功。恢复会话名为 `left50-accept`，运行 `emix-twin` 环境下的 `scripts/exp/left50/resume.sh`。启动后已确认 tmux 会话和 runner 进程存在；本记录不代表新一轮 seed 已完成。

## 2026-12-15 低成功率修复与重测

首轮 `click_alarmclock` 为 0/100，`hanging_mug` 为 0/100，`move_stapler_pad` 为 5/100。首轮结果保留在 `outputs/left50/centered-v1/`。闹钟改用左臂可达抓取姿态，保留源任务接触判据；挂杯改为左臂直接将杯子移动至架子，保留功能点和高度判据；订书机将放置姿态改为符合源判据的等绝对值四元数。以上修复仍待实测。

在远端 tmux 会话 `left50-repair` 中依次运行三项固定 seed 0–99 和六视角验收。结果写入 `outputs/left50/centered-v1-retry1/`，日志写入 `logs/left50-repair.log`。主队列继续运行。重测完成后依据实际结果继续调整未达标任务。

## 重测实测记录

| 任务 | 成功 seed | 视角初始帧 | 输出目录 |
|---|---:|---:|---|
| `click_alarmclock` | 55/100 | 6/6 | `outputs/left50/centered-v1-retry1/click_alarmclock` |
| `hanging_mug` | 0/100 | 6/6 | `outputs/left50/centered-v1-retry1/hanging_mug` |
| `move_stapler_pad` | 0/100 | 6/6 | `outputs/left50/centered-v1-retry1/move_stapler_pad` |

## 正面机位复核

同 seed 对比发现左夹爪遮挡正面画面。提高机位后，`move_playingcard_away` 的物体可见像素从 23 增至 151，`beat_block_hammer` 从 7 增至 210，`open_laptop` 从 494 变为 361。采用新机位，已完成任务通过 `scripts/exp/left50/refresh_front.py` 重新生成正面图，原图保留为 `cen_arm_front_cam-original.png`。重生成不改变 seed 成功率。
