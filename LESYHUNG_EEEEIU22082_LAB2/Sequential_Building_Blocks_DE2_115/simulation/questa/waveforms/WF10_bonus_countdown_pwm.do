view -undock wave
add wave -divider "WF10 - Bonus Extension: Programmable MM:SS Countdown Timer with Alarm & 8-Bit PWM"
add wave -radix binary /tb_lab2_bonus/clk /tb_lab2_bonus/dut/load /tb_lab2_bonus/dut/run /tb_lab2_bonus/dut/step_en
add wave -radix unsigned /tb_lab2_bonus/dut/m1 /tb_lab2_bonus/dut/m0 /tb_lab2_bonus/dut/s1 /tb_lab2_bonus/dut/s0
add wave -radix binary /tb_lab2_bonus/dut/b0 /tb_lab2_bonus/dut/b1 /tb_lab2_bonus/dut/armed /tb_lab2_bonus/dut/alarm /tb_lab2_bonus/dut/flash
add wave -radix hex /tb_lab2_bonus/LEDR
wave cursor add -time 2585ns -name "Load 01:02"
wave cursor add -time 2885ns -name "Borrow 01:00 -> 00:59"
wave cursor add -time 8785ns -name "00:00 Alarm=1 (LEDR=3FFFF)"
wave cursor add -time 10085ns -name "Alarm Flash Toggle (00000)"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 2450ns 10500ns
wave refresh
