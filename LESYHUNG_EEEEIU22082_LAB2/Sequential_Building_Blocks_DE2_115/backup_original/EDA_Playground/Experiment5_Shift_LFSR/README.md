# EDA Playground — Experiment 5

Select Verilog/SystemVerilog + Icarus Verilog. Paste `testbench.v` left and `design.v` right, enable EPWave and Run.

Checks the manual's LFSR sequence `01 02 04 08 11 23 47 8E 1C 38 71 E2`, rejects zero seed, accepts seed B8, checks the complete 255-state non-zero LFSR period, and walks the 18-bit Knight Rider out and back while remaining one-hot.
