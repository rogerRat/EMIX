# place_object_basket retry17 恢复位姿修复

- 检查时间：2026-12-20 14:47 CST
- retry16 measured: planning 0/100; source predicate 0/100; right-arm stationary 93/100; six view files 6/6; pixel quality 5/6.
- Failure trace: first failures at move 2/place (62 seeds), move 1/lift (31), and 7 pre-grasp assertion errors. All 93 source recovery cases failed again at move 3.
- Diagnosis: recovery passed a basket/object target pose directly as an end-effector target. Failure target ranges: x [-0.1894, 0.00282], y [-0.21548, -0.00552], z [0.99199, 1.04357].
- Fix: transform both recovery object targets to end-effector poses with `get_place_pose` using the current grasp transform. RoboTwin `emix` commit `23bcc54` was pushed.
- Preserve: left-arm sequence, object layout, source `check_success`, fixed cameras, seeds 0–99. Planning acceptance threshold remains 10/100.
- Output: `outputs/left50/centered-v1-retry17/place_object_basket/`.
- Log: `logs/left50-place-object-basket-retry17.log`.
- Started: 2026-12-20 15:12:07 CST in tmux `left50-basket17`; pilot loaded the 41-task registry and 100-seed settings. No retry17 measurements at launch.
- Partial checkpoint: 2026-12-20 15:14:45 CST, 60/100 seeds recorded, 0 planning successes. Event totals across those rows: move1=16, move2=38, move3=54. Events can repeat within a seed; this is not a final acceptance result. No follow-up progress query was run.
