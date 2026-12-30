# =============================================================================
# Group 9b (Lab 11): Directed Hazard Unit Testbench (tb_hazard)
# Generated for Questa Intel Starter FPGA Edition 2024.3 / ModelSim SE
# NOTE: Run from c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code
# =============================================================================
transcript on
set ROOT "c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code"
set WORK_DIR "$ROOT/results/modelsim/work/lab11_branch_jump_tb_hazard"
if {![file exists $WORK_DIR]} { vlib $WORK_DIR }
vmap work $WORK_DIR
vlog -work work  "$ROOT/src/hazard.v" "$ROOT/tb/tb_hazard.v"
vsim -voptargs="+acc" work.tb_hazard
onerror {resume}
quietly WaveActivateNextPane {} 0
add wave -divider "Inputs"
add wave -noupdate -radix unsigned /tb_hazard/rsD
add wave -noupdate -radix unsigned /tb_hazard/rtD
add wave -noupdate -radix unsigned /tb_hazard/rsE
add wave -noupdate -radix unsigned /tb_hazard/rtE
add wave -noupdate -radix unsigned /tb_hazard/WriteRegE
add wave -noupdate -radix unsigned /tb_hazard/WriteRegM
add wave -noupdate -radix unsigned /tb_hazard/WriteRegW
add wave -noupdate /tb_hazard/BranchD
add wave -noupdate /tb_hazard/PCSrcD
add wave -noupdate /tb_hazard/JumpD
add wave -divider "Outputs"
add wave -noupdate -radix binary /tb_hazard/FAE
add wave -noupdate -radix binary /tb_hazard/FBE
add wave -noupdate /tb_hazard/FAD
add wave -noupdate /tb_hazard/FBD
add wave -noupdate /tb_hazard/StallF
add wave -noupdate /tb_hazard/StallD
add wave -noupdate /tb_hazard/FlushE
add wave -noupdate /tb_hazard/FlushD
add wave -noupdate -radix unsigned /tb_hazard/errors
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
