view -undock wave
add wave -divider "WF02 - Exp 1 DE2-115 Top-Level: Student ID (2082), Switch Display & SW[17] Blanking"
add wave -radix hex /tb_lab2_ex1/SW /tb_lab2_ex1/LEDR
add wave -radix binary /tb_lab2_ex1/SW(17)
add wave -divider "Student ID Display (HEX7..HEX4 = 2082)"
add wave -radix binary /tb_lab2_ex1/HEX7 /tb_lab2_ex1/HEX6 /tb_lab2_ex1/HEX5 /tb_lab2_ex1/HEX4
add wave -divider "Switch Hex Display (HEX3..HEX0)"
add wave -radix binary /tb_lab2_ex1/HEX3 /tb_lab2_ex1/HEX2 /tb_lab2_ex1/HEX1 /tb_lab2_ex1/HEX0
wave cursor add -time 25ns -name "SW=ABCD -> AbCd"
wave cursor add -time 35ns -name "SW=0F96"
wave cursor add -time 45ns -name "SW17=1 Blank (7F)"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 0ns 60ns
wave refresh
