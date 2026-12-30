# sim_decode_stage.do - Questa/ModelSim waveform simulation script
if {![file exists src/top.v] && [file exists ../src/top.v]} { cd .. }
if {![file exists modelsim/work]} { do modelsim/compile.do }
vsim -voptargs="+acc" work.tb_step3
vcd file results/modelsim/waveforms/decode_stage.vcd
vcd add -r /tb_step3/*
if {![batch_mode]} {
    add wave -noupdate -divider "Decode Datapath (Step 3)"
    add wave -noupdate -radix binary /tb_step3/clk
    add wave -noupdate -radix binary /tb_step3/reset
    add wave -noupdate -radix hexadecimal /tb_step3/PCD
    add wave -noupdate -radix hexadecimal /tb_step3/InstrD
    add wave -noupdate -radix unsigned /tb_step3/dut/Rs1D
    add wave -noupdate -radix unsigned /tb_step3/dut/Rs2D
    add wave -noupdate -radix hexadecimal /tb_step3/RD1D
    add wave -noupdate -radix hexadecimal /tb_step3/RD2D
    add wave -noupdate -radix hexadecimal /tb_step3/ImmExtD
    add wave -noupdate -divider "Decode Control Signals"
    add wave -noupdate -radix binary /tb_step3/ImmSrcD
    add wave -noupdate -radix binary /tb_step3/RegWriteD
    add wave -noupdate -radix binary /tb_step3/ALUSrcD
    add wave -noupdate -radix binary /tb_step3/MemWriteD
    add wave -noupdate -radix binary /tb_step3/ResultSrcD
    add wave -noupdate -radix binary /tb_step3/BranchD
    add wave -noupdate -radix binary /tb_step3/JumpD
    add wave -noupdate -radix binary /tb_step3/ALUControlD
    configure wave -namecolwidth 240
    configure wave -valuecolwidth 100
    configure wave -signalnamewidth 1
}
onfinish stop
run -all
vcd flush
if {![batch_mode]} { wave zoom full }
