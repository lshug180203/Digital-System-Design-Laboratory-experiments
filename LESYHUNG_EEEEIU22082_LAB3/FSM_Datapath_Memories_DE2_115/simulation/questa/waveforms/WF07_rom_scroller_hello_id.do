view -undock wave
add wave -divider "WF07 - Exp 4 Synchronous 32x7 ROM Scroller: 'HELLO dSd LAb3 - 00022082   '"
add wave -radix binary /tb_lab3_ex4/CLOCK_50 /tb_lab3_ex4/dut/rst_n /tb_lab3_ex4/dut/tick /tb_lab3_ex4/SW(2)
add wave -radix unsigned /tb_lab3_ex4/dut/a
add wave -radix hex /tb_lab3_ex4/dut/u_scroller/ch
add wave -divider "8-Character Scrolling Display (HEX7..HEX0)"
add wave -radix hex /tb_lab3_ex4/HEX7 /tb_lab3_ex4/HEX6 /tb_lab3_ex4/HEX5 /tb_lab3_ex4/HEX4 /tb_lab3_ex4/HEX3 /tb_lab3_ex4/HEX2 /tb_lab3_ex4/HEX1 /tb_lab3_ex4/HEX0
wave cursor add -time 950ns -name "a=5: HEX4..0 = HELLO"
wave cursor add -time 1200ns -name "SW[2]=1 Pause (a=5)"
wave cursor add -time 4630ns -name "a=25: HEX7..0 = 00022082"
wave cursor add -time 5050ns -name "Wrap a=27 -> 0"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 50ns 5090ns
wave refresh
