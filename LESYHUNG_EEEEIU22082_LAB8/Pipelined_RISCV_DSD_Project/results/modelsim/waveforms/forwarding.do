# sim_forwarding.do - Questa/ModelSim waveform simulation script
if {![file exists src/top.v] && [file exists ../src/top.v]} { cd .. }
if {![file exists modelsim/work]} { do modelsim/compile.do }
vsim -voptargs="+acc" +dir=sim/t1_forward +trace work.tb_top
vcd file results/modelsim/waveforms/forwarding.vcd
vcd add -r /tb_top/*
if {![batch_mode]} {
    add wave -noupdate -divider "Clock & Cycle"
    add wave -noupdate -radix binary /tb_top/clk
    add wave -noupdate -radix unsigned /tb_top/cycle
    add wave -noupdate -divider "Forwarding Inputs & Selects"
    add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/Rs1E
    add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/Rs2E
    add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/RdM
    add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/RdW
    add wave -noupdate -radix binary /tb_top/dut/rv/RegWriteM
    add wave -noupdate -radix binary /tb_top/dut/rv/RegWriteW
    add wave -noupdate -radix binary /tb_top/dut/rv/ForwardAE
    add wave -noupdate -radix binary /tb_top/dut/rv/ForwardBE
    add wave -noupdate -divider "Forwarded Operands"
    add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/SrcAE
    add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/WriteDataE
    add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/ALUResultM
    add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/ResultW
    configure wave -namecolwidth 240
    configure wave -valuecolwidth 100
    configure wave -signalnamewidth 1
}
onfinish stop
run -all
vcd flush
if {![batch_mode]} { wave zoom full }
