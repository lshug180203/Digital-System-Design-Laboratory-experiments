# sim_fetch_stage.do - Questa/ModelSim waveform simulation script
if {![file exists src/top.v] && [file exists ../src/top.v]} { cd .. }
if {![file exists modelsim/work]} { do modelsim/compile.do }
vsim -voptargs="+acc" work.tb_step1
vcd file results/modelsim/waveforms/fetch_stage.vcd
vcd add -r /tb_step1/*
if {![batch_mode]} {
    add wave -noupdate -divider "Fetch Stage (Step 1)"
    add wave -noupdate -radix binary /tb_step1/clk
    add wave -noupdate -radix binary /tb_step1/reset
    add wave -noupdate -radix binary /tb_step1/PCSrcE
    add wave -noupdate -radix hexadecimal /tb_step1/PCTargetE
    add wave -noupdate -radix hexadecimal /tb_step1/dut/PCNextF
    add wave -noupdate -radix hexadecimal /tb_step1/PCF
    add wave -noupdate -radix hexadecimal /tb_step1/PCPlus4F
    add wave -noupdate -radix hexadecimal /tb_step1/InstrF
    configure wave -namecolwidth 240
    configure wave -valuecolwidth 100
    configure wave -signalnamewidth 1
}
onfinish stop
run -all
vcd flush
if {![batch_mode]} { wave zoom full }
