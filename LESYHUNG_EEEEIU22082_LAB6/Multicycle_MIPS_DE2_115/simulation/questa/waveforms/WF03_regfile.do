view -undock wave
add wave -divider {WF03 - 32x32 Register File Dual-Port Readback & R0 Protection (Lab 4)}
add wave -radix binary /tb_regfile/clk /tb_regfile/we3
add wave -radix unsigned /tb_regfile/wa3 /tb_regfile/ra1 /tb_regfile/ra2
add wave -radix hex /tb_regfile/wd3 /tb_regfile/rd1 /tb_regfile/rd2
wave cursor add -time 315ns -name {Write R31=1f1f1f1f}
wave cursor add -time 326ns -name {Dual Read R10/R21}
wave cursor add -time 356ns -name {we3=0 Hold R5=05050505}
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 305ns 358ns
wave refresh
