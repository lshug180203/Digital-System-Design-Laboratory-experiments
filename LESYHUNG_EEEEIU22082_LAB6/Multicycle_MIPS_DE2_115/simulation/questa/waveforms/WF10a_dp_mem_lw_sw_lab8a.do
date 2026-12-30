view -undock wave
add wave -divider "WF10a - Lab 8a Datapath Stage 3: sw & lw Memory Operations (dp_mem)"
add wave -radix binary /tb_dp_mem/clk /tb_dp_mem/reset
add wave -radix ascii /tb_dp_mem/sname
add wave -radix hex /tb_dp_mem/dut/pc /tb_dp_mem/adr /tb_dp_mem/writedata /tb_dp_mem/readdata /tb_dp_mem/dut/data /tb_dp_mem/dut/aluout /tb_dp_mem/dut/wd3
add wave -radix unsigned /tb_dp_mem/dut/writereg
add wave -radix binary /tb_dp_mem/dut/regwrite /tb_dp_mem/dut/iord /tb_dp_mem/dut/memtoreg
wave cursor add -time 118ns -name {S5 sw Mem(0x50)=0x0c}
wave cursor add -time 198ns -name {S3 lw rd=0x0c}
wave cursor add -time 208ns -name {S4 lw R4<-0x0c}
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
wave zoom range 90ns 225ns
wave refresh
