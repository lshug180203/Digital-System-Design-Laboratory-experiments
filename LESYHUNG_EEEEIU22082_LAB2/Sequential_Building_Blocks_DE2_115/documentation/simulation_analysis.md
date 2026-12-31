# QuestaSim 2024.3 Simulation & Waveform Analysis (Lab 2)

All 10 waveforms below were generated natively by **Questa Intel Starter FPGA Edition-64 `vsim` 2024.3**, archived as `.wlf` databases, `.do` scripts, and `*_explanation.md` files in `simulation/questa/waveforms/`, and captured as genuine GUI screenshots in `simulation/questa/screenshots/`.

| ID | Exp | Screenshot | WLF / Testbench | Key Verified Behavior & Cursor Checkpoints |
|---|---|---|---|---|
| **WF01** | 1 | `WF01_hex7seg_truth_table.png` | `tb_hex7seg.wlf` | Exhaustive 16-digit `0..F` active-low patterns; cursors on Pre-Lab digits `2, 7, b, E` |
| **WF02** | 1 | `WF02_ex1_de2_115_display.png` | `tb_lab2_ex1.wlf` | `HEX7..4 = 2082` (`EEEEIU22082`), `HEX3..0` showing `ABCD` (`25 ns`), `0F96` (`35 ns`), `SW[17]=1` blank (`45 ns`) |
| **WF03** | 2 | `WF03_alu4_operations_flags.png` | `tb_alu4.wlf` | All 8 ALU ops & `{N,V,C,Z}` flags; signed overflow `7+1=8` (`7 ns`), `9+8=1` (`12 ns`), `8-1=7` (`27 ns`) |
| **WF04** | 3 | `WF04_storage_latch_vs_ff.png` | `tb_storage.wlf` | `d_latch` transparency (`20 ns`) vs posedge DFF load (`43 ns`) vs mid-cycle async reset (`51 ns`) & clocked sync reset (`60 ns`) |
| **WF05** | 4 | `WF05_tick_bcd_carry_pulse.png` | `tb_tick_bcd.wlf` | `tick_gen #(4)` & 1-clock carry pulse `co0=1` at `405 ns` advancing `09 -> 10` at `415 ns` |
| **WF06** | 4 | `WF06_stopwatch_mmss_wrap.png` | `tb_lab2_ex4.wlf` | Full 4-digit `59:59 -> 00:00` rollover (`c0=c1=c2=c3=1` at `367,525 ns`, wrap to `00:00` at `367,535 ns`) |
| **WF07** | 5 | `WF07_knight_rider_and_lfsr.png` | `tb_shift_lfsr.wlf` | LFSR sequence `01..E2`, 6-bit & 18-bit Knight Rider bounces (`65, 115 ns`), zero-seed guard (`125 ns`), `0xB8` seed (`135 ns`) |
| **WF08** | 6 | `WF08_vhdl_bcd_counter_unit.png` | `tb_bcd_counter_vhd.wlf` | Pure VHDL-2008 `bcd_counter_vhd` count `0..9 -> 0`, `en`-gated `co`, and sync clear |
| **WF09** | 6 | `WF09_ex6_mixed_verilog_vhdl.png` | `tb_lab2_ex6.wlf` | Mixed Verilog `lab2_ex6` + 4× VHDL `bcd_counter_vhd`: `00:59 -> 01:00` (`6015 ns`), stop, clear |
| **WF10** | Bonus | `WF10_bonus_countdown_pwm.png` | `tb_lab2_bonus.wlf` | Load `01:02` (`2585 ns`), borrow `01:00 -> 00:59` (`2885 ns`), `00:00` alarm (`8785 ns`), flash toggle (`10,085 ns`) & PWM |
