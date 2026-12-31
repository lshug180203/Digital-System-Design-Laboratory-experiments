view -undock wave
add wave -divider "WF05 - Exp 4: tick_gen #(4) & Single-Clock Carry Pulse co = en && (q == 9)"
add wave -radix binary /tb_tick_bcd/clk /tb_tick_bcd/rst_n /tb_tick_bcd/tick /tb_tick_bcd/co0
add wave -radix unsigned /tb_tick_bcd/u_tick/cnt /tb_tick_bcd/s1 /tb_tick_bcd/s0
wave cursor add -time 385ns -name "s0=9, tick=0 -> co0=0"
wave cursor add -time 405ns -name "s0=9, tick=1 -> co0=1 (1 clk)"
wave cursor add -time 415ns -name "Wrap 09 -> 10 (co0=0)"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 340ns 450ns
wave refresh
