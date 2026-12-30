view -undock wave
add wave -divider "WF07c - Lab 10 Branch Execution: beq Not-Taken & beq Taken"
add wave -radix binary /tb_top_manual/clk /tb_top_manual/reset
add wave -radix unsigned /tb_top_manual/dut/mips/c/md/state
add wave -radix hex /tb_top_manual/dut/mips/dp/pc /tb_top_manual/dut/mips/dp/instr
add wave -radix hex /tb_top_manual/dut/mips/dp/srca /tb_top_manual/dut/mips/dp/srcb /tb_top_manual/dut/mips/dp/aluresult /tb_top_manual/dut/mips/dp/aluout
add wave -radix binary /tb_top_manual/dut/mips/zero /tb_top_manual/dut/mips/c/branch /tb_top_manual/dut/mips/c/pcen
wave cursor add -time 285ns -name "beq NT (z=0, pcen=0)"
wave cursor add -time 355ns -name "beq Taken (z=1, pcen=1 -> 0x28)"
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 260ns 375ns
wave refresh
