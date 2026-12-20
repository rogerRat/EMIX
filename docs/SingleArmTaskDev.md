# RoboTwin 新40项清理后状态

更新时间：2026-12-21

## 保留口径

仅保留固定 seed 0–99 中 `seeds.jsonl` 的 `plan` 成功至少 10 次（SR >= 0.1）的新任务代码和完整结果。原判据、右臂静止和视角质量独立记录，不改变规划门槛。

主仓库分支为 `dev/ev-dg`，RoboTwin 子仓库分支为 `emix`。开发前基线为 `4b53363`。

## 旧十项基线

以下十项保持 `4b53363` 代码，不纳入新40项计数：`blocks_ranking_rgb`, `blocks_ranking_size`, `place_bread_basket`, `place_bread_skillet`, `place_burger_fries`, `place_can_basket`, `place_cans_plasticbox`, `place_dual_shoes`, `stack_blocks_two`, `stack_bowls_two`。十个适配器文件与基线一致。

## 新40项进度

- 已达标并保留代码与完整结果：27/40。
- 已测未达标：4/40。
- 未测：9/40。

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

以上每项均核对了 `.complete`、`summary.json` 和完整的 100 条 seed 0–99；成功数来自 `plan` 字段。

## 尚未达标

| 任务 | 最近完整 plan 成功数 | 最近完整结果 |
|---|---:|---|
| `place_shoe` | 1/100 | `outputs/left50/centered-v1-retry20/place_shoe/` |
| `rotate_qrcode` | 0/100 | `outputs/left50/centered-v1-retry19/rotate_qrcode/` |
| `stack_bowls_three` | 0/100 | `outputs/left50/centered-v1-retry20/stack_bowls_three/` |
| `put_object_cabinet` | 0/100 | `outputs/left50/centered-v1-retry20/put_object_cabinet/` |

## 未测任务

`lift_pot`, `grab_roller`, `pick_diverse_bottles`, `pick_dual_bottles`, `dump_bin_bigbin`, `handover_block`, `handover_mic`, `put_bottles_dustbin`, `scan_object`

清理后，这13项的新增候选实现和未通过/未测输出已移除；四项失败任务回到基线代码，九项候选入口与配置已移除。后续只需从基线重新实现这13项并测试。

## 清理记录

RoboTwin `emix` 分支提交 `3b2ebac` 保留已达标任务代码，移除九项未测候选代码并恢复四项失败任务实现。实验 runner 不再硬编码任务总数为50。输出目录只保留27项新任务的通过结果；旧十项输出未改。retry21/retry22临时脚本和输出目录已清理。

此前 retry21 没有四项完整结果。远端常用路径中未找到 tmux 可执行文件，因此无法确认或终止原 tmux 会话；其运行状态未知。retry21 结果未计入进度，也未保留。
