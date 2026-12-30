view -undock wave
add wave -divider "WF07a - Complete Multicycle MIPS Processor (Full 62-Cycle Program, Lab 10)"
add wave -radix binary /tb_top_manual/clk /tb_top_manual/reset
add wave -radix unsigned /tb_top_manual/dut/mips/c/md/state
add wave -radix hex /tb_top_manual/dut/mips/dp/pc /tb_top_manual/dut/mips/dp/instr
add wave -radix hex /tb_top_manual/dut/mips/dp/srca /tb_top_manual/dut/mips/dp/srcb /tb_top_manual/dut/mips/dp/aluresult /tb_top_manual/dut/mips/dp/aluout
add wave -radix binary /tb_top_manual/dut/mips/regwrite /tb_top_manual/memwrite
add wave -radix unsigned /tb_top_manual/dut/mips/dp/writereg
add wave -radix hex /tb_top_manual/dut/mips/dp/wd3 /tb_top_manual/adr /tb_top_manual/writedata /tb_top_manual/dut/readdata
wave cursor add -time 60ns -name "addi R2=5 (S10)"
wave cursor add -time 355ns -name "beq taken -> 0x28 (S8)"
wave cursor add -time 630ns -name "sw Mem[84]=7 (S5)"
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 15ns 635ns
wave refresh
