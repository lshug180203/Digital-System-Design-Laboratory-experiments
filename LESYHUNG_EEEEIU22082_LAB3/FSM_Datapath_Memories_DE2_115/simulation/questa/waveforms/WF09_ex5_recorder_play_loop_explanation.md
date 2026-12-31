# WF09 — RAM Pattern Recorder & Player System (`lab3_ex5`)
- **Testbench / WLF:** `tb_lab3_ex5.wlf` (Experiment 5 Board Top-Level, `50–2450 ns`)
- **Screenshot:** `../screenshots/WF09_ex5_recorder_play_loop.png`
- **Verification Proof:** Reproduces Manual Figure 13: three `store` pulses enter 1-clock `WRITE` (`st=1, we=1`, first at `150–170 ns`, cursor `160 ns`) to record `3C, A5, 81` (`len=3` at `730 ns`); flipping `SW[17]=1` enters `PLAY` (`st=2`), cycling `addr = 0 -> 1 -> 2 -> 0` on `tick` and driving `3C -> A5 (1150 ns) -> 81 (1470 ns) -> 3C (wrap at 1720 ns)` onto `q` and `LEDR[7:0]`.
