view -undock wave
add wave -divider "WF05 - Datapath Stage 1: Instruction Fetch Path (Lab 6)"
add wave -radix binary /tb_dp_fetch/clk /tb_dp_fetch/reset /tb_dp_fetch/pcen /tb_dp_fetch/irwrite
add wave -radix hex /tb_dp_fetch/pc /tb_dp_fetch/adr /tb_dp_fetch/readdata /tb_dp_fetch/instr /tb_dp_fetch/dut/aluresult
wave cursor add -time 15ns -name "Fetch 0 (S0)"
wave cursor add -time 25ns -name "Hold 0 (en=0)"
wave cursor add -time 35ns -name "Fetch 1 (S0)"
wave cursor add -time 55ns -name "Fetch 2 (S0)"
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 0ns 86ns
wave refresh
