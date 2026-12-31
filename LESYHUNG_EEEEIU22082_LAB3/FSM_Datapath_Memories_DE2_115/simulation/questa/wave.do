# wave.do - Default interactive QuestaSim waveform view for Lab 3 (RAM Pattern Recorder/Player)
add wave -divider "Lab 3 Exp 5 - 16x8 M9K RAM Pattern Recorder & Player (DE2-115)"
add wave -radix binary /tb_lab3_ex5/CLOCK_50 /tb_lab3_ex5/dut/rst_n /tb_lab3_ex5/dut/store /tb_lab3_ex5/dut/we /tb_lab3_ex5/dut/tick
add wave -radix unsigned /tb_lab3_ex5/dut/st /tb_lab3_ex5/dut/addr /tb_lab3_ex5/dut/len
add wave -radix hex /tb_lab3_ex5/SW(7:0) /tb_lab3_ex5/dut/q /tb_lab3_ex5/LEDR(7:0)
configure wave -namecolwidth 240
configure wave -valuecolwidth 110
configure wave -signalnamewidth 1
wave zoom full
