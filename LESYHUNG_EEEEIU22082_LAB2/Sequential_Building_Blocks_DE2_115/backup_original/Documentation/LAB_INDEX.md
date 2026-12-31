# Lab 2 file index

| Experiment | Quartus top | RTL source | EDA Playground folder | Main verification |
|---|---|---|---|---|
| 1 7-segment | `lab2_ex1` | `src/experiment1/lab2_ex1.v`, `src/common/hex7seg.v` | `Experiment1_7Segment` | all 16 hex codes, 1234/ABCD/0F96, SW17 blank |
| 2 ALU | `lab2_ex2` | `src/experiment2/lab2_ex2.v`, `src/common/hex7seg.v` | `Experiment2_ALU` | 12 manual vectors and NVCZ flags |
| 3 storage | `lab2_ex3` | `src/experiment3/lab2_ex3.v`, `src/common/hex7seg.v` | `Experiment3_Storage` | latch, async/sync reset, enable hold/load |
| 4 stopwatch | `lab2_ex4` | `src/experiment4/lab2_ex4.v`, common `tick_gen`, `bcd_counter`, `hex7seg` | `Experiment4_Stopwatch` | accelerated 01:00, pause, clear, wrap |
| 5 shift/LFSR | `lab2_ex5` | `src/experiment5/lab2_ex5.v`, common `tick_gen`, `hex7seg` | `Experiment5_Shift_LFSR` | one-hot bounce and LFSR sequence/seed guard |
| 6 mixed | `lab2_ex6` | `src/experiment6/lab2_ex6.v`, VHDL `bcd_counter_vhd.vhd`, common `tick_gen`, `hex7seg` | `Experiment6_Mixed_Language` | VHDL counter in Verilog stopwatch top |

Shared modules are defined once in `src/common/`; do not paste duplicate `hex7seg` or `tick_gen` definitions into the Quartus project.
