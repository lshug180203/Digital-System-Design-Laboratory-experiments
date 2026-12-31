view -undock wave
add wave -divider "WF09 - Exp 5 DE2-115 RAM Pattern Recorder: Record (3C, A5, 81) & Looping Playback"
add wave -radix binary /tb_lab3_ex5/CLOCK_50 /tb_lab3_ex5/dut/rst_n /tb_lab3_ex5/SW(17) /tb_lab3_ex5/dut/store /tb_lab3_ex5/dut/we /tb_lab3_ex5/dut/tick
add wave -radix unsigned /tb_lab3_ex5/dut/st /tb_lab3_ex5/dut/addr /tb_lab3_ex5/dut/len
add wave -radix hex /tb_lab3_ex5/SW(7:0) /tb_lab3_ex5/dut/q /tb_lab3_ex5/LEDR(7:0)
add wave -radix binary /tb_lab3_ex5/LEDG(2:0)
wave cursor add -time 160ns -name "WRITE #1: 3C (st=1, we=1)"
wave cursor add -time 730ns -name "3 Words Stored (len=3)"
wave cursor add -time 1150ns -name "PLAY addr=1 -> q=A5"
wave cursor add -time 1470ns -name "PLAY addr=2 -> q=81"
wave cursor add -time 1720ns -name "PLAY Wrap addr=0 -> q=3C"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 50ns 2450ns
wave refresh
