view -undock wave
add wave -divider "WF03 - Exp 2: 4-Bit ALU Across All 8 Operations & Status Flags {N,V,C,Z}"
add wave -radix binary /tb_alu4/op
add wave -radix hex /tb_alu4/a /tb_alu4/b /tb_alu4/y /tb_alu4/exp_y
add wave -divider "Status Flags (N, V, C, Z)"
add wave -radix binary /tb_alu4/n /tb_alu4/v /tb_alu4/c /tb_alu4/z /tb_alu4/nvcz
wave cursor add -time 7ns -name "7+1=8 (V=1,N=1)"
wave cursor add -time 12ns -name "9+8=1 (V=1,C=1)"
wave cursor add -time 27ns -name "8-1=7 (V=1,C=1)"
wave cursor add -time 52ns -name "SHL 9<<1 (C=1)"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 0ns 60ns
wave refresh
