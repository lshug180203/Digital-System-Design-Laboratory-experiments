view -undock wave
add wave -divider "WF02b - ALU Decoder Truth Table (Lab 3)"
add wave -radix binary /tb_aludec/aluop /tb_aludec/funct /tb_aludec/alucontrol
wave cursor add -time 500ps -name "ALUOp=00 -> ADD(010)"
wave cursor add -time 1500ps -name "ALUOp=01 -> SUB(110)"
wave cursor add -time 6500ps -name "ALUOp=10,slt -> SLT(111)"
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 0ns 7ns
wave refresh
