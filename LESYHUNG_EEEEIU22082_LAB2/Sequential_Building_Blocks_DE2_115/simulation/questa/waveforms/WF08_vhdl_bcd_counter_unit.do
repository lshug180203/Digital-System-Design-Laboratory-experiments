view -undock wave
add wave -divider "WF08 - Exp 6 Pure VHDL Unit Verification: entity bcd_counter_vhd (MAX=9)"
add wave -radix binary /tb_bcd_counter_vhd/clk /tb_bcd_counter_vhd/rst_n /tb_bcd_counter_vhd/clr /tb_bcd_counter_vhd/en
add wave -radix unsigned /tb_bcd_counter_vhd/dut/cnt /tb_bcd_counter_vhd/q
add wave -radix binary /tb_bcd_counter_vhd/co
wave cursor add -time 96ns -name "cnt=9, en=1 -> co=1"
wave cursor add -time 98ns -name "en=0 -> co=0"
wave cursor add -time 106ns -name "Wrap 9 -> 0"
wave cursor add -time 146ns -name "Sync Clear -> 0"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 0ns 148ns
wave refresh
