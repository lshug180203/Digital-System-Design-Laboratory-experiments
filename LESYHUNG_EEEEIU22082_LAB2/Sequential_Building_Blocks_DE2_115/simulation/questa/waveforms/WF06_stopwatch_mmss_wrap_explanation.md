# WF06 — MM:SS Stopwatch Full `59:59 -> 00:00` Rollover (`lab2_ex4`)
- **Testbench / WLF:** `tb_lab2_ex4.wlf` (Experiment 4 Board Top-Level, zoomed `367,380–367,536 ns`)
- **Screenshot:** `../screenshots/WF06_stopwatch_mmss_wrap.png`
- **Verification Proof:** Captures the exact rollover of all four cascaded BCD stages (`59:58 -> 59:59 -> 00:00`): `59:59` begins at `367,435 ns`; at `367,525 ns`, `m1=5, m0=9, s1=5, s0=9` and `tick=1` ripple `c0=c1=c2=c3=1` simultaneously for one clock period, wrapping cleanly to `00:00` while toggling `blink` (`1 -> 0`) on the `367,535 ns` rising edge.
