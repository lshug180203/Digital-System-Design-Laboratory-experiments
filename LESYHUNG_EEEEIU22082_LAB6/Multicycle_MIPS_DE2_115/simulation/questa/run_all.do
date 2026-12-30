# run_all.do - Master QuestaSim batch regression & waveform archival script
# Executes all testbenches (Labs 0-11), saves full transcripts to logs/ and WLF waveforms to waveforms/.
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

# Step 1: Compile all sources and testbenches
do "$QDIR/compile.do"

# Prepare working data files in sim/ so relative ../prog/... and local .tv/.dat paths resolve cleanly
file copy -force "$ROOT/prog/main/memfile.dat"     "$SIMDIR/memfile.dat"
file copy -force "$ROOT/prog/main/cpu_expected.tv" "$SIMDIR/cpu_expected.tv"
file copy -force "$ROOT/prog/main/cpu_regs.tv"     "$SIMDIR/cpu_regs.tv"
file copy -force "$ROOT/prog/main/cpu_mem.tv"      "$SIMDIR/cpu_mem.tv"
file copy -force "$ROOT/tb/alu.tv"                 "$SIMDIR/alu.tv"

proc run_tb {tb {plusargs ""} {save_wlf 0} {mem_override ""}} {
    global QDIR SIMDIR LOGDIR WLFDIR WORK ROOT
    cd $SIMDIR
    if {$mem_override ne ""} {
        file copy -force $mem_override "$SIMDIR/memfile.dat"
    } else {
        file copy -force "$ROOT/prog/main/memfile.dat" "$SIMDIR/memfile.dat"
    }
    set logf "$LOGDIR/${tb}.log"
    set wlff "$WLFDIR/${tb}.wlf"
    puts "============================================================"
    puts "RUNNING QUESTA TESTBENCH: $tb $plusargs"
    puts "============================================================"
    transcript file $logf
    if {$save_wlf} {
        eval vsim -modelsimini "$QDIR/modelsim.ini" -voptargs="+acc" -wlf $wlff $plusargs work.$tb
        log -r /*
    } else {
        eval vsim -modelsimini "$QDIR/modelsim.ini" -voptargs="+acc" $plusargs work.$tb
    }
    onfinish stop
    run -all
    quit -sim
    transcript file ""
}

# Lab 0
run_tb tb_hex7seg_debounce "" 1

# Lab 1 & Lab 2 combined waveform & building-block self-check
run_tb tb_building_blocks_wave "" 1
run_tb tb_mux2 "" 0
run_tb tb_mux3 "" 0
run_tb tb_mux4 "" 0
run_tb tb_signext_sl2 "" 0

# Lab 2
run_tb tb_flopr "" 1
run_tb tb_flopenr "" 1

# Lab 3
run_tb tb_alu "" 1
run_tb tb_aludec "" 1

# Lab 4
run_tb tb_regfile "" 1

# Lab 5
run_tb tb_mem "" 1

# Lab 6
run_tb tb_dp_fetch "" 1

# Lab 7
run_tb tb_dp_rtype "" 1

# Lab 8
run_tb tb_dp_mem "" 1
run_tb tb_dp_full "" 1

# Lab 9
run_tb tb_maindec_manual "" 1
run_tb tb_maindec "" 1
run_tb tb_controller "" 1

# Lab 10
run_tb tb_top_manual "" 1
run_tb tb_top "+cov" 1

# Lab 11 (FPGA demos + cpu_board + top_de2_115)
run_tb tb_lab_demos "" 1
run_tb tb_cpu_board "" 1
run_tb tb_top_de2_115 "" 1 "$ROOT/prog/fpga/memfile.dat"

# Lab 12 (Extended processor: BNE directed test with full 13-state / 19-transition coverage)
cd $SIMDIR
file copy -force "$ROOT/prog/bne_test/memfile.dat"     "$SIMDIR/memfile.dat"
file copy -force "$ROOT/prog/bne_test/cpu_expected.tv" "$SIMDIR/cpu_expected.tv"
file copy -force "$ROOT/prog/bne_test/cpu_regs.tv"     "$SIMDIR/cpu_regs.tv"
file copy -force "$ROOT/prog/bne_test/cpu_mem.tv"      "$SIMDIR/cpu_mem.tv"
puts "============================================================"
puts "RUNNING QUESTA TESTBENCH: tb_top +cov (Lab 12 BNE directed program)"
puts "============================================================"
transcript file "$LOGDIR/tb_top_bne.log"
vsim -modelsimini "$QDIR/modelsim.ini" -voptargs="+acc" -wlf "$WLFDIR/tb_top_bne.wlf" +cov work.tb_top
log -r /*
onfinish stop
run -all
quit -sim
transcript file ""

# Lab 12: DE2-115 FPGA wrapper running prog/bne_fpga + lab_demos(9) BNE + BNE edge cases
run_tb tb_bne_edge_and_fpga "" 1 "$ROOT/prog/bne_fpga/memfile.dat"

# Restore prog/main data files in sim/
file copy -force "$ROOT/prog/main/memfile.dat"     "$SIMDIR/memfile.dat"
file copy -force "$ROOT/prog/main/cpu_expected.tv" "$SIMDIR/cpu_expected.tv"
file copy -force "$ROOT/prog/main/cpu_regs.tv"     "$SIMDIR/cpu_regs.tv"
file copy -force "$ROOT/prog/main/cpu_mem.tv"      "$SIMDIR/cpu_mem.tv"

cd $QDIR
puts "=== ALL QUESTA SIMULATIONS (LABS 0-12) COMPLETED ==="
