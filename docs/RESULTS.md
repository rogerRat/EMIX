# RoboTwin 单左臂新40项结果

验收：固定 seed 0–99，按 `seeds.jsonl` 的 `plan` 字段计成功，至少 10/100 达标。旧十项保持 `4b53363` 基线并默认计达标。

新40项：27项达标，4项已测未达标，9项未测。四项失败和九项未测候选实现及非通过输出已清理；27项通过代码和完整 seed 结果保留。

## 达标（27项）

| 任务 | plan 成功数 | 结果目录 |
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

## 已测未达标（4项）

| 任务 | plan 成功数 | 最近完整结果目录 |
|---|---:|---|
| `place_shoe` | 1/100 | `outputs/left50/centered-v1-retry20/place_shoe/` |
| `rotate_qrcode` | 0/100 | `outputs/left50/centered-v1-retry19/rotate_qrcode/` |
| `stack_bowls_three` | 0/100 | `outputs/left50/centered-v1-retry20/stack_bowls_three/` |
| `put_object_cabinet` | 0/100 | `outputs/left50/centered-v1-retry20/put_object_cabinet/` |

## 未测（9项）

`lift_pot`, `grab_roller`, `pick_diverse_bottles`, `pick_dual_bottles`, `dump_bin_bigbin`, `handover_block`, `handover_mic`, `put_bottles_dustbin`, `scan_object`

## 保护基线（10项）

`blocks_ranking_rgb`, `blocks_ranking_size`, `place_bread_basket`, `place_bread_skillet`, `place_burger_fries`, `place_can_basket`, `place_cans_plasticbox`, `place_dual_shoes`, `stack_blocks_two`, `stack_bowls_two`
