# Complete Regression Verification Summary (Lab 2)

**Primary Simulator:** Questa Intel Starter FPGA Edition-64 `vsim` 2024.3 (`2024.09 Sep 10 2024`)  
**Secondary Reference Simulator:** Icarus Verilog 12.0 (`iverilog -g2005 -Wall` + `vvp`)  
**Result:** **13 / 13 PASS** in QuestaSim 2024.3 (Verilog + VHDL + Mixed-Language) and **11 / 11 PASS** in Icarus Verilog 12.0 (`0` errors, `0` warnings).

| # | Exp | Testbench | DUT | QuestaSim 2024.3 | Icarus Verilog 12.0 | Status |
|---:|---|---|---|---|---|---|
| 1 | 1 | `tb_hex7seg` | `hex7seg` | `16 exhaustive digits, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 2 | 2 | `tb_alu4` | `alu4` | `2060 tests (12 manual + 2048 exhaustive), 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 3 | 3 | `tb_storage` | `d_latch`, `dff_async/sync`, `reg_en` | `0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 4 | 4 | `tb_tick_bcd` | `tick_gen #(4)`, `bcd_counter` | `60-second wrap + 1-clock carry pulse, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 5 | 5 | `tb_shift_lfsr` | `knight_rider`, `lfsr8` | `255-state LFSR & one-hot KR, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 6 | 6 | `tb_bcd_counter_vhd` | `bcd_counter_vhd` (VHDL-2008) | `bcd_counter_vhd: 0 errors -> PASS` | N/A (VHDL entity) | **PASS** |
| 7 | 1 | `tb_lab2_ex1` | `lab2_ex1` (`ID=2082`) | `Student ID 2082 + steps 1-5, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 8 | 2 | `tb_lab2_ex2` | `lab2_ex2` | `all 12 DE2-115 board ALU rows, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 9 | 3 | `tb_lab2_ex3` | `lab2_ex3` | `Steps 1-9 verified, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 10 | 4 | `tb_lab2_ex4` | `lab2_ex4` (`ID=2082`) | `MM:SS + 59:59->00:00 wrap + ID 2082, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 11 | 5 | `tb_lab2_ex5` | `lab2_ex5` | `Knight Rider & LFSR wrapper, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
| 12 | 6 | `tb_lab2_ex6` | `lab2_ex6` + 4× `bcd_counter_vhd` | `Verilog top + 4x VHDL counters, 0 errors -> PASS` | N/A (Mixed HDL) | **PASS** |
| 13 | Bonus | `tb_lab2_bonus` | `lab2_bonus_countdown` | `Countdown borrow, alarm flash, PWM verified, 0 errors -> PASS` | `0 errors -> PASS` | **PASS** |
