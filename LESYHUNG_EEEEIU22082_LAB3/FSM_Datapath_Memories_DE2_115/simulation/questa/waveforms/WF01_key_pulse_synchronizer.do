view -undock wave
add wave -divider "WF01 - Exp 1: 2-FF Metastability Synchronizer (s1, s2), s3 & 1-Clock Falling-Edge Pulse"
add wave -radix binary /tb_key_pulse/clk /tb_key_pulse/rst_n /tb_key_pulse/key_n
add wave -divider "Synchronizer Chain & Outputs"
add wave -radix binary /tb_key_pulse/dut/s1 /tb_key_pulse/dut/s2 /tb_key_pulse/dut/s3 /tb_key_pulse/pressed /tb_key_pulse/pulse
add wave -radix unsigned /tb_key_pulse/pulse_cnt
wave cursor add -time 38ns -name "Async key_n=0"
wave cursor add -time 75ns -name "1-Clk Pulse #1 (s3=1,s2=0)"
wave cursor add -time 395ns -name "1-Clk Pulse #2"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 0ns 510ns
wave refresh
