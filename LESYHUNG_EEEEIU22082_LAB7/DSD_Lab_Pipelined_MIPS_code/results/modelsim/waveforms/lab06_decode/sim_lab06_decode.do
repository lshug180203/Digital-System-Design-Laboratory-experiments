# =============================================================================
# Group 4 (Lab 6): Instruction Decode Stage
# Generated for Questa Intel Starter FPGA Edition 2024.3 / ModelSim SE
# NOTE: Run from c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code
# =============================================================================
transcript on
set ROOT "c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code"
set WORK_DIR "$ROOT/results/modelsim/work/lab06_decode_tb_lab06_decode"
if {![file exists $WORK_DIR]} { vlib $WORK_DIR }
vmap work $WORK_DIR
vlog -work work  "$ROOT/src/flopr.v" "$ROOT/src/flopenr.v" "$ROOT/src/floprc.v" "$ROOT/src/flopenrc.v" "$ROOT/src/mux2.v" "$ROOT/src/mux3.v" "$ROOT/src/adder.v" "$ROOT/src/sl2.v" "$ROOT/src/signext.v" "$ROOT/src/eqcmp.v" "$ROOT/src/regfile.v" "$ROOT/src/alu.v" "$ROOT/src/maindec.v" "$ROOT/src/aludec.v" "$ROOT/src/imem.v" "$ROOT/src/dmem.v" "$ROOT/steps/lab06_decode/decode.v" "$ROOT/tb/tb_lab06_decode.v"
vsim -voptargs="+acc" work.tb_lab06_decode
onerror {resume}
quietly WaveActivateNextPane {} 0
add wave -divider "Clock & Cycle"
add wave -noupdate /tb_lab06_decode/clk
add wave -noupdate /tb_lab06_decode/reset
add wave -noupdate -radix unsigned /tb_lab06_decode/cycle
add wave -divider "Fetch -> Decode Boundary"
add wave -noupdate -radix hex /tb_lab06_decode/PCF
add wave -noupdate -radix hex /tb_lab06_decode/InstrF
add wave -noupdate -radix hex /tb_lab06_decode/InstrD
add wave -noupdate -radix hex /tb_lab06_decode/PCPlus4D
add wave -divider "Decoded Fields & Operands"
add wave -noupdate -radix unsigned /tb_lab06_decode/rsD
add wave -noupdate -radix unsigned /tb_lab06_decode/rtD
add wave -noupdate -radix unsigned /tb_lab06_decode/rdD
add wave -noupdate -radix hex /tb_lab06_decode/RD1D
add wave -noupdate -radix hex /tb_lab06_decode/RD2D
add wave -noupdate -radix hex /tb_lab06_decode/SignImmD
add wave -divider "Verification"
add wave -noupdate -radix unsigned /tb_lab06_decode/errors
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
