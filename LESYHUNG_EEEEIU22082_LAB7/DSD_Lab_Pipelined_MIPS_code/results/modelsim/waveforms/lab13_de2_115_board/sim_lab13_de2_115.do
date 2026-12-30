# =============================================================================
# Group 11 (Lab 13): Terasic DE2-115 Board Wrapper (tb_top_de2_115)
# Generated for Questa Intel Starter FPGA Edition 2024.3 / ModelSim SE
# NOTE: Run from c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code
# =============================================================================
transcript on
set ROOT "c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code"
set WORK_DIR "$ROOT/results/modelsim/work/lab13_de2_115_board_tb_top_de2_115"
if {![file exists $WORK_DIR]} { vlib $WORK_DIR }
vmap work $WORK_DIR
vlog -work work  "$ROOT/src/flopr.v" "$ROOT/src/flopenr.v" "$ROOT/src/floprc.v" "$ROOT/src/flopenrc.v" "$ROOT/src/mux2.v" "$ROOT/src/mux3.v" "$ROOT/src/adder.v" "$ROOT/src/sl2.v" "$ROOT/src/signext.v" "$ROOT/src/eqcmp.v" "$ROOT/src/regfile.v" "$ROOT/src/alu.v" "$ROOT/src/maindec.v" "$ROOT/src/aludec.v" "$ROOT/src/imem.v" "$ROOT/src/dmem.v" "$ROOT/src/controller.v" "$ROOT/src/hazard.v" "$ROOT/fpga/cpu_board.v" "$ROOT/fpga/mips_dbg.v" "$ROOT/fpga/datapath_dbg.v" "$ROOT/fpga/regfile_dbg.v" "$ROOT/fpga/dmem_dbg.v" "$ROOT/fpga/debounce.v" "$ROOT/fpga/hex7seg.v" "$ROOT/fpga/de2_115/top_de2_115.v" "$ROOT/fpga/de2_115/tb_top_de2_115.v"
vsim -voptargs="+acc" work.tb_top_de2_115
onerror {resume}
quietly WaveActivateNextPane {} 0
add wave -divider "DE2-115 Board Inputs"
add wave -noupdate /tb_top_de2_115/CLOCK_50
add wave -noupdate -radix binary /tb_top_de2_115/KEY
add wave -noupdate -radix hex /tb_top_de2_115/SW
add wave -divider "Internal cpu_board Signals"
add wave -noupdate /tb_top_de2_115/dut/board/reset
add wave -noupdate /tb_top_de2_115/dut/board/step
add wave -noupdate /tb_top_de2_115/dut/board/cpu_clk
add wave -noupdate -radix unsigned /tb_top_de2_115/dut/board/cycles
add wave -noupdate -radix hex /tb_top_de2_115/dut/board/pc
add wave -noupdate -radix hex /tb_top_de2_115/dut/board/instrd
add wave -noupdate -radix hex /tb_top_de2_115/dut/board/value
add wave -noupdate -radix binary /tb_top_de2_115/dut/board/hz
add wave -noupdate /tb_top_de2_115/dut/board/memwrite
add wave -noupdate /tb_top_de2_115/dut/board/done
add wave -divider "DE2-115 LEDs & 7-Segment Displays"
add wave -noupdate -radix binary /tb_top_de2_115/LEDR
add wave -noupdate -radix binary /tb_top_de2_115/LEDG
add wave -noupdate -radix binary /tb_top_de2_115/HEX7
add wave -noupdate -radix binary /tb_top_de2_115/HEX3
add wave -noupdate -radix binary /tb_top_de2_115/HEX0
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
