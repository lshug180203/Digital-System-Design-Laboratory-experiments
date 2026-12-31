view -undock wave
add wave -divider "WF04 - Exp 3: Gated D Latch vs Async/Sync Reset DFFs & Enabled Register"
add wave -radix binary /tb_storage/clk /tb_storage/rst_n /tb_storage/g /tb_storage/d /tb_storage/en
add wave -divider "1-Bit Storage Outputs"
add wave -radix binary /tb_storage/q_latch /tb_storage/q_async /tb_storage/q_sync
add wave -divider "8-Bit Load-Enabled Register"
add wave -radix hex /tb_storage/d8 /tb_storage/q_reg
wave cursor add -time 20ns -name "Latch Transparent (g=1)"
wave cursor add -time 43ns -name "Posedge Load A5"
wave cursor add -time 51ns -name "Async rst_n=0 (Sync stays 1)"
wave cursor add -time 60ns -name "Sync Clears on Clk"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 0ns 72ns
wave refresh
