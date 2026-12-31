view -undock wave
add wave -divider "WF06 - Exp 3 Pedestrian Request Shortening (t=7 -> 2) & t<=2 No-Shorten Guard"
add wave -radix binary /tb_tl_unit/clk /tb_tl_unit/tick /tb_tl_unit/ped /tb_tl_unit/req /tb_tl_unit/load /tb_tl_unit/last
add wave -radix unsigned /tb_tl_unit/state /tb_tl_unit/load_val /tb_tl_unit/t
add wave -radix binary /tb_tl_unit/ns /tb_tl_unit/ew
wave cursor add -time 945ns -name "ped=1 at NS_G t=7 -> req=1"
wave cursor add -time 985ns -name "Shortened: load T_SHORT=2"
wave cursor add -time 1065ns -name "Enter NS_Y -> req Cleared"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 900ns 1360ns
wave refresh
