# left50/centered-v1-retry17 结果

批次已于 2026-12-18 05:12:56 CST 提交到 detached 串行队列；本记录不读取启动后的 seed 结果。

| 任务 | 种子 | 完整成功 | 规划成功 | 源判据成功 | 右臂静止 | 输出路径 |
|---|---|---:|---:|---:|---:|---|
| `put_object_cabinet` | 0–99 | 0/100 | 1/100 | 0/100 | 92/100 | `outputs/left50/centered-v1-retry17/put_object_cabinet/` |

结果只在程序写出 `summary.json` 后登记。达标线为完整成功至少 10/100；没有 seed 记录时不填写预期结果。

## 2026-12-20 规划口径复核

启动前的“暂无指标”记录已由落盘 seed 与视角文件复核。当前主指标只取 seeds.jsonl 的 plan 字段；源判据和右臂静止独立报告。旧 summary.json 的 success/passed 保留旧复合口径，未改写。

| 任务 | 规划 | 源判据 | 右臂静止 | 视角文件 | 视角质量 | 输出 |
|---|---:|---:|---:|---:|---:|---|
| place_object_basket | 0/100 | 0/100 | 93/100 | 6 张 | 5/6 | outputs/left50/centered-v1-retry17/place_object_basket/ |
| put_object_cabinet | 1/100 | 0/100 | 92/100 | 6 张 | 5/6 | outputs/left50/centered-v1-retry17/put_object_cabinet/ |


## 2026-12-20 追加任务与最终复核

| 任务 | seed | 规划成功 | 源判据 | 右臂静止 | 六视角/质量 | 输出 |
|---|---|---:|---:|---:|---:|---|
| place_object_basket | 0–99 | 0/100 | 0/100 | 93/100 | 6 张 / 5/6 | outputs/left50/centered-v1-retry17/place_object_basket/ |
| put_object_cabinet | 0–99 | 1/100 | 0/100 | 92/100 | 6 张 / 5/6 | outputs/left50/centered-v1-retry17/put_object_cabinet/ |

Basket 首次失败在 move_index 1 有 31 次、move_index 2 有 62 次；93 个 fallback 的首个末端目标高度为 1.17619–1.20259 m，均失败。图像质量独立记录，不改变规划成功数；六个 PNG 与 views/summary.json 均已核实。
