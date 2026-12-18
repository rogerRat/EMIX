# Left50 规划失败诊断字段

- 检查时间：2026-12-19 00:18 CST
- 代号：left50/centered-v1
- 状态：已加入代码；待后续 retry seed 实测。
- 远端：BAAI-desktop，`/home/user/Projects/EMIX`，分支 `dev/ev-dg`。

## 修改

在 `scripts/exp/left50/pilot.py` 中追踪每个 seed 首次使 `plan_success` 变为 false 的动作组，记录 arm tag 与动作摘要到 `failure_action`。该字段只提供定位信息，不参与 planning success、原谓词、右臂静止或视角质量判断。历史 seed 记录不补造该字段。

## 验证与待办

- `python3 -m py_compile scripts/exp/left50/pilot.py`：通过。
- `git diff --check`：通过。
- 使用该字段分析低于 10/100 的任务，针对初始化范围或动作编排作有证据的调整，再运行固定 seed 0–99。
