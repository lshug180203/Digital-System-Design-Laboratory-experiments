# sim_pipeline_registers.do - Questa/ModelSim waveform simulation script
if {![file exists src/top.v] && [file exists ../src/top.v]} { cd .. }
if {![file exists modelsim/work]} { do modelsim/compile.do }
vsim -voptargs="+acc" work.tb_flops
vcd file results/modelsim/waveforms/pipeline_registers.vcd
vcd add -r /tb_flops/*
if {![batch_mode]} {
    add wave -noupdate -divider "Clock & Controls"
    add wave -noupdate -radix binary /tb_flops/clk
    add wave -noupdate -radix binary /tb_flops/reset
    add wave -noupdate -radix binary /tb_flops/en
    add wave -noupdate -radix binary /tb_flops/clear
    add wave -noupdate -radix hexadecimal /tb_flops/d
    add wave -noupdate -divider "Register Outputs (q)"
    add wave -noupdate -radix hexadecimal /tb_flops/u_r/q
    add wave -noupdate -radix hexadecimal /tb_flops/u_en/q
    add wave -noupdate -radix hexadecimal /tb_flops/u_rc/q
    add wave -noupdate -radix hexadecimal /tb_flops/u_enc/q
    configure wave -namecolwidth 240
    configure wave -valuecolwidth 100
    configure wave -signalnamewidth 1
}
onfinish stop
run -all
vcd flush
if {![batch_mode]} { wave zoom full }
