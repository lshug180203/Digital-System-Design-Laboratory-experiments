# WF03 — Overlapping `"1011"` Moore vs. Mealy FSM Timing (`seq1011_moore`, `seq1011_mealy`)
- **Testbench / WLF:** `tb_seq1011.wlf` (Experiment 2, first 240 ns showing the 11-bit manual stream)
- **Screenshot:** `../screenshots/WF03_seq1011_moore_vs_mealy.png`
- **Verification Proof:** Directly reproduces Manual Figure 6 across `1-0-1-1-0-1-1-1-0-1-1`: at `74 ns` (before the 4th bit's enabling edge), `st_mealy=3` and `x=1` assert `z_mealy=1` immediately, whereas `z_moore=1` asserts *after* the rising edge enters `st_moore=4` (`78 ns`), repeating identically on overlapping bit 7 (`138 ns`) and bit 11 (`218 ns`).
