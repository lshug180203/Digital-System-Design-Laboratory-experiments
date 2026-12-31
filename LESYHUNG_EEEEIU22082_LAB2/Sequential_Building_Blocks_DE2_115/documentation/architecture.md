# Sequential & Arithmetic Building Blocks Architecture (Lab 2)

## 1. Architectural Overview
Lab 2 transitions from pure combinational circuits to synchronous single-clock RTL systems on the **Terasic DE2-115** (`Cyclone IV E EP4CE115F29C7`, `CLOCK_50` = 50 MHz). Every module adheres strictly to professional RTL Rules **R1–R8**:
- **R1 (Combinational Logic):** `always @(*)` with blocking `=` and top-of-block default assignments or complete `case` + `default` so zero unintended latches are inferred.
- **R2 (Sequential Logic):** `always @(posedge clk or negedge rst_n)` using non-blocking `<=` exclusively.
- **R3 (Single Clock + Clock Enables):** `CLOCK_50` clocks every synchronous flip-flop in Experiments 4, 5, 6, and Bonus; slow human-visible rates (`1 Hz, 2 Hz, 5 Hz, 10 Hz, 20 Hz, 100 Hz`) are generated via single-clock enable pulses (`tick_gen`), never via ripple/divided clocks. (Experiment 3 intentionally uses manual `~KEY[0]` solely to demonstrate individual clock edges visually.)

## 2. Subsystem Catalog (Experiments 1–6 + Bonus)
1. **Exp 1 (`hex7seg`, `lab2_ex1`):** 4-to-7 active-low hexadecimal decoder instantiated 8× to display `SW[15:0]` on `HEX3..HEX0` (with `SW[17]` blanking) and `STUDENT_ID = 16'h2082` (`EEEEIU22082`) on `HEX7..HEX4`.
2. **Exp 2 (`alu4`, `lab2_ex2`):** 4-bit, 8-operation datapath ALU (`ADD, SUB, AND, OR, XOR, NOT, SHL, SHR`) computing two's-complement subtraction `a + ~b + 1` and processor flags `N, V, C, Z`.
3. **Exp 3 (`d_latch`, `dff_async`, `dff_sync`, `reg_en`, `lab2_ex3`):** Side-by-side hardware comparison of level-sensitive transparency vs. positive-edge sampling, asynchronous vs. synchronous active-low reset, and load-enabled 8-bit storage.
4. **Exp 4 (`tick_gen`, `bcd_counter`, `lab2_ex4`):** Parameterized single-clock enable generator driving four cascaded BCD counters (`MAX = 9, 5, 9, 5`) with single-cycle carry gating `co = en && (q == MAX)` to form a `00:00..59:59` stopwatch.
5. **Exp 5 (`knight_rider`, `lfsr8`, `lab2_ex5`):** 18-bit bidirectional bouncing shift register with 4 selectable tick speeds (`2/5/10/20 Hz`) and an 8-bit maximal-length (`255`-state) Fibonacci LFSR ($x^8 + x^6 + x^5 + x^4 + 1$) with zero-seed protection.
6. **Exp 6 (`bcd_counter_vhd.vhd`, `lab2_ex6`):** Mixed-language integration instantiating four VHDL-2008 `bcd_counter_vhd` entities inside a Verilog DE2-115 top-level stopwatch.
7. **Bonus Extension (`bcd_down_counter`, `pwm8`, `lab2_bonus_countdown`):** Programmable `MM:SS` countdown timer with cascaded borrow pulses (`bo = en && (q == 0)`), `00:00` flashing LED alarm, and 8-bit single-clock PWM LED brightness dimmer.
