# =============================================================================
# Group 2a (Lab 3): 32-Bit ALU (overflow-safe signed SLT)
# Generated for Questa Intel Starter FPGA Edition 2024.3 / ModelSim SE
# NOTE: Run from c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code
# =============================================================================
transcript on
set ROOT "c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code"
set WORK_DIR "$ROOT/results/modelsim/work/lab03_alu_regfile_tb_alu"
if {![file exists $WORK_DIR]} { vlib $WORK_DIR }
vmap work $WORK_DIR
vlog -work work  "$ROOT/src/alu.v" "$ROOT/tb/tb_alu.v"
vsim -voptargs="+acc" work.tb_alu
onerror {resume}
quietly WaveActivateNextPane {} 0
add wave -divider "ALU Ports"
add wave -noupdate -label "ALUControl f[2:0]" -radix binary /tb_alu/f
add wave -noupdate -radix hex /tb_alu/a
add wave -noupdate -radix hex /tb_alu/b
add wave -noupdate -radix hex /tb_alu/y
add wave -noupdate /tb_alu/zero
add wave -divider "ALU Internals (src/alu.v)"
add wave -noupdate -radix hex /tb_alu/dut/bb
add wave -noupdate -radix hex /tb_alu/dut/sum
add wave -noupdate -label "overflow v" -radix binary /tb_alu/dut/v
add wave -divider "Reference Check"
add wave -noupdate -label "expected" -radix hex /tb_alu/e
add wave -noupdate -label "vec_count" -radix unsigned /tb_alu/n
add wave -noupdate -radix unsigned /tb_alu/errors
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
run 20 ns
wave zoom full
