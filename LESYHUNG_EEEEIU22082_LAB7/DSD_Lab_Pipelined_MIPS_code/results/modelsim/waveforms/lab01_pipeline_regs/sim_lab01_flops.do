# =============================================================================
# Group 1 (Lab 1): Pipeline Registers (flopr, flopenr, floprc, flopenrc)
# Generated for Questa Intel Starter FPGA Edition 2024.3 / ModelSim SE
# NOTE: Run from c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code
# =============================================================================
transcript on
set ROOT "c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code"
set WORK_DIR "$ROOT/results/modelsim/work/lab01_pipeline_regs_tb_flops"
if {![file exists $WORK_DIR]} { vlib $WORK_DIR }
vmap work $WORK_DIR
vlog -work work  "$ROOT/src/flopr.v" "$ROOT/src/flopenr.v" "$ROOT/src/floprc.v" "$ROOT/src/flopenrc.v" "$ROOT/tb/tb_flops.v"
vsim -voptargs="+acc" work.tb_flops
onerror {resume}
quietly WaveActivateNextPane {} 0
add wave -divider "Clock & Control"
add wave -noupdate /tb_flops/clk
add wave -noupdate /tb_flops/reset
add wave -noupdate /tb_flops/en
add wave -noupdate /tb_flops/clear
add wave -noupdate -radix hex /tb_flops/d
add wave -divider "Register Outputs"
add wave -noupdate -label "q_r (flopr)" -radix hex /tb_flops/q_r
add wave -noupdate -label "q_en (flopenr)" -radix hex /tb_flops/q_en
add wave -noupdate -label "q_rc (floprc)" -radix hex /tb_flops/q_rc
add wave -noupdate -label "q_enc (flopenrc)" -radix hex /tb_flops/q_enc
add wave -divider "Verification"
add wave -noupdate -radix unsigned /tb_flops/errors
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
