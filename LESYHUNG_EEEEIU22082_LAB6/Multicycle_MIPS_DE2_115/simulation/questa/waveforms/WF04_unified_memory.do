view -undock wave
add wave -divider "WF04 - Unified 64x32 Instruction/Data Memory (Lab 5)"
add wave -radix binary /tb_mem/clk /tb_mem/we
add wave -radix hex /tb_mem/a /tb_mem/wd /tb_mem/rd
wave cursor add -time 2500ps -name "Prog Word 2 (2067fff7)"
wave cursor add -time 50ns -name "Write Word 24 (a=0x60)"
wave cursor add -time 100500ps -name "Readback Word 24 (a0000018)"
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 0ns 107ns
wave refresh
