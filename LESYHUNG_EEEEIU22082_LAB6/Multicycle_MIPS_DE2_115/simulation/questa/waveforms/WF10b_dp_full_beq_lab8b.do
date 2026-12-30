view -undock wave
add wave -divider "WF10b - Lab 8b Complete Datapath: beq Not-Taken & Taken (datapath)"
add wave -radix binary /tb_dp_full/clk /tb_dp_full/reset
add wave -radix ascii /tb_dp_full/sname
add wave -radix hex /tb_dp_full/dut/pc /tb_dp_full/dut/instr /tb_dp_full/dut/srca /tb_dp_full/dut/srcb /tb_dp_full/dut/aluresult /tb_dp_full/dut/aluout /tb_dp_full/dut/pcnext
add wave -radix binary /tb_dp_full/zero /tb_dp_full/pcen
wave cursor add -time 268ns -name "beq NT (z=0, pcen=0)"
wave cursor add -time 338ns -name "beq Taken (z=1, pcen=1 -> 0x28)"
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 245ns 360ns
wave refresh
