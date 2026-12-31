# QuestaSim 2024.3 Simulation & Waveform Analysis (Lab 3)

All 10 waveforms below were generated natively by **Questa Intel Starter FPGA Edition-64 `vsim` 2024.3**, archived as `.wlf` databases, `.do` scripts, and `*_explanation.md` files in `simulation/questa/waveforms/`, and captured as genuine GUI screenshots in `simulation/questa/screenshots/`.

| ID | Exp | Screenshot | WLF / Testbench | Key Verified Behavior & Cursor Checkpoints |
|---|---|---|---|---|
| **WF01** | 1 | `WF01_key_pulse_synchronizer.png` | `tb_key_pulse.wlf` | Mid-cycle async press (`38 ns`), 2-FF sync `s1->s2`, 1-clock `pulse` (`75, 395 ns`) |
| **WF02** | 1 | `WF02_ex1_press_vs_level_counter.png` | `tb_lab3_ex1.wlf` | 5 presses (`presses=5`) vs 31 held clocks (`level_cnt=31` at `1295 ns`), `KEY0` clear (`1455 ns`) |
| **WF03** | 2 | `WF03_seq1011_moore_vs_mealy.png` | `tb_seq1011.wlf` | Pre-edge Mealy `z=1` (`74 ns`) vs post-edge Moore `S4 z=1` (`78, 138, 218 ns`) across `10110111011` |
| **WF04** | 2 | `WF04_vhdl_moore_and_mixed_ex2.png` | `tb_lab3_ex2_vhd.wlf` | Mixed Verilog `lab3_ex2_vhd_top` + VHDL `seq1011_moore_vhd`: 3 overlapping hits & `history=10111011` |
| **WF05** | 3 | `WF05_traffic_light_full_cycle.png` | `tb_tl_unit.wlf` | Full 22-tick 6-phase cycle (`NS_G=8, NS_Y=2, ALL_R1=1, EW_G=8, EW_Y=2, ALL_R2=1`), mutual exclusion |
| **WF06** | 3 | `WF06_traffic_light_pedestrian.png` | `tb_tl_unit.wlf` | Pedestrian press at `t=7` (`945 ns`) reloads `T_SHORT=2` (`985 ns`) & clears `req` on yellow (`1065 ns`) |
| **WF07** | 4 | `WF07_rom_scroller_hello_id.png` | `tb_lab3_ex4.wlf` | Sync ROM scrolling `HELLO` (`890 ns`, cursor `950 ns`), pause (`1200 ns`), Student ID `00022082` (`4570 ns`, cursor `4630 ns`), wrap (`5050 ns`) |
| **WF08** | 5 | `WF08_ram16x8_read_first.png` | `tb_ram_recorder.wlf` | M9K read-first proof: writing `A5` over `3C` outputs old `3C` (`26 ns`), then new `A5` (`36 ns`) |
| **WF09** | 5 | `WF09_ex5_recorder_play_loop.png` | `tb_lab3_ex5.wlf` | 1-clock `WRITE` (`160 ns`) storing `3C, A5, 81` (`730 ns`), followed by looping `PLAY` (`3C->A5->81->3C`, wrap `1720 ns`) |
| **WF10** | Bonus | `WF10_bonus_debounce_combo_lock.png` | `tb_lab3_bonus.wlf` | `SW[16]` bounce rejected (`320 ns`), `sw_enter` (`610 ns`), `2082` unlock (`1950 ns`), `5A3C` unlock (`4430 ns`), 3-strike alarm (`7030 ns`) |
