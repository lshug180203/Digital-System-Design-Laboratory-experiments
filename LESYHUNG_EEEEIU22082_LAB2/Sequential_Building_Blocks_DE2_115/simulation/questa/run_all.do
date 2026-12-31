# run_all.do - Master QuestaSim 2024.3 batch regression & waveform archival script (Lab 2)
# Executes all 13 unit, VHDL, mixed-language, DE2-115 board, and bonus testbenches.
# Usage: cd simulation/questa && vsim -c -do "do run_all.do; quit -f"

set QDIR [file normalize [pwd]]
set ROOT [file normalize "$QDIR/../.."]
set SIMDIR "$ROOT/sim"
set LOGDIR "$QDIR/logs"
set WLFDIR "$QDIR/waveforms"
set WORK "$QDIR/work"

file mkdir $SIMDIR
file mkdir $LOGDIR
file mkdir $WLFDIR

do "$QDIR/compile.do"

proc run_tb {tb {save_wlf 1}} {
    global QDIR SIMDIR LOGDIR WLFDIR WORK
    cd $SIMDIR
    set logf "$LOGDIR/${tb}.log"
    set wlff "$WLFDIR/${tb}.wlf"
    puts "============================================================"
    puts "RUNNING QUESTA TESTBENCH: $tb"
    puts "============================================================"
    transcript file $logf
    if {$save_wlf} {
        eval vsim -modelsimini "$QDIR/modelsim.ini" -voptargs="+acc" -wlf $wlff work.$tb
        log -r /*
    } else {
        eval vsim -modelsimini "$QDIR/modelsim.ini" -voptargs="+acc" work.$tb
    }
    onfinish stop
    run -all
    quit -sim
    transcript file ""
}

# Unit & VHDL building-block testbenches
run_tb tb_hex7seg          1
run_tb tb_alu4             1
run_tb tb_storage          1
run_tb tb_tick_bcd         1
run_tb tb_shift_lfsr       1
run_tb tb_bcd_counter_vhd  1

# DE2-115 Board-level & Mixed-language & Bonus testbenches
run_tb tb_lab2_ex1         1
run_tb tb_lab2_ex2         1
run_tb tb_lab2_ex3         1
run_tb tb_lab2_ex4         1
run_tb tb_lab2_ex5         1
run_tb tb_lab2_ex6         1
run_tb tb_lab2_bonus       1

cd $QDIR
puts "=== ALL 13 LAB 2 QUESTA SIMULATIONS COMPLETED ==="
