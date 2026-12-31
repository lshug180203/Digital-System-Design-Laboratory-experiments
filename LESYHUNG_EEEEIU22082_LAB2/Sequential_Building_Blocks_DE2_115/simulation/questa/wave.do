# wave.do - Default interactive QuestaSim waveform view for Lab 2 (MM:SS Stopwatch)
add wave -divider "Lab 2 Exp 4 - Single-Clock MM:SS Stopwatch (DE2-115)"
add wave -radix binary /tb_lab2_ex4/clk /tb_lab2_ex4/KEY /tb_lab2_ex4/dut/tick /tb_lab2_ex4/dut/run
add wave -radix unsigned /tb_lab2_ex4/dut/m1 /tb_lab2_ex4/dut/m0 /tb_lab2_ex4/dut/s1 /tb_lab2_ex4/dut/s0
add wave -radix binary /tb_lab2_ex4/dut/c0 /tb_lab2_ex4/dut/c1 /tb_lab2_ex4/dut/c2 /tb_lab2_ex4/dut/blink
configure wave -namecolwidth 240
configure wave -valuecolwidth 110
configure wave -signalnamewidth 1
wave zoom full
