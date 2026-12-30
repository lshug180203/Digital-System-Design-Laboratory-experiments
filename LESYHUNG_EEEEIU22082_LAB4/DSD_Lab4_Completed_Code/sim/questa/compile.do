# compile.do - Compile all DSD Lab 4 RTL, board top-levels, and testbenches in QuestaSim
# Usage: run from DSD_Lab4_Completed/, sim/, sim/out/, or sim/questa/

if {[file exists "rtl/alu.v"]} {
    set PROJ_DIR [pwd]
} elseif {[file exists "../rtl/alu.v"]} {
    set PROJ_DIR [file normalize ".."]
} elseif {[file exists "../../rtl/alu.v"]} {
    set PROJ_DIR [file normalize "../.."]
} else {
    error "Run compile.do from DSD_Lab4_Completed/, sim/, sim/out/, or sim/questa/"
}

set SIM_OUT "$PROJ_DIR/sim/out"
file mkdir "$SIM_OUT"
file mkdir "$SIM_OUT/logs"
file mkdir "$SIM_OUT/native"
file mkdir "$SIM_OUT/waveforms"

# Copy runtime data files required by $readmemh
file copy -force "$PROJ_DIR/prog/lab4_prog.dat" "$SIM_OUT/lab4_prog.dat"
file copy -force "$PROJ_DIR/tb/alu.tv"         "$SIM_OUT/alu.tv"

cd "$SIM_OUT"

if {[file exists "work"]} {
    vdel -lib work -all
}
vlib work
vmap work work

# Compile RTL modules (strict Verilog-2001/2005)
vlog -work work -vlog01compat \
    "$PROJ_DIR/rtl/flopr.v" \
    "$PROJ_DIR/rtl/flopenr.v" \
    "$PROJ_DIR/rtl/adder.v" \
    "$PROJ_DIR/rtl/pc_inc.v" \
    "$PROJ_DIR/rtl/imem.v" \
    "$PROJ_DIR/rtl/fetch.v" \
    "$PROJ_DIR/rtl/mux2.v" \
    "$PROJ_DIR/rtl/signext.v" \
    "$PROJ_DIR/rtl/sl2.v" \
    "$PROJ_DIR/rtl/regfile.v" \
    "$PROJ_DIR/rtl/alu.v" \
    "$PROJ_DIR/rtl/dmem.v" \
    "$PROJ_DIR/rtl/rtype_dp.v"

# Compile DE2-115 board helper & top-level modules
vlog -work work -vlog01compat \
    "$PROJ_DIR/board/lab4_board.v" \
    "$PROJ_DIR/board/lab4_e1_top.v" \
    "$PROJ_DIR/board/lab4_e2_top.v" \
    "$PROJ_DIR/board/lab4_e3_top.v" \
    "$PROJ_DIR/board/lab4_e4_top.v" \
    "$PROJ_DIR/board/lab4_e5_top.v" \
    "$PROJ_DIR/board/lab4_e6_top.v" \
    "$PROJ_DIR/board/lab4_e7_top.v" \
    "$PROJ_DIR/board/lab4_e8_top.v" \
    "$PROJ_DIR/board/lab4_e9_top.v" \
    "$PROJ_DIR/board/lab4_e10_top.v"

# Compile Verilog-2001/2005 testbenches (tb_flopenr and tb_boards use task name 'expect')
vlog -work work -vlog01compat \
    "$PROJ_DIR/tb/tb_flopenr.v" \
    "$PROJ_DIR/tb/tb_adder.v" \
    "$PROJ_DIR/tb/tb_imem.v" \
    "$PROJ_DIR/tb/tb_fetch.v" \
    "$PROJ_DIR/tb/tb_mux2.v" \
    "$PROJ_DIR/tb/tb_signext.v" \
    "$PROJ_DIR/tb/tb_regfile.v" \
    "$PROJ_DIR/tb/tb_alu.v" \
    "$PROJ_DIR/tb/tb_dmem.v" \
    "$PROJ_DIR/tb/tb_rtype_dp.v" \
    "$PROJ_DIR/tb/tb_boards.v" \
    "$PROJ_DIR/tb/tb_extra_boards.v"

# Compile tb_pc_inc.v with IEEE 1800 (-sv) so 'reg clk = 0' initializes prior to t=0
# always @(negedge clk) arming (matching Icarus Verilog -g2005 semantics)
vlog -work work -sv "$PROJ_DIR/tb/tb_pc_inc.v"

echo "=== QuestaSim compilation complete (0 errors) ==="
