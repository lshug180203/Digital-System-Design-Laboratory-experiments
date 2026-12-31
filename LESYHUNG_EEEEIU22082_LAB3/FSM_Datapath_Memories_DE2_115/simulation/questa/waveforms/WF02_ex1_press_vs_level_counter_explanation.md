# WF02 — Experiment 1 DE2-115 Press Counter vs. Level Counter (`lab3_ex1`)
- **Testbench / WLF:** `tb_lab3_ex1.wlf` (Experiment 1 Board Top-Level)
- **Screenshot:** `../screenshots/WF02_ex1_press_vs_level_counter.png`
- **Verification Proof:** Across 5 presses of varying hold lengths (`4, 8, 3, 10, 6` clocks), `presses` increments cleanly `0 -> 1 -> 2 -> 3 -> 4 -> 5` on `p_count` while `level_cnt` counts every clock `held=1` up to `31` (`1295 ns`), then both reset synchronously to `0` on `p_clear` (`1455 ns`).
