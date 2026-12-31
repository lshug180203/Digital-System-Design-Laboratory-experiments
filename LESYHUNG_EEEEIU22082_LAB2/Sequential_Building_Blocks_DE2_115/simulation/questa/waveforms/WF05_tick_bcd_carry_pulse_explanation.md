# WF05 — Clock-Enable Tick & Single-Clock BCD Carry Pulse (`tick_gen`, `bcd_counter`)
- **Testbench / WLF:** `tb_tick_bcd.wlf` (Experiment 4, zoomed `340–450 ns`)
- **Screenshot:** `../screenshots/WF05_tick_bcd_carry_pulse.png`
- **Verification Proof:** Reproduces Manual Figure 5: `tick` pulses high for 1 clock every 4 cycles; while `s0 = 9` (`375–405 ns`), `co0` stays `0` during the 3 clocks where `tick = 0` (`385 ns`) and pulses `1` for **strictly one clock** at `405 ns` when `tick = 1`, advancing `09 -> 10` cleanly at `415 ns`.
