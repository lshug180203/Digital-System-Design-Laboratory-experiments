view -undock wave
add wave -divider "WF10 - Bonus Extension: Switch Debouncer Bounce Rejection & 4-Digit Combination Lock"
add wave -radix binary /tb_lab3_bonus/CLOCK_50 /tb_lab3_bonus/SW(16) /tb_lab3_bonus/dut/sw_clean /tb_lab3_bonus/dut/sw_enter /tb_lab3_bonus/dut/key_enter /tb_lab3_bonus/SW(17)
add wave -radix hex /tb_lab3_bonus/SW(3:0)
add wave -radix unsigned /tb_lab3_bonus/dut/st /tb_lab3_bonus/dut/idx /tb_lab3_bonus/dut/tries
add wave -radix binary /tb_lab3_bonus/LEDG(8) /tb_lab3_bonus/LEDR(17)
wave cursor add -time 320ns -name "SW16 Bounce Ignored!"
wave cursor add -time 610ns -name "Stable SW16 -> sw_enter=1"
wave cursor add -time 1980ns -name "Code 2082 -> Unlocked=1"
wave cursor add -time 4460ns -name "New Code 5A3C -> Unlocked=1"
wave cursor add -time 7100ns -name "3 Wrong Codes -> Alarm=1"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 100ns 7360ns
wave refresh
