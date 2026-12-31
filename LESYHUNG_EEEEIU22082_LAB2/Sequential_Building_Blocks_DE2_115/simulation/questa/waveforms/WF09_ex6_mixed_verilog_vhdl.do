view -undock wave
add wave -divider "WF09 - Exp 6 Mixed-Language Simulation: Verilog lab2_ex6 + 4x VHDL bcd_counter_vhd"
add wave -radix binary /tb_lab2_ex6/clk /tb_lab2_ex6/dut/rst_n /tb_lab2_ex6/dut/clr /tb_lab2_ex6/dut/run /tb_lab2_ex6/dut/tick
add wave -divider "VHDL Counter Outputs Inside Verilog Top-Level"
add wave -radix unsigned /tb_lab2_ex6/dut/m1 /tb_lab2_ex6/dut/m0 /tb_lab2_ex6/dut/s1 /tb_lab2_ex6/dut/s0
add wave -radix binary /tb_lab2_ex6/dut/c0 /tb_lab2_ex6/dut/c1
wave cursor add -time 6015ns -name "00:59 -> 01:00 (VHDL Cascade)"
wave cursor add -time 6300ns -name "run=0 Hold 01:00"
wave cursor add -time 6525ns -name "clr=1 -> 00:00"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 5850ns 6750ns
wave refresh
