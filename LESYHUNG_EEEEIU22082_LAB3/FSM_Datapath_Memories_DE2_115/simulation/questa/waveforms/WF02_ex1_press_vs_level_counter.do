view -undock wave
add wave -divider "WF02 - Exp 1 DE2-115 Top-Level: One-Pulse Press Counter vs Multi-Clock Level Counter"
add wave -radix binary /tb_lab3_ex1/CLOCK_50 /tb_lab3_ex1/dut/rst_n /tb_lab3_ex1/KEY(1) /tb_lab3_ex1/KEY(0)
add wave -radix binary /tb_lab3_ex1/dut/p_count /tb_lab3_ex1/dut/held /tb_lab3_ex1/dut/p_clear
add wave -radix unsigned /tb_lab3_ex1/dut/presses /tb_lab3_ex1/dut/level_cnt
wave cursor add -time 235ns -name "Press #1 (presses=1)"
wave cursor add -time 1295ns -name "After 5 Presses (presses=5, level=31)"
wave cursor add -time 1455ns -name "KEY0 Clear -> 0"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 100ns 1650ns
wave refresh
