# EDA Playground quick guide

1. Open https://www.edaplayground.com/ and log in.
2. For Experiments 1–5 choose Testbench + Design = Verilog/SystemVerilog and Tool = Icarus Verilog.
3. Copy each experiment's `testbench.v` to the left pane and `design.v` to the right pane.
4. Enable EPWave / waveform output and click Run.
5. Read the console for `PASS tb_lab2_exN` or `FAIL`; then open EPWave to inspect the waveform.
6. For Experiment 6, add `bcd_counter_vhd.vhd` as another design file, enable `Use run.bash`, and select a mixed-language simulator. EDA Playground's documentation says mixed Verilog/VHDL needs custom `run.bash`; the mixed run needs Questa/Riviera or another simulator with mixed-language support. If this is not available, use the VHDL-only test and Quartus for full integration.

Useful source: EDA Playground FAQ, “Can I simulate VHDL and Verilog together?” and Settings & Buttons → Adding Files.
