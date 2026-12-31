view -undock wave
add wave -divider "WF06 - Exp 4 DE2-115 MM:SS Stopwatch: Full 59:59 -> 00:00 Wrap-Around"
add wave -radix binary /tb_lab2_ex4/clk /tb_lab2_ex4/dut/rst_n /tb_lab2_ex4/dut/run /tb_lab2_ex4/dut/tick
add wave -radix unsigned /tb_lab2_ex4/dut/m1 /tb_lab2_ex4/dut/m0 /tb_lab2_ex4/dut/s1 /tb_lab2_ex4/dut/s0
add wave -radix binary /tb_lab2_ex4/dut/c0 /tb_lab2_ex4/dut/c1 /tb_lab2_ex4/dut/c2 /tb_lab2_ex4/dut/c3 /tb_lab2_ex4/dut/blink
wave cursor add -time 367435ns -name "59:58 -> 59:59 (s0=9)"
wave cursor add -time 367525ns -name "59:59 + All Carries c0..c3=1"
wave cursor add -time 367535ns -name "Wrap -> 00:00 (blink=0)"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 367380ns 367536ns
wave refresh
