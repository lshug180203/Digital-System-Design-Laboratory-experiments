# sim_controller_pipeline.do - Questa/ModelSim waveform simulation script (Lab 5 / Figure 15)
if {![file exists src/top.v] && [file exists ../src/top.v]} { cd .. }
if {![file exists modelsim/work]} { do modelsim/compile.do }
vsim -voptargs="+acc" work.tb_controller
vcd file results/modelsim/waveforms/controller_pipeline.vcd
vcd add -r /tb_controller/*
if {![batch_mode]} {
    add wave -noupdate -divider "Clock, Reset & Cycle"
    add wave -noupdate -radix binary /tb_controller/clk
    add wave -noupdate -radix binary /tb_controller/reset
    add wave -noupdate -radix unsigned /tb_controller/cycle
    add wave -noupdate -radix binary /tb_controller/FlushE
    add wave -noupdate -radix binary /tb_controller/ZeroE
    add wave -noupdate -divider "Stage Instructions"
    add wave -noupdate -radix hexadecimal /tb_controller/instrD
    add wave -noupdate -radix ascii /tb_controller/nD
    add wave -noupdate -radix ascii /tb_controller/nE
    add wave -noupdate -radix ascii /tb_controller/nM
    add wave -noupdate -radix ascii /tb_controller/nW
    add wave -noupdate -divider "Decode Control"
    add wave -noupdate -radix binary /tb_controller/ImmSrcD
    add wave -noupdate -divider "Execute Control"
    add wave -noupdate -radix binary /tb_controller/ALUControlE
    add wave -noupdate -radix binary /tb_controller/ALUSrcE
    add wave -noupdate -radix binary /tb_controller/ResultSrcE0
    add wave -noupdate -radix binary /tb_controller/PCSrcE
    add wave -noupdate -divider "Memory Control"
    add wave -noupdate -radix binary /tb_controller/MemWriteM
    add wave -noupdate -radix binary /tb_controller/RegWriteM
    add wave -noupdate -divider "Writeback Control"
    add wave -noupdate -radix binary /tb_controller/RegWriteW
    add wave -noupdate -radix binary /tb_controller/ResultSrcW
    configure wave -namecolwidth 240
    configure wave -valuecolwidth 100
    configure wave -signalnamewidth 1
    configure wave -timelineunits ns
}
onfinish stop
run -all
vcd flush
if {![batch_mode]} {
    WaveRestoreCursors {{Cursor 1} {100 ns} 0}
    wave zoom full
}
