view -undock wave
add wave -divider "WF06a - Main Controller Moore FSM Across All 7 Instruction Paths (Lab 9 & Lab 12)"
add wave -radix binary /tb_maindec/clk /tb_maindec/reset /tb_maindec/op
add wave -radix unsigned /tb_maindec/state /tb_maindec/dut/nextstate
add wave -radix binary /tb_maindec/pcwrite /tb_maindec/memwrite /tb_maindec/irwrite /tb_maindec/regwrite
add wave -radix binary /tb_maindec/alusrca /tb_maindec/branch /tb_maindec/bne /tb_maindec/iord /tb_maindec/memtoreg /tb_maindec/regdst
add wave -radix binary /tb_maindec/alusrcb /tb_maindec/pcsrc /tb_maindec/aluop
wave cursor add -time 60ns -name "LW S4 MemWB"
wave cursor add -time 170ns -name "BEQ S8 (branch=1)"
wave cursor add -time 270ns -name "BNE S12 (bne=1)"
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 10ns 280ns
wave refresh
