# EDA Playground — Experiment 4

Select Verilog/SystemVerilog + Icarus Verilog. Paste `testbench.v` left and `design.v` right, enable EPWave and Run.

For simulation speed the testbench overrides `CLK_HZ=1000`, as explicitly discussed in the manual. `SW17=1` selects the 100-Hz accelerated tick. The design still uses one clock (`CLOCK_50`); the tick is an enable pulse, not a generated clock.

Checks 01:00 after 60 accelerated ticks, stop/hold, synchronous clear and 59:59-to-00:00 wrap.
