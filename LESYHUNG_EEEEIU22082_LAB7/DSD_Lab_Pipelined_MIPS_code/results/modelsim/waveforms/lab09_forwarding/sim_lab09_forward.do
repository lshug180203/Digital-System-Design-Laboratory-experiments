# =============================================================================
# Group 7 (Lab 9): Data Forwarding (forward.asm)
# Generated for Questa Intel Starter FPGA Edition 2024.3 / ModelSim SE
# NOTE: Run from c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code
# =============================================================================
transcript on
set ROOT "c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code"
set WORK_DIR "$ROOT/results/modelsim/work/lab09_forwarding_tb_lab"
if {![file exists $WORK_DIR]} { vlib $WORK_DIR }
vmap work $WORK_DIR
vlog -work work +define+LAB9 "$ROOT/src/flopr.v" "$ROOT/src/flopenr.v" "$ROOT/src/floprc.v" "$ROOT/src/flopenrc.v" "$ROOT/src/mux2.v" "$ROOT/src/mux3.v" "$ROOT/src/adder.v" "$ROOT/src/sl2.v" "$ROOT/src/signext.v" "$ROOT/src/eqcmp.v" "$ROOT/src/regfile.v" "$ROOT/src/alu.v" "$ROOT/src/maindec.v" "$ROOT/src/aludec.v" "$ROOT/src/imem.v" "$ROOT/src/dmem.v" "$ROOT/src/controller.v" "$ROOT/src/top.v" "$ROOT/steps/lab09_forward/datapath.v" "$ROOT/steps/lab09_forward/hazard.v" "$ROOT/steps/lab09_forward/mips.v" "$ROOT/tb/tb_lab.v"
vsim -voptargs="+acc" work.tb_lab +dir=sim/forward +trace
onerror {resume}
quietly WaveActivateNextPane {} 0
add wave -divider "Clock & Instructions"
add wave -noupdate /tb_lab/clk
add wave -noupdate /tb_lab/reset
add wave -noupdate -radix unsigned /tb_lab/cycle
add wave -noupdate -radix hex /tb_lab/dut/PCF
add wave -noupdate -radix hex /tb_lab/dut/mips/dp/InstrD
add wave -noupdate -label "instrE (tb shadow)" -radix hex /tb_lab/instrE
add wave -noupdate -label "instrM (tb shadow)" -radix hex /tb_lab/instrM
add wave -noupdate -label "instrW (tb shadow)" -radix hex /tb_lab/instrW
add wave -divider "Forwarding Controls & Operands"
add wave -noupdate -radix binary /tb_lab/dut/mips/h/ForwardAE
add wave -noupdate -radix binary /tb_lab/dut/mips/h/ForwardBE
add wave -noupdate -radix unsigned /tb_lab/dut/mips/dp/rsE
add wave -noupdate -radix unsigned /tb_lab/dut/mips/dp/rtE
add wave -noupdate -radix unsigned /tb_lab/dut/mips/dp/WriteRegM
add wave -noupdate -radix unsigned /tb_lab/dut/mips/dp/WriteRegW
add wave -noupdate -radix hex /tb_lab/dut/mips/dp/SrcAE
add wave -noupdate -radix hex /tb_lab/dut/mips/dp/SrcBE
add wave -noupdate -radix hex /tb_lab/dut/mips/dp/ALUOutE
add wave -noupdate -radix hex /tb_lab/dut/mips/ALUOutM
add wave -noupdate -radix hex /tb_lab/dut/mips/dp/ResultW
TreeUpdate [SetDefaultTree]
configure wave -namecolwidth 260
configure wave -valuecolwidth 110
configure wave -justifyvalue left
configure wave -signalnamewidth 1
configure wave -snapdistance 10
configure wave -datasetprefix 0
configure wave -rowmargin 4
configure wave -childrowmargin 2
configure wave -gridoffset 0
configure wave -gridperiod 1
configure wave -griddelta 40
configure wave -timeline 0
configure wave -timelineunits ns
update
run -all
wave zoom full
