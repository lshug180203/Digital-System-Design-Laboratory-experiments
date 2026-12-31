# EDA Playground — Experiment 6 VHDL-only unit test

This is a fallback for accounts without a mixed-language simulator. Select **VHDL** for Testbench + Design and **GHDL** (or another VHDL simulator). Put `testbench.vhd` in the testbench pane and `design.vhd` in the design pane. Select top entity `tb_bcd_counter_vhd` if requested; enable waveform output and Run.

This verifies reset, count 0..9, wrap-around and synchronous clear of the VHDL BCD digit. It does not replace the full mixed-language verification required for the Verilog stopwatch top.
