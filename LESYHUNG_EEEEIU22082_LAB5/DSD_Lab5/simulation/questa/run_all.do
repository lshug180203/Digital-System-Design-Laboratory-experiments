# ==============================================================================
# simulation/questa/run_all.do
# Master QuestaSim compilation and full regression script for DSD Lab 5 ("Lab 8")
#
# Usage (GUI):
#   do C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa/run_all.do
# Usage (Batch):
#   vsim -c -do "do C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa/run_all.do; quit -f"
# ==============================================================================

# Note: QuestaSim 'do' macros report [info script] inside C:/mtitcl/vsim, so resolve relative to [pwd] or absolute fallback
if {[file exists "[pwd]/run_all.do"] && [file exists "[pwd]/../../lab8"]} {
    set SCRIPT_DIR [file normalize [pwd]]
} elseif {[file exists "[pwd]/simulation/questa/run_all.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/simulation/questa"]
} elseif {[file exists "[pwd]/../simulation/questa/run_all.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/../simulation/questa"]
} elseif {[file exists "[pwd]/../run_all.do"] && [file exists "[pwd]/../../../lab8"]} {
    set SCRIPT_DIR [file normalize "[pwd]/.."]
} else {
    set SCRIPT_DIR "C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa"
}
set ROOT_DIR   [file normalize "$SCRIPT_DIR/../.."]
set LAB8_DIR   [file normalize "$ROOT_DIR/lab8"]
set RUN_DIR    [file normalize "$SCRIPT_DIR/run_dir"]
set LOG_DIR    [file normalize "$SCRIPT_DIR/logs"]

file mkdir $RUN_DIR
file mkdir $LOG_DIR
cd $RUN_DIR

# Save master compilation + regression transcript
transcript file "$LOG_DIR/questa_run_all_master.log"
echo "=================================================================="
echo " DSD Lab 5 (Starter 'Lab 8') - Full QuestaSim Regression Suite"
echo " Run directory: $RUN_DIR"
echo " Log directory: $LOG_DIR"
echo "=================================================================="

# Copy required test vector and padded program data files into RUN_DIR
file copy -force "$LAB8_DIR/tb/alu.tv" $RUN_DIR/
foreach f [glob -nocomplain "$LAB8_DIR/prog/*.dat"] {
    file copy -force $f $RUN_DIR/
}
foreach f [glob -nocomplain "$LAB8_DIR/prog/*_trace.tv"] {
    file copy -force $f $RUN_DIR/
}

# Clean and recreate isolated work libraries so base, exp6, and bonus never collide
foreach lib {work_base work_exp6 work_bonus} {
    if {[file exists $lib]} {
        vdel -lib $lib -all
    }
    vlib $lib
}

echo "--- (1/3) Compiling Base Architecture (Ex1 - Ex5) into work_base ---"
vlog -work work_base \
    "$LAB8_DIR/rtl/mux2.v" \
    "$LAB8_DIR/rtl/adder.v" \
    "$LAB8_DIR/rtl/sl2.v" \
    "$LAB8_DIR/rtl/signext.v" \
    "$LAB8_DIR/rtl/flopr.v" \
    "$LAB8_DIR/rtl/flopenr.v" \
    "$LAB8_DIR/rtl/regfile.v" \
    "$LAB8_DIR/rtl/alu.v" \
    "$LAB8_DIR/rtl/aludec.v" \
    "$LAB8_DIR/rtl/maindec.v" \
    "$LAB8_DIR/rtl/controller.v" \
    "$LAB8_DIR/rtl/datapath.v" \
    "$LAB8_DIR/rtl/mips.v" \
    "$LAB8_DIR/rtl/imem.v" \
    "$LAB8_DIR/rtl/dmem.v" \
    "$LAB8_DIR/rtl/fetch.v" \
    "$LAB8_DIR/rtl/top.v" \
    "$LAB8_DIR/board/lab8_board.v" \
    "$LAB8_DIR/board/lab8_top.v" \
    "$LAB8_DIR/tb/tb_mux2.v" \
    "$LAB8_DIR/tb/tb_adder.v" \
    "$LAB8_DIR/tb/tb_signext.v" \
    "$LAB8_DIR/tb/tb_flopenr.v" \
    "$LAB8_DIR/tb/tb_regfile.v" \
    "$LAB8_DIR/tb/tb_alu.v" \
    "$LAB8_DIR/tb/tb_aludec.v" \
    "$LAB8_DIR/tb/tb_maindec.v" \
    "$LAB8_DIR/tb/tb_mem.v" \
    "$LAB8_DIR/tb/tb_controller.v" \
    "$LAB8_DIR/tb/tb_fetch.v" \
    "$LAB8_DIR/tb/tb_top_manual.v" \
    "$LAB8_DIR/tb/tb_top.v" \
    "$LAB8_DIR/tb/tb_lab8_top.v"

echo "--- (2/3) Compiling Experiment 6 Architecture (bne, ori) into work_exp6 ---"
vlog -work work_exp6 \
    "$LAB8_DIR/rtl/mux2.v" \
    "$LAB8_DIR/rtl/adder.v" \
    "$LAB8_DIR/rtl/sl2.v" \
    "$LAB8_DIR/exp6/immext.v" \
    "$LAB8_DIR/rtl/flopenr.v" \
    "$LAB8_DIR/rtl/regfile.v" \
    "$LAB8_DIR/rtl/alu.v" \
    "$LAB8_DIR/exp6/aludec.v" \
    "$LAB8_DIR/exp6/maindec.v" \
    "$LAB8_DIR/exp6/controller.v" \
    "$LAB8_DIR/exp6/datapath.v" \
    "$LAB8_DIR/exp6/mips.v" \
    "$LAB8_DIR/rtl/imem.v" \
    "$LAB8_DIR/rtl/dmem.v" \
    "$LAB8_DIR/rtl/top.v" \
    "$LAB8_DIR/board/lab8_board.v" \
    "$LAB8_DIR/board/lab8_top.v" \
    "$LAB8_DIR/tb/tb_controller_x.v" \
    "$LAB8_DIR/tb/tb_top.v" \
    "$LAB8_DIR/bonus/tb_lab8_top_exp6.v"

echo "--- (3/3) Compiling Bonus Architecture (andi, slti, jal, jr) into work_bonus ---"
vlog -work work_bonus \
    "$LAB8_DIR/rtl/mux2.v" \
    "$LAB8_DIR/rtl/adder.v" \
    "$LAB8_DIR/rtl/sl2.v" \
    "$LAB8_DIR/exp6/immext.v" \
    "$LAB8_DIR/rtl/flopenr.v" \
    "$LAB8_DIR/rtl/regfile.v" \
    "$LAB8_DIR/rtl/alu.v" \
    "$LAB8_DIR/bonus/aludec.v" \
    "$LAB8_DIR/bonus/maindec.v" \
    "$LAB8_DIR/bonus/controller.v" \
    "$LAB8_DIR/bonus/datapath.v" \
    "$LAB8_DIR/bonus/mips.v" \
    "$LAB8_DIR/rtl/imem.v" \
    "$LAB8_DIR/rtl/dmem.v" \
    "$LAB8_DIR/rtl/top.v" \
    "$LAB8_DIR/bonus/tb_controller_bonus.v" \
    "$LAB8_DIR/tb/tb_top.v"

# Helper procedure to elaborate, prevent $finish exit, save per-test transcript, and run
proc run_tb {log_name lib top_mod {extra_args ""}} {
    global LOG_DIR
    echo ""
    echo ">>> Running $log_name ($lib.$top_mod $extra_args) <<<"
    if {$extra_args eq ""} {
        vsim -l "$LOG_DIR/${log_name}.log" -voptargs="+acc" "${lib}.${top_mod}"
    } else {
        eval vsim -l [list "$LOG_DIR/${log_name}.log"] -voptargs="+acc" $extra_args "${lib}.${top_mod}"
    }
    onfinish stop
    run -all
    quit -sim
    echo ">>> Completed $log_name (saved to $LOG_DIR/${log_name}.log) <<<"
}

# Experiment 1: Building Blocks (9 unit testbenches)
run_tb "ex1_tb_mux2"        "work_base" "tb_mux2"
run_tb "ex1_tb_adder"       "work_base" "tb_adder"
run_tb "ex1_tb_signext"     "work_base" "tb_signext"
run_tb "ex1_tb_flopenr"     "work_base" "tb_flopenr"
run_tb "ex1_tb_regfile"     "work_base" "tb_regfile"
run_tb "ex1_tb_alu"         "work_base" "tb_alu"
run_tb "ex1_tb_aludec"      "work_base" "tb_aludec"
run_tb "ex1_tb_maindec"     "work_base" "tb_maindec"
run_tb "ex1_tb_mem"         "work_base" "tb_mem"

# Experiment 2: Controller
run_tb "ex2_tb_controller"  "work_base" "tb_controller"

# Experiment 3: Datapath Step-by-Step (Steps A, B, C, D)
run_tb "ex3a_tb_fetch"            "work_base" "tb_fetch"
run_tb "ex3b_tb_top_prog_b_alu"   "work_base" "tb_top" "-GPROG=\"prog_b_alu\""
run_tb "ex3c_tb_top_prog_c_mem"   "work_base" "tb_top" "-GPROG=\"prog_c_mem\""
run_tb "ex3d_tb_top_prog_d_branch" "work_base" "tb_top" "-GPROG=\"prog_d_branch\""

# Experiment 4: Complete Processor
run_tb "ex4_tb_top_manual"  "work_base" "tb_top_manual"
run_tb "ex4_tb_top_memfile" "work_base" "tb_top" "-GPROG=\"memfile\""
run_tb "ex4_tb_top_fib"     "work_base" "tb_top" "-GPROG=\"fib\""

# Experiment 5: DE2-115 Board Top-Level
run_tb "ex5_tb_lab8_top"    "work_base" "tb_lab8_top"

# Experiment 6: Extended ISA (bne, ori) + Regression + Expected Base Failure on bne
run_tb "ex6_tb_controller_x"    "work_exp6" "tb_controller_x"
run_tb "ex6_tb_topx_test_ext"   "work_exp6" "tb_top" "-GPROG=\"test_ext\""
run_tb "ex6_tb_topx_lab6_prog1" "work_exp6" "tb_top" "-GPROG=\"lab6_prog1\""
run_tb "ex6_tb_topx_lab6_prog2" "work_exp6" "tb_top" "-GPROG=\"lab6_prog2\""
run_tb "ex6_tb_topx_memfile"    "work_exp6" "tb_top" "-GPROG=\"memfile\""
run_tb "ex6_tb_lab8_top_exp6"   "work_exp6" "tb_lab8_top_exp6"
run_tb "ex6_tb_top_base_lab6_expected_fail" "work_base" "tb_top" "-GPROG=\"lab6_prog1\""

# Bonus Exercises 1 & 3 (andi/slti, jal/jr) + Regressions
run_tb "bonus_tb_controller_bonus" "work_bonus" "tb_controller_bonus"
run_tb "bonus1_tb_top_andi_slti"   "work_bonus" "tb_top" "-GPROG=\"bonus1_andi_slti\""
run_tb "bonus3_tb_top_jal_jr"      "work_bonus" "tb_top" "-GPROG=\"bonus3_jal_jr\""
run_tb "bonus_reg_memfile"         "work_bonus" "tb_top" "-GPROG=\"memfile\""
run_tb "bonus_reg_fib"             "work_bonus" "tb_top" "-GPROG=\"fib\""
run_tb "bonus_reg_test_ext"        "work_bonus" "tb_top" "-GPROG=\"test_ext\""

echo "=================================================================="
echo " ALL QUESTASIM REGRESSION RUNS COMPLETED. LOGS SAVED IN: $LOG_DIR"
echo "=================================================================="
