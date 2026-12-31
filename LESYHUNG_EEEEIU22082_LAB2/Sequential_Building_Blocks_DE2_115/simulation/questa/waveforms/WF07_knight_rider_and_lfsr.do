view -undock wave
add wave -divider "WF07 - Exp 5: 8-Bit Fibonacci LFSR & Bidirectional Knight Rider Shift Register"
add wave -radix binary /tb_shift_lfsr/clk /tb_shift_lfsr/rst_n /tb_shift_lfsr/en /tb_shift_lfsr/load
add wave -radix hex /tb_shift_lfsr/seed /tb_shift_lfsr/lfsr_q
add wave -divider "Knight Rider (6-bit & 18-bit One-Hot Bouncing Bar)"
add wave -radix binary /tb_shift_lfsr/u_kr6/dir /tb_shift_lfsr/kr6_q
add wave -radix hex /tb_shift_lfsr/kr18_q
wave cursor add -time 65ns -name "KR6 MSB Bounce / LFSR=47"
wave cursor add -time 115ns -name "KR6 LSB Bounce / LFSR=E2"
wave cursor add -time 125ns -name "Zero-Seed Guard (00->01)"
wave cursor add -time 135ns -name "Load Seed B8"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 0ns 240ns
wave refresh
