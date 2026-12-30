# sim_execute_stage.do - Questa/ModelSim waveform simulation script
if {![file exists src/top.v] && [file exists ../src/top.v]} { cd .. }
if {![file exists modelsim/work]} { do modelsim/compile.do }
vsim -voptargs="+acc" work.tb_step4
vcd file results/modelsim/waveforms/execute_stage.vcd
vcd add -r /tb_step4/*
if {![batch_mode]} {
    add wave -noupdate -divider "Execute Stage (Step 4)"
    add wave -noupdate -radix binary /tb_step4/clk
    add wave -noupdate -radix binary /tb_step4/reset
    add wave -noupdate -radix hexadecimal /tb_step4/PCF
    add wave -noupdate -radix hexadecimal /tb_step4/PCE
    add wave -noupdate -radix hexadecimal /tb_step4/SrcAE
    add wave -noupdate -radix hexadecimal /tb_step4/SrcBE
    add wave -noupdate -radix binary /tb_step4/ALUControlE
    add wave -noupdate -radix hexadecimal /tb_step4/ALUResultE
    add wave -noupdate -radix binary /tb_step4/ZeroE
    add wave -noupdate -radix hexadecimal /tb_step4/PCTargetE
    add wave -noupdate -radix binary /tb_step4/PCSrcE
    configure wave -namecolwidth 240
    configure wave -valuecolwidth 100
    configure wave -signalnamewidth 1
}
onfinish stop
run -all
vcd flush
if {![batch_mode]} { wave zoom full }
