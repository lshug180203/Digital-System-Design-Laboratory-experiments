# =============================================================================
# Group 5 (Lab 7): Execute Stage + Pipelined Control
# Generated for Questa Intel Starter FPGA Edition 2024.3 / ModelSim SE
# NOTE: Run from c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code
# =============================================================================
transcript on
set ROOT "c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code"
set WORK_DIR "$ROOT/results/modelsim/work/lab07_execute_tb_lab07_execute"
if {![file exists $WORK_DIR]} { vlib $WORK_DIR }
vmap work $WORK_DIR
vlog -work work  "$ROOT/src/flopr.v" "$ROOT/src/flopenr.v" "$ROOT/src/floprc.v" "$ROOT/src/flopenrc.v" "$ROOT/src/mux2.v" "$ROOT/src/mux3.v" "$ROOT/src/adder.v" "$ROOT/src/sl2.v" "$ROOT/src/signext.v" "$ROOT/src/eqcmp.v" "$ROOT/src/regfile.v" "$ROOT/src/alu.v" "$ROOT/src/maindec.v" "$ROOT/src/aludec.v" "$ROOT/src/imem.v" "$ROOT/src/dmem.v" "$ROOT/steps/lab07_execute/execute.v" "$ROOT/tb/tb_lab07_execute.v"
vsim -voptargs="+acc" work.tb_lab07_execute
onerror {resume}
quietly WaveActivateNextPane {} 0
add wave -divider "Clock & Cycle"
add wave -noupdate /tb_lab07_execute/clk
add wave -noupdate /tb_lab07_execute/reset
add wave -noupdate -radix unsigned /tb_lab07_execute/cycle
add wave -divider "Pipeline Context"
add wave -noupdate -radix hex /tb_lab07_execute/PCF
add wave -noupdate -radix hex /tb_lab07_execute/InstrD
add wave -divider "Execute Stage Datapath"
add wave -noupdate -radix hex /tb_lab07_execute/RD1E
add wave -noupdate -radix hex /tb_lab07_execute/RD2E
add wave -noupdate -radix hex /tb_lab07_execute/SignImmE
add wave -noupdate -radix hex /tb_lab07_execute/SrcBE
add wave -noupdate -radix hex /tb_lab07_execute/ALUOutE
add wave -noupdate /tb_lab07_execute/dut/ZeroE
add wave -noupdate -radix unsigned /tb_lab07_execute/WriteRegE
add wave -divider "Execute Stage Control"
add wave -noupdate -radix binary /tb_lab07_execute/ALUControlE
add wave -noupdate /tb_lab07_execute/ALUSrcE
add wave -noupdate /tb_lab07_execute/RegDstE
add wave -noupdate /tb_lab07_execute/RegWriteE
add wave -noupdate /tb_lab07_execute/MemtoRegE
add wave -noupdate /tb_lab07_execute/MemWriteE
add wave -noupdate -radix unsigned /tb_lab07_execute/errors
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
