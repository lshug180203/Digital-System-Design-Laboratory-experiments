# sim_alu.do - Questa/ModelSim waveform simulation script
if {![file exists src/top.v] && [file exists ../src/top.v]} { cd .. }
if {![file exists modelsim/work]} { do modelsim/compile.do }
vsim -voptargs="+acc" work.tb_alu
vcd file results/modelsim/waveforms/alu_operations.vcd
vcd add -r /tb_alu/*
if {![batch_mode]} {
    add wave -noupdate -divider "ALU Inputs & Outputs"
    add wave -noupdate -radix binary /tb_alu/dut/alucontrol
    add wave -noupdate -radix hexadecimal /tb_alu/dut/a
    add wave -noupdate -radix hexadecimal /tb_alu/dut/b
    add wave -noupdate -radix hexadecimal /tb_alu/dut/sum
    add wave -noupdate -radix binary /tb_alu/dut/v
    add wave -noupdate -radix hexadecimal /tb_alu/dut/result
    add wave -noupdate -radix binary /tb_alu/dut/zero
    configure wave -namecolwidth 240
    configure wave -valuecolwidth 100
    configure wave -signalnamewidth 1
}
onfinish stop
run -all
vcd flush
if {![batch_mode]} { wave zoom full }
