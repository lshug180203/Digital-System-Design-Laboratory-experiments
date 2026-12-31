view -undock wave
add wave -divider "WF05 - Exp 3 Traffic-Light Controller + Timer Datapath: Full 22-Tick 6-State Cycle"
add wave -radix binary /tb_tl_unit/clk /tb_tl_unit/rst_n /tb_tl_unit/tick /tb_tl_unit/load /tb_tl_unit/dec /tb_tl_unit/last
add wave -radix unsigned /tb_tl_unit/state /tb_tl_unit/load_val /tb_tl_unit/t
add wave -divider "Moore Road Lamp Outputs {R,Y,G}"
add wave -radix binary /tb_tl_unit/ns /tb_tl_unit/ew
wave cursor add -time 25ns -name "S0 NS_G (t=8, ns=001)"
wave cursor add -time 345ns -name "S1 NS_Y (t=2, ns=010)"
wave cursor add -time 425ns -name "S2 ALL_R1 (t=1, 100/100)"
wave cursor add -time 465ns -name "S3 EW_G (t=8, ew=001)"
wave cursor add -time 785ns -name "S4 EW_Y (t=2, ew=010)"
wave cursor add -time 865ns -name "S5 ALL_R2 -> Wrap S0"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 0ns 920ns
wave refresh
