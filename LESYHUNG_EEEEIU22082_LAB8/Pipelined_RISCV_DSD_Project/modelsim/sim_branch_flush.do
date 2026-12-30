# sim_branch_flush.do - Questa/ModelSim waveform simulation script
if {![file exists src/top.v] && [file exists ../src/top.v]} { cd .. }
if {![file exists modelsim/work]} { do modelsim/compile.do }
vsim -voptargs="+acc" +dir=sim/t3_branch +trace work.tb_top
vcd file results/modelsim/waveforms/branch_flush.vcd
vcd add -r /tb_top/*
if {![batch_mode]} {
    add wave -noupdate -divider "Clock & Cycle"
    add wave -noupdate -radix binary /tb_top/clk
    add wave -noupdate -radix unsigned /tb_top/cycle
    add wave -noupdate -divider "Branch & Flush Control"
    add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/PCF
    add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/InstrD
    add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/PCE
    add wave -noupdate -radix binary /tb_top/dut/rv/dp/ZeroE
    add wave -noupdate -radix binary /tb_top/dut/rv/dp/PCSrcE
    add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/PCTargetE
    add wave -noupdate -radix binary /tb_top/dut/rv/FlushD
    add wave -noupdate -radix binary /tb_top/dut/rv/FlushE
    configure wave -namecolwidth 240
    configure wave -valuecolwidth 100
    configure wave -signalnamewidth 1
}
onfinish stop
run -all
vcd flush
if {![batch_mode]} { wave zoom full }
