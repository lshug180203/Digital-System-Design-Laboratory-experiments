view -undock wave
add wave -divider "WF08 - Exp 5 Memory Unit: 16x8 Synchronous M9K RAM Read-First (Old-Data) Proof"
add wave -radix binary /tb_ram_recorder/clk /tb_ram_recorder/we
add wave -radix unsigned /tb_ram_recorder/r_addr
add wave -radix hex /tb_ram_recorder/din /tb_ram_recorder/dout
wave cursor add -time 6ns -name "Write 3C to addr 0"
wave cursor add -time 16ns -name "Readback dout=3C"
wave cursor add -time 26ns -name "Write A5 -> Read-First dout=3C!"
wave cursor add -time 36ns -name "Next Read dout=A5"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 0ns 36ns
wave refresh
