view -undock wave
add wave -divider "WF08b - DE2-115 FPGA Wrapper (cpu_board): RUN Mode Completion & Done LED (Lab 11)"
add wave -radix binary /tb_cpu_board/clk /tb_cpu_board/run /tb_cpu_board/cclk
add wave -radix unsigned /tb_cpu_board/state /tb_cpu_board/dut/cycles
add wave -radix hex /tb_cpu_board/dut/pc /tb_cpu_board/dut/instr /tb_cpu_board/dut/adr /tb_cpu_board/dut/writedata
add wave -radix binary /tb_cpu_board/mw /tb_cpu_board/done /tb_cpu_board/sel
add wave -radix unsigned /tb_cpu_board/addr
add wave -radix hex /tb_cpu_board/value
wave cursor add -time 5780ns -name "S5 Mem[84]=7 (mw=1)"
wave cursor add -time 5820ns -name "Done=1 (cyc=62, R[2]=7)"
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 5350ns 5850ns
wave refresh
