view -undock wave
add wave -divider "WF01 - Exp 1: 4-Bit Hex-to-7-Segment Active-Low Decoder (All 16 Digits 0..F)"
add wave -radix hex /tb_hex7seg/hex
add wave -radix binary /tb_hex7seg/seg /tb_hex7seg/exp_seg
add wave -radix unsigned /tb_hex7seg/errors
wave cursor add -time 12ns -name "Digit 2 (0100100)"
wave cursor add -time 37ns -name "Digit 7 (1111000)"
wave cursor add -time 57ns -name "Digit b (0000011)"
wave cursor add -time 72ns -name "Digit E (0000110)"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 0ns 80ns
wave refresh
