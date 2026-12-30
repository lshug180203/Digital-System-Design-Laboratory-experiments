# =============================================================================
# Group 6 (Lab 8): Memory & Writeback Stages (nohazard.asm)
# Generated for Questa Intel Starter FPGA Edition 2024.3 / ModelSim SE
# NOTE: Run from c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code
# =============================================================================
transcript on
set ROOT "c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code"
set WORK_DIR "$ROOT/results/modelsim/work/lab08_memwb_tb_lab"
if {![file exists $WORK_DIR]} { vlib $WORK_DIR }
vmap work $WORK_DIR
vlog -work work +define+LAB8 "$ROOT/src/flopr.v" "$ROOT/src/flopenr.v" "$ROOT/src/floprc.v" "$ROOT/src/flopenrc.v" "$ROOT/src/mux2.v" "$ROOT/src/mux3.v" "$ROOT/src/adder.v" "$ROOT/src/sl2.v" "$ROOT/src/signext.v" "$ROOT/src/eqcmp.v" "$ROOT/src/regfile.v" "$ROOT/src/alu.v" "$ROOT/src/maindec.v" "$ROOT/src/aludec.v" "$ROOT/src/imem.v" "$ROOT/src/dmem.v" "$ROOT/src/controller.v" "$ROOT/src/top.v" "$ROOT/steps/lab08_memwb/datapath.v" "$ROOT/steps/lab08_memwb/mips.v" "$ROOT/tb/tb_lab.v"
vsim -voptargs="+acc" work.tb_lab +dir=sim/nohazard +trace
onerror {resume}
quietly WaveActivateNextPane {} 0
add wave -divider "Clock & Cycle"
add wave -noupdate /tb_lab/clk
add wave -noupdate /tb_lab/reset
add wave -noupdate -radix unsigned /tb_lab/cycle
add wave -divider "Pipeline Instructions"
add wave -noupdate -radix hex /tb_lab/dut/PCF
add wave -noupdate -radix hex /tb_lab/dut/InstrF
add wave -noupdate -radix hex /tb_lab/dut/mips/dp/InstrD
add wave -noupdate -label "instrE (tb shadow)" -radix hex /tb_lab/instrE
add wave -noupdate -label "instrM (tb shadow)" -radix hex /tb_lab/instrM
add wave -noupdate -label "instrW (tb shadow)" -radix hex /tb_lab/instrW
add wave -divider "Memory & Writeback"
add wave -noupdate -radix hex /tb_lab/dut/mips/dp/ALUOutE
add wave -noupdate -radix hex /tb_lab/dut/mips/ALUOutM
add wave -noupdate -radix hex /tb_lab/dut/mips/WriteDataM
add wave -noupdate /tb_lab/dut/mips/MemWriteM
add wave -noupdate -radix hex /tb_lab/dut/ReadDataM
add wave -noupdate -radix hex /tb_lab/dut/mips/dp/ResultW
add wave -noupdate /tb_lab/dut/mips/RegWriteW
add wave -noupdate -radix unsigned /tb_lab/dut/mips/dp/WriteRegW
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
