view -undock wave
add wave -divider "WF04 - Exp 2 Mixed-Language DE2-115: VHDL seq1011_moore_vhd + Verilog seq1011_mealy"
add wave -radix binary /tb_lab3_ex2_vhd/CLOCK_50 /tb_lab3_ex2_vhd/dut/rst_n /tb_lab3_ex2_vhd/SW(0) /tb_lab3_ex2_vhd/dut/step
add wave -radix unsigned /tb_lab3_ex2_vhd/dut/st_moore /tb_lab3_ex2_vhd/dut/st_mealy /tb_lab3_ex2_vhd/dut/hits
add wave -radix binary /tb_lab3_ex2_vhd/LEDG(0) /tb_lab3_ex2_vhd/LEDG(1) /tb_lab3_ex2_vhd/dut/history
wave cursor add -time 795ns -name "Hit #1 (VHDL S4, hits=1)"
wave cursor add -time 1335ns -name "Hit #2 Overlap (hits=2)"
wave cursor add -time 2055ns -name "Hit #3 (hits=3, hist=10111011)"
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 120ns 2150ns
wave refresh
