# EDA Playground — Experiment 6 (mixed VHDL + Verilog)

This experiment instantiates the VHDL `bcd_counter_vhd` entity inside a Verilog top module, as required by the manual. EDA Playground documents mixed-language simulation, but it requires **Use run.bash** and a mixed-language simulator; do not select Icarus Verilog alone.

Files to add to the design side:
- `design.v` (Verilog modules, right pane)
- `bcd_counter_vhd.vhd` (add a design file tab and paste the VHDL source)
- `testbench.v` (left pane)

Use a mixed-language simulator such as Aldec Riviera-PRO or Questa if available on your account. Add the commands shown in `run.bash.template` to the EDA Playground run.bash area, adjusting the editor-generated filenames if needed. EDA Playground's FAQ explains the `run.bash` requirement for mixed Verilog/VHDL.

If your EDA Playground account does not provide a mixed-language simulator, use `Experiment6_VHDL_Unit` to test the VHDL counter alone, and compile the integrated mixed-language top in Quartus II 13.1.
