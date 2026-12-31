# Complete Regression Verification Summary (Lab 3)

**Primary Simulator:** Questa Intel Starter FPGA Edition-64 `vsim` 2024.3 (`2024.09 Sep 10 2024`)  
**Secondary Reference Simulator:** Icarus Verilog 12.0 (`iverilog -g2005 -Wall` + `vvp`)  
**Result:** **13 / 13 PASS** in QuestaSim 2024.3 (Verilog + VHDL + Mixed-Language) and **11 / 11 PASS** in Icarus Verilog 12.0 (`0` errors, `0` warnings).

| # | Exp | Testbench | DUT | QuestaSim 2024.3 | Icarus Verilog 12.0 | Status |
|---:|---|---|---|---|---|---|
| 1 | 1 | `tb_key_pulse` | `key_pulse` | `2-FF sync & 1-clock pulse verified, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 2 | 2 | `tb_seq1011` | `seq1011_moore`, `seq1011_mealy` | `11-bit manual + 256-bit random verified, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 3 | 2 | `tb_seq1011_moore_vhd` | `seq1011_moore_vhd` (VHDL-2008) | `11-bit overlapping pattern verified, 0 errors -> PASS` | N/A (VHDL entity) | **PASS** |
| 4 | 3 | `tb_tl_unit` | `tl_fsm`, `tl_timer` | `22-tick cycle, lamp safety, ped edges, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 5 | 4 | `tb_rom_scroller` | `msg_rom`, `scroller` | `sync ROM + ID 00022082 + 28-char wrap, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 6 | 5 | `tb_ram_recorder` | `ram16x8` | `16x8 M9K read-first semantics verified, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 7 | 1 | `tb_lab3_ex1` | `lab3_ex1` | `5 presses vs 31 held clocks & clear, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 8 | 2 | `tb_lab3_ex2` | `lab3_ex2` | `11-bit sequence, 3 hits, hist=10111011, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 9 | 2 | `tb_lab3_ex2_vhd` | `lab3_ex2_vhd_top` + VHDL Moore | `Mixed Verilog + VHDL Moore 1011, 0 errors -> PASS` | N/A (Mixed HDL) | **PASS** |
| 10 | 3 | `tb_lab3_ex3` | `lab3_ex3` | `6 phases, lamp safety, ped shortening, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 11 | 4 | `tb_lab3_ex4` | `lab3_ex4` (`ID=00022082`) | `HELLO + ID 00022082 + pause + wrap, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 12 | 5 | `tb_lab3_ex5` | `lab3_ex5` | `record, loop playback, full=16, empty guard, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 13 | Bonus | `tb_lab3_bonus` | `lab3_bonus_lock` | `debouncer, 2082 unlock, reprogram, 3-strike alarm, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
