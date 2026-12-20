
## 2026-12-15

left50/contact-v1 | 单臂接触任务 | 准备中，无指标 | docs/exp/left50/contact-v1/results.md

left50/centered-v1 | 桌面规划 | 当前主表口径：41 项各 100 seed 和六视角，36/41 项规划成功数达到 10/100；9 项原判据限制单列 | outputs/left50/centered-v1/；docs/exp/left50/centered-v1/results.md
left50/centered-v1-retry2 | Hanging Mug | 已完成，0/100未达标；规划 0/100，源判据 0/100，右臂静止 100/100 | outputs/left50/centered-v1-retry2/hanging_mug/；docs/exp/left50/centered-v1-retry2/results.md

left50/centered-v1-retry3 | Move Stapler Pad | 已完成，0/100未达标；规划 0/100，源判据 0/100，右臂静止 80/100 | outputs/left50/centered-v1-retry3/move_stapler_pad/；docs/exp/left50/centered-v1-retry3/results.md

left50/centered-v1-retry4 | Place Fan | 已完成，1/100未达标；规划 1/100，源判据 1/100，右臂静止 64/100 | outputs/left50/centered-v1-retry4/place_fan/；docs/exp/left50/centered-v1-retry4/results.md
left50/centered-v1-retry5 | Place Object Basket | 已完成，0/100未达标；规划 0/100，源判据 0/100，右臂静止 89/100 | outputs/left50/centered-v1-retry5/place_object_basket/；docs/exp/left50/centered-v1-retry5/results.md
left50/centered-v1-retry6 | Place Shoe | 已完成，0/100未达标；规划 0/100，源判据 0/100，右臂静止 70/100 | outputs/left50/centered-v1-retry6/place_shoe/；docs/exp/left50/centered-v1-retry6/results.md
left50/centered-v1-retry7 | Press Stapler | 已完成，4/100未达标；规划 4/100，源判据 4/100，右臂静止 4/100 | outputs/left50/centered-v1-retry7/press_stapler/；docs/exp/left50/centered-v1-retry7/results.md
left50/centered-v1-retry8 | Put Object Cabinet | 已完成，0/100未达标；规划 0/100，源判据 0/100，右臂静止 0/100 | outputs/left50/centered-v1-retry8/put_object_cabinet/；docs/exp/left50/centered-v1-retry8/results.md
left50/centered-v1-retry9 | Rotate QR Code | 已完成，0/100未达标；规划 0/100，源判据 0/100，右臂静止 94/100 | outputs/left50/centered-v1-retry9/rotate_qrcode/；docs/exp/left50/centered-v1-retry9/results.md
left50/centered-v1-retry10 | Stack Bowls Three | 已完成，0/100未达标；规划 0/100，源判据 0/100，右臂静止 100/100 | outputs/left50/centered-v1-retry10/stack_bowls_three/；docs/exp/left50/centered-v1-retry10/results.md


## 2026-12-20 低成功率任务 planner retry21

left50/diagnostic-retry21 | Place Shoe、Rotate QR Code、Stack Bowls Three、Put Object Cabinet | 修正 launcher Conda 路径后于 2026-12-20 22:53:24 CST 重新提交；固定 seed 0–99、门槛 >=0.1；提交后不轮询，等待完整结果发布 | outputs/left50/centered-v1-retry21/；docs/exp/left50/diagnostic-retry21/results.md

left50/diagnostic-retry22 | 九项未测候选；retry21失败项待追加 | 已准备、未启动；固定 seed 0–99、SR门槛>=0.1；等待 retry21 完整发布并更新任务清单 | outputs/left50/centered-v1-retry22/；docs/exp/left50/diagnostic-retry22/exp.md

## 2026-12-18 九项未达标任务迭代 2

left50/centered-v1-retry11 | Hanging Mug | 已完成；规划 0/100、源判据 0/100、右臂静止 100/100、视角质量 5/6 | outputs/left50/centered-v1-retry11/hanging_mug/；docs/exp/left50/centered-v1-retry11/results.md
left50/centered-v1-retry12 | Move Stapler Pad | 已完成；规划 0/100、源判据 0/100、右臂静止 90/100、视角质量 5/6 | outputs/left50/centered-v1-retry12/move_stapler_pad/；docs/exp/left50/centered-v1-retry12/results.md
left50/centered-v1-retry13 | Move Stapler Pad、Place Fan | 已完成；规划 0/100、1/100，源判据 0/100、1/100，右臂静止 90/100、52/100；视角质量各 5/6 | outputs/left50/centered-v1-retry13/；对应 results.md
left50/centered-v1-retry14 | Move Stapler Pad、Place Fan、Place Object Basket | 已完成；规划 37/100、1/100、0/100，源判据 37/100、1/100、0/100，右臂静止 90/100、52/100、93/100；视角质量各 5/6 | outputs/left50/centered-v1-retry14/；对应 results.md
left50/centered-v1-retry15 | Place Fan、Place Object Basket、Place Shoe | 已完成；规划 26/100、0/100、1/100，源判据 19/100、0/100、0/100，右臂静止 86/100、93/100、84/100；视角质量各 5/6 | outputs/left50/centered-v1-retry15/；对应 results.md
left50/centered-v1-retry16 | Place Object Basket、Press Stapler | 已完成；规划 0/100、29/100，源判据 0/100、29/100，右臂静止 93/100、30/100；视角质量各 5/6 | outputs/left50/centered-v1-retry16/；对应 results.md
left50/centered-v1-retry17 | Place Object Basket、Put Object Cabinet | 已完成；规划 0/100、1/100，源判据均 0/100，右臂静止 93/100、92/100；视角质量各 5/6 | outputs/left50/centered-v1-retry17/；docs/exp/left50/centered-v1-retry17/results.md
left50/centered-v1-retry18 | Rotate QR Code | 已完成；规划 0/100、源判据 0/100、右臂静止 100/100、视角质量 5/6 | outputs/left50/centered-v1-retry18/rotate_qrcode/；docs/exp/left50/centered-v1-retry18/results.md
left50/centered-v1-retry19 | Stack Bowls Three | 已完成；规划 0/100、源判据 0/100、右臂静止 99/100、视角质量 5/6 | outputs/left50/centered-v1-retry19/stack_bowls_three/；docs/exp/left50/centered-v1-retry19/results.md

left50/diagnostic-retries-19-20 | Basket、Shoe、Cabinet、QR Code、Stack Bowls Three | 已完成；规划 10/100、1/100、0/100、0/100、0/100；原判据均 0/100；右臂静止分别 67/100、84/100、未测得、100/100、100/100；视角质量均 5/6 | outputs/left50/centered-v1-retry20/ 与 centered-v1-retry19/；docs/exp/left50/diagnostic-retries-19-20/results.md
