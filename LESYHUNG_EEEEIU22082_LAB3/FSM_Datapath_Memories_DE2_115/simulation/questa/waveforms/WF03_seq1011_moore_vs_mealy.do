view -undock wave
add wave -divider "WF03 - Exp 2: Overlapping '1011' Moore (5-State) vs Mealy (4-State) Timing"
add wave -radix binary /tb_seq1011/clk /tb_seq1011/rst_n /tb_seq1011/en /tb_seq1011/x
add wave -divider "Moore FSM (Post-Edge Output z_moore in S4)"
add wave -radix unsigned /tb_seq1011/st_moore
add wave -radix binary /tb_seq1011/z_moore
add wave -divider "Mealy FSM (Pre-Edge Output z_mealy = S3 & x)"
add wave -radix unsigned /tb_seq1011/st_mealy
add wave -radix binary /tb_seq1011/z_mealy
wave cursor add -time 74ns -name "Bit 4 Pre-Edge: Mealy z=1"
wave cursor add -time 78ns -name "Bit 4 Post-Edge: Moore S4 z=1"
wave cursor add -time 138ns -name "Bit 7 Overlap #2: Moore S4"
wave cursor add -time 218ns -name "Bit 11 Detect #3: Moore S4"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 0ns 240ns
wave refresh
