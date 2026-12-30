# sim_memory_writeback.do - Questa/ModelSim waveform simulation script
if {![file exists src/top.v] && [file exists ../src/top.v]} { cd .. }
if {![file exists modelsim/work]} { do modelsim/compile.do }
vsim -voptargs="+acc" +dir=sim/riscvtest +trace work.tb_top
vcd file results/modelsim/waveforms/memory_writeback.vcd
vcd add -r /tb_top/*
if {![batch_mode]} {
    add wave -noupdate -divider "Clock & Cycle"
    add wave -noupdate -radix binary /tb_top/clk
    add wave -noupdate -radix binary /tb_top/reset
    add wave -noupdate -radix unsigned /tb_top/cycle
    add wave -noupdate -divider "Memory Stage"
    add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/ALUResultM
    add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/WriteDataM
    add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/ReadDataM
    add wave -noupdate -radix binary /tb_top/dut/rv/dp/MemWriteM
    add wave -noupdate -divider "Writeback Stage"
    add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/ResultW
    add wave -noupdate -radix binary /tb_top/dut/rv/dp/RegWriteW
    add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/RdW
    configure wave -namecolwidth 240
    configure wave -valuecolwidth 100
    configure wave -signalnamewidth 1
}
onfinish stop
run -all
vcd flush
if {![batch_mode]} { wave zoom full }
