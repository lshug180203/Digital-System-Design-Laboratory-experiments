view -undock wave
add wave -divider "WF08a - DE2-115 FPGA Wrapper (cpu_board): STEP Mode First addi (Lab 11)"
add wave -radix binary /tb_cpu_board/clk /tb_cpu_board/btn_reset /tb_cpu_board/btn_step /tb_cpu_board/run /tb_cpu_board/cclk
add wave -radix unsigned /tb_cpu_board/state /tb_cpu_board/dut/cycles
add wave -radix hex /tb_cpu_board/dut/pc /tb_cpu_board/dut/instr /tb_cpu_board/dut/aluout
add wave -radix binary /tb_cpu_board/sel
add wave -radix unsigned /tb_cpu_board/addr
add wave -radix hex /tb_cpu_board/value
wave cursor add -time 460ns -name "Press 1 -> S1"
wave cursor add -time 660ns -name "Press 2 -> S9"
wave cursor add -time 860ns -name "Press 3 -> S10"
wave cursor add -time 1060ns -name "Press 4 -> S0 (cyc=4)"
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 350ns 1200ns
wave refresh
