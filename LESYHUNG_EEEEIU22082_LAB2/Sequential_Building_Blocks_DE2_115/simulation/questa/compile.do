# compile.do - Compile all Lab 2 RTL (VHDL + Verilog), DE2-115 FPGA wrappers, and testbenches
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
    "$ROOT/src/bcd_counter_vhd.vhd"

puts "=== Compiling src/ Verilog RTL modules in dependency order ==="
vlog -work $WORK -lint \
    "$ROOT/src/hex7seg.v" \
    "$ROOT/src/alu4.v" \
    "$ROOT/src/d_latch.v" \
    "$ROOT/src/dff_async.v" \
    "$ROOT/src/dff_sync.v" \
    "$ROOT/src/reg_en.v" \
    "$ROOT/src/tick_gen.v" \
    "$ROOT/src/bcd_counter.v" \
    "$ROOT/src/knight_rider.v" \
    "$ROOT/src/lfsr8.v" \
    "$ROOT/src/bcd_down_counter.v" \
    "$ROOT/src/pwm8.v"

puts "=== Compiling fpga/ DE2-115 top-level modules ==="
vlog -work $WORK -lint \
    "$ROOT/fpga/lab2_ex1.v" \
    "$ROOT/fpga/lab2_ex2.v" \
    "$ROOT/fpga/lab2_ex3.v" \
    "$ROOT/fpga/lab2_ex4.v" \
    "$ROOT/fpga/lab2_ex5.v" \
    "$ROOT/fpga/lab2_ex6.v" \
    "$ROOT/fpga/lab2_bonus_countdown.v"

puts "=== Compiling tb/ VHDL and Verilog testbenches ==="
vcom -work $WORK -2008 \
    "$ROOT/tb/tb_bcd_counter_vhd.vhd"

vlog -work $WORK \
    "$ROOT/tb/tb_hex7seg.v" \
    "$ROOT/tb/tb_alu4.v" \
    "$ROOT/tb/tb_storage.v" \
    "$ROOT/tb/tb_tick_bcd.v" \
    "$ROOT/tb/tb_shift_lfsr.v" \
    "$ROOT/tb/tb_lab2_ex1.v" \
    "$ROOT/tb/tb_lab2_ex2.v" \
    "$ROOT/tb/tb_lab2_ex3.v" \
    "$ROOT/tb/tb_lab2_ex4.v" \
    "$ROOT/tb/tb_lab2_ex5.v" \
    "$ROOT/tb/tb_lab2_ex6.v" \
    "$ROOT/tb/tb_lab2_bonus.v"

puts "=== Compilation complete ==="
