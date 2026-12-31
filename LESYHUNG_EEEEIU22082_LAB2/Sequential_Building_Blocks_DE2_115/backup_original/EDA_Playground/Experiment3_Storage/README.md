# EDA Playground — Experiment 3

Select Verilog/SystemVerilog + Icarus Verilog. Paste `testbench.v` (left) and `design.v` (right), enable EPWave and Run.

The testbench uses the same active-low KEY convention as the DE2-115 wrapper: KEY0 press creates the manual rising edge (`clk=~KEY[0]`), KEY1 press asserts reset (`rst_n=KEY[1]`). The inferred latch in `d_latch` is intentional for this experiment.
