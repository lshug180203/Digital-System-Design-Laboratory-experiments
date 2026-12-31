# Functional Coverage Report (Lab 2)

| Experiment / Module | Coverage Domain | Target Space | Achieved Coverage | Verification Testbench |
|---|---|---:|---:|---|
| **Exp 1:** `hex7seg` + `lab2_ex1` | All 4-bit hex digits `0x0..0xF` + `SW[17]` blanking + `STUDENT_ID=2082` | 16 digits + blanking | **100% (16/16 + blank)** | `tb_hex7seg`, `tb_lab2_ex1` |
| **Exp 2:** `alu4` + `lab2_ex2` | 8 opcodes × 16 `A` × 16 `B` exhaustive input space + `{N,V,C,Z}` flags | 2,048 vectors + 12 manual rows | **100% (2,048/2,048)** | `tb_alu4`, `tb_lab2_ex2` |
| **Exp 3:** `d_latch`, `dff_async`, `dff_sync`, `reg_en` | Latch transparent/hold, mid-cycle async reset vs clocked sync reset, load enable | All 9 manual steps | **100% (9/9 steps)** | `tb_storage`, `tb_lab2_ex3` |
| **Exp 4:** `tick_gen`, `bcd_counter`, `lab2_ex4` | Single-clock `co` pulse width, `00:00..59:59 -> 00:00` full 3,600-tick rollover, pause, sync clear | 3,600 BCD states | **100% (3,600/3,600)** | `tb_tick_bcd`, `tb_lab2_ex4` |
| **Exp 5:** `knight_rider`, `lfsr8`, `lab2_ex5` | All 255 maximal-length LFSR non-zero states, `0x00 -> 0x01` seed guard, 18-LED MSB/LSB bounce one-hot invariant | 255 LFSR states + 36 KR positions | **100% (255/255 & 36/36)** | `tb_shift_lfsr`, `tb_lab2_ex5` |
| **Exp 6:** `bcd_counter_vhd` + `lab2_ex6` | VHDL generic `MAX=9` & `MAX=5` counters + full mixed-language `59:59 -> 00:00` rollover | 3,600 mixed-HDL states | **100% (3,600/3,600)** | `tb_bcd_counter_vhd`, `tb_lab2_ex6` |
| **Bonus:** `bcd_down_counter`, `pwm8`, `lab2_bonus_countdown` | Preset load, minute borrow `01:00 -> 00:59`, `00:00` alarm latch/flash, 256-step PWM duty cycle | Full countdown + 256 PWM cycles | **100%** | `tb_lab2_bonus` |
