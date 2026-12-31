# FSM, Controller-Datapath & Synchronous Memory Architecture (Lab 3)

## 1. Architectural Overview
Lab 3 elevates the single-clock building blocks of Lab 2 into complete controller-datapath systems and synchronous embedded memories on the **Terasic DE2-115** (`Cyclone IV E EP4CE115F29C7`, `CLOCK_50` = 50 MHz). All sequential logic operates on `CLOCK_50` with asynchronous active-low reset (`rst_n = KEY[3]`), metastability-hardened input conditioning (`key_pulse` / `sw_debounce`), three-block FSM partitioning, and M9K-compatible synchronous read/write memory templates.

## 2. Subsystem Catalog (Experiments 1–5 + Bonus)
1. **Exp 1 (`key_pulse`, `lab3_ex1`):** 2-FF metastability synchronizer (`s1, s2`) plus previous-state register (`s3`) generating a 1-clock falling-edge pulse (`pulse = s3 & ~s2`), contrasting exact press counting (`HEX1..0`) against multi-million-cycle raw level counting (`HEX7..4`).
2. **Exp 2 (`seq1011_moore`, `seq1011_mealy`, `seq1011_moore_vhd`, `lab3_ex2`, `lab3_ex2_vhd_top`):** Side-by-side overlapping `"1011"` sequence detectors contrasting 5-state Moore post-edge output against 4-state Mealy pre-edge combinational output, plus a drop-in enumerated-state VHDL-2008 Moore implementation.
3. **Exp 3 (`tl_fsm`, `tl_timer`, `lab3_ex3`):** Canonical controller + datapath decomposition: a 6-state Moore controller (`NS_G, NS_Y, ALL_R1, EW_G, EW_Y, ALL_R2`) steers a 4-bit down-counting phase timer via `{load, load_val, dec}`, reading back `{t, last}` and shortening active green phases (`t > 2 -> 2 s`) upon pedestrian requests.
4. **Exp 4 (`msg_rom`, `scroller`, `lab3_ex4`):** Synchronous `32 × 7` case-ROM storing `"HELLO dSd LAb3 - 00022082   "` (`EEEEIU22082`), feeding a 56-bit 8-character scrolling shift register across `HEX7..HEX0` at 1/2/4/8 chars/s.
5. **Exp 5 (`ram16x8`, `recorder`, `lab3_ex5`):** Synchronous single-port `16 × 8` read-first M9K RAM controlled by a 3-state (`REC, WRITE, PLAY`) FSM with address/length registers, full-capacity (`len = 16`) protection, and priority `clear`.
6. **Bonus Extension (`sw_debounce`, `combo_lock`, `lab3_bonus_lock`):** 10 ms slide-switch stability debouncer feeding a 5-state programmable 4-digit digital combination lock (`INIT_CODE = 16'h2082`) with synchronous code RAM and 3-strike alarm lockout.
