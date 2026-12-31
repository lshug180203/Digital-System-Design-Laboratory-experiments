# FSM, Datapath & Memory Functional Coverage Report (Lab 3)

| Experiment / Module | Coverage Domain | Target States / Transitions | Achieved Coverage | Verification Testbench |
|---|---|---:|---:|---|
| **Exp 1:** `key_pulse`, `lab3_ex1` | Async mid-cycle press, 2-FF sync, 1-clock falling-edge pulse vs level count, clear | All 5 manual steps | **100%** | `tb_key_pulse`, `tb_lab3_ex1` |
| **Exp 2:** `seq1011_moore`, `seq1011_mealy`, `seq1011_moore_vhd` | 5 Moore states (10 arcs) + 4 Mealy states (8 arcs) + 256-bit random stream + VHDL mixed | 5/5 Moore, 4/4 Mealy, 18/18 arcs | **100% (18/18 arcs)** | `tb_seq1011`, `tb_seq1011_moore_vhd`, `tb_lab3_ex2`, `tb_lab3_ex2_vhd` |
| **Exp 3:** `tl_fsm`, `tl_timer`, `lab3_ex3` | 6 Moore phases (22-tick cycle), mutual-exclusion monitor, pedestrian `t>2` shorten & `t<=2` hold | 6/6 states, all phase & ped paths | **100% (6/6 states)** | `tb_tl_unit`, `tb_lab3_ex3` |
| **Exp 4:** `msg_rom`, `scroller`, `lab3_ex4` | 1-clock sync ROM latency, all 28 message addresses (`HELLO dSd LAb3 - 00022082   `), pause, wrap | 28/28 ROM words | **100% (28/28 words)** | `tb_rom_scroller`, `tb_lab3_ex4` |
| **Exp 5:** `ram16x8`, `recorder`, `lab3_ex5` | M9K read-first old-data proof, 3-state FSM (`REC, WRITE, PLAY`), full 16/16 capacity, empty-play guard | 3/3 states, 16/16 RAM words | **100% (3/3 & 16/16)** | `tb_ram_recorder`, `tb_lab3_ex5` |
| **Bonus:** `sw_debounce`, `combo_lock`, `lab3_bonus_lock` | Contact-chatter rejection, 5-state lock FSM (`ENTRY, CHECK, OPEN, PROG, ALARM`), reprogram, 3-strike lockout | 5/5 states + bounce filter | **100% (5/5 states)** | `tb_lab3_bonus` |
