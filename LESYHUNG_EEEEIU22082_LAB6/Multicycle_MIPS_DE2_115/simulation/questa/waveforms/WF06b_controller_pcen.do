view -undock wave
add wave -divider "WF06b - Integrated Controller: PCEn Gating & ALUControl (Lab 9 & Lab 12)"
add wave -radix binary /tb_controller/clk /tb_controller/reset /tb_controller/op /tb_controller/funct /tb_controller/zero
add wave -radix unsigned /tb_controller/dut/md/state
add wave -radix binary /tb_controller/dut/branch /tb_controller/dut/bne /tb_controller/pcen /tb_controller/alucontrol
wave cursor add -time 40ns -name {BEQ S8 z=0 -> pcen=0}
wave cursor add -time 41ns -name {BEQ S8 z=1 -> pcen=1}
wave cursor add -time 108ns -name {BNE S12 z=0 -> pcen=1}
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 10ns 111ns
wave refresh
