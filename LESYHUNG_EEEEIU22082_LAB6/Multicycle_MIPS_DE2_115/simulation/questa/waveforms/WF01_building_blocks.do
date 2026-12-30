view -undock wave
add wave -divider "WF01 - Building Blocks: flopenr (Lab 2), mux4, signext, sl2 (Lab 1)"
add wave -radix binary /tb_building_blocks_wave/clk /tb_building_blocks_wave/reset /tb_building_blocks_wave/en
add wave -radix hex /tb_building_blocks_wave/d /tb_building_blocks_wave/q
add wave -divider "4:1 Mux (Lab 1)"
add wave -radix binary /tb_building_blocks_wave/sel
add wave -radix hex /tb_building_blocks_wave/d0 /tb_building_blocks_wave/d1 /tb_building_blocks_wave/d2 /tb_building_blocks_wave/d3 /tb_building_blocks_wave/mux_y
add wave -divider "SignExt & Shift-Left-2 (Lab 1)"
add wave -radix hex /tb_building_blocks_wave/imm /tb_building_blocks_wave/signimm /tb_building_blocks_wave/signimm_sl2
wave cursor add -time 16ns -name "Load 4 / sel=01 / se(-9)"
wave cursor add -time 26ns -name "Hold en=0 / sel=10"
wave cursor add -time 46ns -name "Load 8 / sel=10"
wave cursor add -time 53ns -name "Async Reset"
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 0ns 58ns
wave refresh
