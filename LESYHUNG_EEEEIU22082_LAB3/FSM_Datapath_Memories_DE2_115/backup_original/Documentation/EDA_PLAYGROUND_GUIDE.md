# EDA Playground Guide

For each Verilog experiment, use `EDA_Playground/design.v` as the Design source and `EDA_Playground/testbench.v` as the Testbench source. Choose Icarus Verilog, enable Open EPWave after run, then click Run. The testbenches print PASS/FAIL and emit `dump.vcd`.

Experiment 2's VHDL Moore variant is separate: open `EDA_Playground_VHDL_Moore`, choose GHDL, and load the two `.vhd` files. The full mixed-language board project is `Quartus_VHDL_Moore`; Icarus Verilog is a Verilog-only simulator and cannot compile that mixed project.

The testbenches use shortened `CLK_HZ` parameters so that counters and message scrolling complete quickly in simulation. The hardware projects retain 50 MHz defaults.
