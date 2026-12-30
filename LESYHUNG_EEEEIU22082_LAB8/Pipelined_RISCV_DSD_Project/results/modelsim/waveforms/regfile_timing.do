# sim_regfile_timing.do - Questa/ModelSim waveform simulation script (Lab 4 / Figure 14)
if {![file exists src/top.v] && [file exists ../src/top.v]} { cd .. }
if {![file exists modelsim/work]} { do modelsim/compile.do }
vsim -voptargs="+acc" work.tb_regfile
vcd file results/modelsim/waveforms/regfile_timing.vcd
vcd add -r /tb_regfile/*
if {![batch_mode]} {
    add wave -noupdate -divider "Clock & Write Control"
    add wave -noupdate -radix binary /tb_regfile/clk
    add wave -noupdate -radix binary /tb_regfile/we3
    add wave -noupdate -radix unsigned /tb_regfile/a3
    add wave -noupdate -radix hexadecimal /tb_regfile/wd3
    add wave -noupdate -divider "Combinational Read Ports"
    add wave -noupdate -radix unsigned /tb_regfile/a1
    add wave -noupdate -radix hexadecimal /tb_regfile/rd1
    add wave -noupdate -radix unsigned /tb_regfile/a2
    add wave -noupdate -radix hexadecimal /tb_regfile/rd2
    configure wave -namecolwidth 240
    configure wave -valuecolwidth 110
    configure wave -signalnamewidth 1
    configure wave -timelineunits ns
}
onfinish stop
run -all
vcd flush
if {![batch_mode]} {
    WaveRestoreCursors {{Cursor 1} {340 ns} 0}
    wave zoom range 315ns 360ns
}
