view -undock wave
add wave -divider {WF07b - Lab 10 Final Sequence: lw (R2=7), j end (0x44), sw (Mem84=7)}
add wave -radix binary /tb_top_manual/clk /tb_top_manual/reset
add wave -radix unsigned /tb_top_manual/dut/mips/c/md/state
add wave -radix hex /tb_top_manual/dut/mips/dp/pc /tb_top_manual/dut/mips/dp/instr
add wave -radix hex /tb_top_manual/dut/mips/dp/aluresult /tb_top_manual/dut/mips/dp/aluout
add wave -radix binary /tb_top_manual/dut/mips/regwrite /tb_top_manual/memwrite /tb_top_manual/dut/mips/c/iord
add wave -radix unsigned /tb_top_manual/dut/mips/dp/writereg
add wave -radix hex /tb_top_manual/dut/mips/dp/wd3 /tb_top_manual/adr /tb_top_manual/writedata /tb_top_manual/dut/readdata
wave cursor add -time 565ns -name "S4 MemWB R2=7"
wave cursor add -time 595ns -name "S11 Jump -> 0x44"
wave cursor add -time 630ns -name "S5 MemWrite 84=7"
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 515ns 635ns
wave refresh
