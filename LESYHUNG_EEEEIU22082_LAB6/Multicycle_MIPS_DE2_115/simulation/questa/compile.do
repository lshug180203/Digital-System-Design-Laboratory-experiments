# compile.do - Compile all Multicycle MIPS RTL, FPGA wrappers, and testbenches
# Usage: run from simulation/questa/ via: vsim -c -do "do compile.do; quit -f"

set QDIR [file normalize [pwd]]
set ROOT [file normalize "$QDIR/../.."]
set WORK "$QDIR/work"

if {[file exists $WORK]} {
    vdel -lib $WORK -all
}
vlib $WORK
vmap work $WORK

puts "=== Compiling src/ RTL modules in dependency order ==="
vlog -work $WORK -lint \
    "$ROOT/src/mux2.v" \
    "$ROOT/src/mux3.v" \
    "$ROOT/src/mux4.v" \
    "$ROOT/src/signext.v" \
    "$ROOT/src/sl2.v" \
    "$ROOT/src/flopr.v" \
    "$ROOT/src/flopenr.v" \
    "$ROOT/src/alu.v" \
    "$ROOT/src/aludec.v" \
    "$ROOT/src/regfile.v" \
    "$ROOT/src/mem.v" \
    "$ROOT/src/dp_fetch.v" \
    "$ROOT/src/dp_rtype.v" \
    "$ROOT/src/dp_mem.v" \
    "$ROOT/src/datapath.v" \
    "$ROOT/src/maindec.v" \
    "$ROOT/src/controller.v" \
    "$ROOT/src/mips.v" \
    "$ROOT/src/top.v"

puts "=== Compiling fpga/ modules ==="
vlog -work $WORK -lint \
    "$ROOT/fpga/hex7seg.v" \
    "$ROOT/fpga/debounce.v" \
    "$ROOT/fpga/regfile_dbg.v" \
    "$ROOT/fpga/mem_dbg.v" \
    "$ROOT/fpga/datapath_dbg.v" \
    "$ROOT/fpga/mips_dbg.v" \
    "$ROOT/fpga/cpu_board.v" \
    "$ROOT/fpga/lab_demos.v" \
    "$ROOT/fpga/top_de2_115.v" \
    "$ROOT/fpga/top_de2_115_lab.v"

puts "=== Compiling tb/ testbenches ==="
vlog -work $WORK +incdir+$ROOT/tb \
    "$ROOT/tb/mips_monitor.v" \
    "$ROOT/tb/tb_hex7seg_debounce.v" \
    "$ROOT/tb/tb_mux2.v" \
    "$ROOT/tb/tb_mux3.v" \
    "$ROOT/tb/tb_mux4.v" \
    "$ROOT/tb/tb_signext_sl2.v" \
    "$ROOT/tb/tb_flopr.v" \
    "$ROOT/tb/tb_flopenr.v" \
    "$ROOT/tb/tb_alu.v" \
    "$ROOT/tb/tb_aludec.v" \
    "$ROOT/tb/tb_regfile.v" \
    "$ROOT/tb/tb_mem.v" \
    "$ROOT/tb/tb_dp_fetch.v" \
    "$ROOT/tb/tb_dp_rtype.v" \
    "$ROOT/tb/tb_dp_mem.v" \
    "$ROOT/tb/tb_dp_full.v" \
    "$ROOT/tb/tb_maindec_manual.v" \
    "$ROOT/tb/tb_maindec.v" \
    "$ROOT/tb/tb_controller.v" \
    "$ROOT/tb/tb_top_manual.v" \
    "$ROOT/tb/tb_top.v" \
    "$ROOT/tb/tb_lab_demos.v" \
    "$ROOT/tb/tb_cpu_board.v" \
    "$ROOT/tb/tb_top_de2_115.v" \
    "$ROOT/tb/tb_building_blocks_wave.v" \
    "$ROOT/tb/tb_bne_edge_and_fpga.v"

puts "=== Compilation complete ==="
