# compile.do - Compile all Lab 3 RTL (VHDL + Verilog), DE2-115 FPGA wrappers, and testbenches
# Usage: run from simulation/questa/ via: vsim -c -do "do compile.do; quit -f"

set QDIR [file normalize [pwd]]
set ROOT [file normalize "$QDIR/../.."]
set WORK "$QDIR/work"

if {[file exists $WORK]} {
    vdel -lib $WORK -all
}
vlib $WORK
vmap work $WORK

puts "=== Compiling src/ VHDL module first (mixed-language dependency) ==="
vcom -work $WORK -2008 \
    "$ROOT/src/seq1011_moore_vhd.vhd"

puts "=== Compiling src/ Verilog RTL modules in dependency order ==="
vlog -work $WORK -lint \
    "$ROOT/src/hex7seg.v" \
    "$ROOT/src/tick_gen.v" \
    "$ROOT/src/key_pulse.v" \
    "$ROOT/src/seq1011_moore.v" \
    "$ROOT/src/seq1011_mealy.v" \
    "$ROOT/src/tl_timer.v" \
    "$ROOT/src/tl_fsm.v" \
    "$ROOT/src/msg_rom.v" \
    "$ROOT/src/scroller.v" \
    "$ROOT/src/ram16x8.v" \
    "$ROOT/src/recorder.v" \
    "$ROOT/src/sw_debounce.v" \
    "$ROOT/src/combo_lock.v"

puts "=== Compiling fpga/ DE2-115 top-level modules ==="
vlog -work $WORK -lint \
    "$ROOT/fpga/lab3_ex1.v" \
    "$ROOT/fpga/lab3_ex2.v" \
    "$ROOT/fpga/lab3_ex2_vhd_top.v" \
    "$ROOT/fpga/lab3_ex3.v" \
    "$ROOT/fpga/lab3_ex4.v" \
    "$ROOT/fpga/lab3_ex5.v" \
    "$ROOT/fpga/lab3_bonus_lock.v"

puts "=== Compiling tb/ VHDL and Verilog testbenches ==="
vcom -work $WORK -2008 \
    "$ROOT/tb/tb_seq1011_moore_vhd.vhd"

vlog -work $WORK \
    "$ROOT/tb/tb_key_pulse.v" \
    "$ROOT/tb/tb_seq1011.v" \
    "$ROOT/tb/tb_tl_unit.v" \
    "$ROOT/tb/tb_rom_scroller.v" \
    "$ROOT/tb/tb_ram_recorder.v" \
    "$ROOT/tb/tb_lab3_ex1.v" \
    "$ROOT/tb/tb_lab3_ex2.v" \
    "$ROOT/tb/tb_lab3_ex2_vhd.v" \
    "$ROOT/tb/tb_lab3_ex3.v" \
    "$ROOT/tb/tb_lab3_ex4.v" \
    "$ROOT/tb/tb_lab3_ex5.v" \
    "$ROOT/tb/tb_lab3_bonus.v"

puts "=== Compilation complete ==="
