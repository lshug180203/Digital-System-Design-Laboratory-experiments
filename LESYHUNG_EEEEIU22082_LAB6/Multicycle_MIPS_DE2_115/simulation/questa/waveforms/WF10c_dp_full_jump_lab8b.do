view -undock wave
add wave -divider "WF10c - Lab 8b Complete Datapath: j Target Concatenation & Final sw (datapath)"
add wave -radix binary /tb_dp_full/clk /tb_dp_full/reset
add wave -radix ascii /tb_dp_full/sname
add wave -radix hex /tb_dp_full/dut/pc /tb_dp_full/dut/instr /tb_dp_full/dut/pcnext /tb_dp_full/adr /tb_dp_full/writedata
add wave -radix binary /tb_dp_full/pcen
wave cursor add -time 578ns -name {S11 j end (pcnext=0x44)}
wave cursor add -time 618ns -name {S5 sw Mem(0x54)=7}
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 545ns 626ns
wave refresh
