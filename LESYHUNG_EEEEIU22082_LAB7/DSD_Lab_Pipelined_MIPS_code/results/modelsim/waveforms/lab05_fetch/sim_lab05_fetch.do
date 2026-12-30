# =============================================================================
# Group 3 (Lab 5): Instruction Fetch Stage
# Generated for Questa Intel Starter FPGA Edition 2024.3 / ModelSim SE
# NOTE: Run from c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code
# =============================================================================
transcript on
set ROOT "c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code"
set WORK_DIR "$ROOT/results/modelsim/work/lab05_fetch_tb_lab05_fetch"
if {![file exists $WORK_DIR]} { vlib $WORK_DIR }
vmap work $WORK_DIR
vlog -work work  "$ROOT/src/flopr.v" "$ROOT/src/flopenr.v" "$ROOT/src/floprc.v" "$ROOT/src/flopenrc.v" "$ROOT/src/mux2.v" "$ROOT/src/mux3.v" "$ROOT/src/adder.v" "$ROOT/src/sl2.v" "$ROOT/src/signext.v" "$ROOT/src/eqcmp.v" "$ROOT/src/regfile.v" "$ROOT/src/alu.v" "$ROOT/src/maindec.v" "$ROOT/src/aludec.v" "$ROOT/src/imem.v" "$ROOT/src/dmem.v" "$ROOT/steps/lab05_fetch/fetch.v" "$ROOT/tb/tb_lab05_fetch.v"
vsim -voptargs="+acc" work.tb_lab05_fetch
onerror {resume}
quietly WaveActivateNextPane {} 0
add wave -divider "Clock & Cycle"
add wave -noupdate /tb_lab05_fetch/clk
add wave -noupdate /tb_lab05_fetch/reset
add wave -noupdate -radix unsigned /tb_lab05_fetch/cycle
add wave -divider "Fetch Stage Signals"
add wave -noupdate -radix hex /tb_lab05_fetch/PCF
add wave -noupdate -label "imem_addr PCF[7:2]" -radix unsigned /tb_lab05_fetch/dut/imem/a
add wave -noupdate -radix hex /tb_lab05_fetch/InstrF
add wave -noupdate -radix hex /tb_lab05_fetch/PCPlus4F
add wave -divider "Verification"
add wave -noupdate -radix unsigned /tb_lab05_fetch/errors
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
