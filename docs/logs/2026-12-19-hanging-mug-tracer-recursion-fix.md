# Hanging Mug 诊断包装器递归修复

- 检查时间：2026-12-19 06:14 CST
- 代号：left50/centered-v1，`hanging_mug` retry20
- 状态：seed 0 保留；从 seed 1 恢复重测，100 seeds 和六视角尚未完成。
- 远端：BAAI-desktop，`/home/user/Projects/EMIX`，分支 `dev/ev-dg`。

## 异常与实测

retry20 首次启动时，pilot 在任务实例上替换 `task.move` 以记录首个失败动作。相同 task 实例跨 seed 复用，seed 1 再次读取到上一轮 tracer，最终触发 `RecursionError: maximum recursion depth exceeded`。日志显示 seed 0 已完成并写入 1/100；未生成完整 summary 或六视角发布标记。不能将此批当作 100-seed 结果。

## 修复与恢复

`pilot.py` 现在从 `type(task).move` 取得未包装类方法，并在每个 seed 的 `finally` 清除实例级 tracer。此修改只影响诊断钩子，不改规划、任务判据或相机。retry20 从已保存的 seed 0 继续，不重复计数；新 run 会从 seed 1 继续至 99，再生成 summary 和六视角。

## 验证

- `python3 -m py_compile scripts/exp/left50/pilot.py`：通过。
- `git diff --check`：通过。
- 恢复后需观察完整 runner 结束和 `.complete`/`.published` 文件，再将结果计入验收。
