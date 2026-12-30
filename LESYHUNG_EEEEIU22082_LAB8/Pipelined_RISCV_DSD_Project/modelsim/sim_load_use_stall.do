# sim_load_use_stall.do - Questa/ModelSim waveform simulation script
if {![file exists src/top.v] && [file exists ../src/top.v]} { cd .. }
if {![file exists modelsim/work]} { do modelsim/compile.do }
vsim -voptargs="+acc" +dir=sim/t2_lwstall +trace work.tb_top
vcd file results/modelsim/waveforms/load_use_stall.vcd
vcd add -r /tb_top/*
if {![batch_mode]} {
    add wave -noupdate -divider "Clock & Cycle"
    add wave -noupdate -radix binary /tb_top/clk
    add wave -noupdate -radix unsigned /tb_top/cycle
    add wave -noupdate -divider "Load-Use Stall Signals"
    add wave -noupdate -radix binary /tb_top/dut/rv/ResultSrcE0
    add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/RdE
    add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/Rs1D
    add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/Rs2D
    add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/Rs1E
    add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/Rs2E
    add wave -noupdate -radix binary /tb_top/dut/rv/StallF
    add wave -noupdate -radix binary /tb_top/dut/rv/StallD
    add wave -noupdate -radix binary /tb_top/dut/rv/FlushE
    add wave -noupdate -radix binary /tb_top/dut/rv/ForwardAE
    add wave -noupdate -radix binary /tb_top/dut/rv/ForwardBE
    configure wave -namecolwidth 240
    configure wave -valuecolwidth 100
    configure wave -signalnamewidth 1
}
onfinish stop
run -all
vcd flush
if {![batch_mode]} { wave zoom full }
