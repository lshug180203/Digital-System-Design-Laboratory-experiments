# sim_complete_processor.do - Questa/ModelSim waveform simulation script
if {![file exists src/top.v] && [file exists ../src/top.v]} { cd .. }
if {![file exists modelsim/work]} { do modelsim/compile.do }
vsim -voptargs="+acc" +dir=sim/riscvtest +trace work.tb_top
vcd file results/modelsim/waveforms/complete_processor.vcd
vcd add -r /tb_top/*
if {![batch_mode]} { do modelsim/wave.do }
onfinish stop
run -all
vcd flush
if {![batch_mode]} { wave zoom full }
