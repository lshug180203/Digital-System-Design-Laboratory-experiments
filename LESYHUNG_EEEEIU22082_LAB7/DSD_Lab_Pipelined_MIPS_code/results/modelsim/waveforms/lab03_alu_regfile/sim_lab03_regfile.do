# =============================================================================
# Group 2b (Lab 3): Register File (falling-edge write, same-cycle read)
# Generated for Questa Intel Starter FPGA Edition 2024.3 / ModelSim SE
# NOTE: Run from c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code
# =============================================================================
transcript on
set ROOT "c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code"
set WORK_DIR "$ROOT/results/modelsim/work/lab03_alu_regfile_tb_regfile"
if {![file exists $WORK_DIR]} { vlib $WORK_DIR }
vmap work $WORK_DIR
vlog -work work  "$ROOT/src/regfile.v" "$ROOT/tb/tb_regfile.v"
vsim -voptargs="+acc" work.tb_regfile
onerror {resume}
quietly WaveActivateNextPane {} 0
add wave -divider "Clock & Write Port"
add wave -noupdate /tb_regfile/clk
add wave -noupdate /tb_regfile/we3
add wave -noupdate -label "wa3" -radix unsigned /tb_regfile/a3
add wave -noupdate -radix hex /tb_regfile/wd3
add wave -divider "Combinational Read Ports"
add wave -noupdate -label "ra1" -radix unsigned /tb_regfile/a1
add wave -noupdate -radix hex /tb_regfile/rd1
add wave -noupdate -label "ra2" -radix unsigned /tb_regfile/a2
add wave -noupdate -radix hex /tb_regfile/rd2
add wave -divider "Verification"
add wave -noupdate -radix unsigned /tb_regfile/errors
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
