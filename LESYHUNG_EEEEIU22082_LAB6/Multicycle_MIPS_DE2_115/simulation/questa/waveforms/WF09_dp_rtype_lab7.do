view -undock wave
add wave -divider "WF09 - Lab 7 Datapath Stage 2: R-Type & addi Execution (dp_rtype)"
add wave -radix binary /tb_dp_rtype/clk /tb_dp_rtype/reset
add wave -radix ascii /tb_dp_rtype/sname
add wave -radix hex /tb_dp_rtype/dut/pc /tb_dp_rtype/dut/instr /tb_dp_rtype/dut/srca /tb_dp_rtype/dut/srcb /tb_dp_rtype/dut/aluresult /tb_dp_rtype/dut/aluout
add wave -radix unsigned /tb_dp_rtype/dut/writereg
add wave -radix binary /tb_dp_rtype/dut/regwrite
wave cursor add -time 148ns -name "or S6 (3|5=7)"
wave cursor add -time 158ns -name "or S7 R4=7"
wave cursor add -time 238ns -name "add S7 R5=0xB"
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 120ns 326ns
wave refresh
