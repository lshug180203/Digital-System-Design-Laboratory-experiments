# run_all.do - Batch compile and run all 10 DSD Lab 4 experiments + board top-level testbench in QuestaSim
# Saves native .wlf datasets in sim/out/native/ and transcripts in sim/out/logs/

if {[file exists "rtl/alu.v"]} {
    set PROJ_DIR [pwd]
} elseif {[file exists "../rtl/alu.v"]} {
    set PROJ_DIR [file normalize ".."]
} elseif {[file exists "../../rtl/alu.v"]} {
    set PROJ_DIR [file normalize "../.."]
} else {
    error "Run run_all.do from DSD_Lab4_Completed/, sim/, sim/out/, or sim/questa/"
}

do "$PROJ_DIR/sim/questa/compile.do"

set tests {
    {EXP01 EXP01_PC_Register         tb_flopenr}
    {EXP02 EXP02_32bit_Adder         tb_adder}
    {EXP03 EXP03_PC_Increment        tb_pc_inc}
    {EXP04 EXP04_Instruction_Memory  tb_imem}
    {EXP05 EXP05_Instruction_Fetch   tb_fetch}
    {EXP06_mux2 EXP06_MUX2           tb_mux2}
    {EXP06 EXP06_MUX_SignExt_Shift   tb_signext}
    {EXP07 EXP07_Register_File       tb_regfile}
    {EXP08 EXP08_ALU                 tb_alu}
    {EXP09 EXP09_Data_Memory         tb_dmem}
    {EXP10 EXP10_Register_File_ALU   tb_rtype_dp}
    {BOARDS BOARDS_Top_Levels        tb_boards}
    {EXTRA_BOARDS EXTRA_BOARDS_Top_Levels tb_extra_boards}
}

foreach t $tests {
    set tag  [lindex $t 0]
    set wlf  [lindex $t 1]
    set tb   [lindex $t 2]
    echo "============================================================"
    echo "Running $tag ($tb)..."
    echo "============================================================"
    transcript file "$PROJ_DIR/sim/out/logs/${tag}.log"
    vsim -voptargs="+acc" -wlf "$PROJ_DIR/sim/out/native/${wlf}.wlf" work.${tb}
    onfinish stop
    log -r /*
    run -all
    quit -sim
    transcript file ""
}

echo "=== All QuestaSim Lab 4 simulations completed ==="
if {[batch_mode]} {
    quit -f
}
