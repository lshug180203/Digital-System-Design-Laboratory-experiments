view -undock wave
add wave -divider "WF02a - 32-bit ALU & Signed-Overflow SLT (Lab 3, 20 Vectors)"
add wave -radix unsigned /tb_alu/n
add wave -radix binary /tb_alu/alucontrol /tb_alu/zero /tb_alu/dut/ovf
add wave -radix hex /tb_alu/a /tb_alu/b /tb_alu/result /tb_alu/exp_result
wave cursor add -time 14500ps -name "SLT ovf #14 (80000000<7fffffff)"
wave cursor add -time 16500ps -name "SLT ovf #16 (80000000<00000001)"
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 0ns 20ns
wave refresh
