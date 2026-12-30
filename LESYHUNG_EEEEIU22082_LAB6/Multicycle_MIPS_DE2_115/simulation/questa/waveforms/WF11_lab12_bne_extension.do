view -undock wave
add wave -divider "WF11 - Lab 12 BNE Extension: Forward Taken, 3x Backward Loop, Exit Not-Taken"
add wave -radix binary /tb_top/clk /tb_top/reset
add wave -radix unsigned /tb_top/dut/mips/c/md/state
add wave -radix hex /tb_top/dut/mips/dp/pc /tb_top/dut/mips/dp/instr
add wave -radix binary /tb_top/dut/mips/c/bne /tb_top/dut/mips/zero /tb_top/dut/mips/c/pcen
add wave -radix hex /tb_top/dut/mips/dp/aluresult /tb_top/dut/mips/dp/aluout /tb_top/dut/mips/dp/wd3
add wave -radix binary /tb_top/dut/mips/regwrite /tb_top/memwrite
add wave -radix unsigned /tb_top/dut/mips/dp/writereg
wave cursor add -time 165ns -name "BNE Fwd Taken (S12)"
wave cursor add -time 275ns -name "BNE Loop Back #1"
wave cursor add -time 605ns -name "BNE Exit NT (z=1, pcen=0)"
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 130ns 630ns
wave refresh
