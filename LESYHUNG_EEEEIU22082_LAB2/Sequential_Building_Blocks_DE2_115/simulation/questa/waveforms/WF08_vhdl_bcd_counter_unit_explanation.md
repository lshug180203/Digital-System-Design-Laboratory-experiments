# WF08 — Pure VHDL BCD Counter Unit Verification (`bcd_counter_vhd`)
- **Testbench / WLF:** `tb_bcd_counter_vhd.wlf` (Experiment 6 VHDL Unit)
- **Screenshot:** `../screenshots/WF08_vhdl_bcd_counter_unit.png`
- **Verification Proof:** Compiled with QuestaSim `vcom -2008`: verifies `cnt` counting `0..9`, `co='1'` at `96 ns` (`cnt=9, en='1'`), `co` dropping immediately to `'0'` at `98 ns` when `en='0'`, wrap-around to `0000` (`106 ns`), and synchronous `clr='1'` reset (`146 ns`).
