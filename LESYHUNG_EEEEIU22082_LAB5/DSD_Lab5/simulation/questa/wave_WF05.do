# ==============================================================================
# wave_WF05.do - WF05: Instruction Fetch Unit (PC and instr - Figure 5 / Table 12)
# GUI Export: File -> Export -> Image... -> simulation/questa/screenshots/WF05_fetch.png
# ==============================================================================
if {[file exists "[pwd]/wave_WF05.do"] && [file exists "[pwd]/../../lab8"]} {
    set SCRIPT_DIR [file normalize [pwd]]
} elseif {[file exists "[pwd]/simulation/questa/wave_WF05.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/simulation/questa"]
} elseif {[file exists "[pwd]/../simulation/questa/wave_WF05.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/../simulation/questa"]
} elseif {[file exists "[pwd]/../wave_WF05.do"] && [file exists "[pwd]/../../../lab8"]} {
    set SCRIPT_DIR [file normalize "[pwd]/.."]
} else {
    set SCRIPT_DIR "C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa"
}
set LAB8_DIR   [file normalize "$SCRIPT_DIR/../../lab8"]
set RUN_DIR    [file normalize "$SCRIPT_DIR/run_dir"]
set LOG_DIR    [file normalize "$SCRIPT_DIR/logs"]
file mkdir $RUN_DIR; file mkdir $LOG_DIR; cd $RUN_DIR
file copy -force "$LAB8_DIR/prog/memfile.dat" $RUN_DIR/

transcript file "$LOG_DIR/wave_WF05.log"
if {![file exists work_base]} { vlib work_base }
vlog -work work_base "$LAB8_DIR/rtl/flopenr.v" "$LAB8_DIR/rtl/adder.v" "$LAB8_DIR/rtl/imem.v" \
    "$LAB8_DIR/rtl/fetch.v" "$LAB8_DIR/tb/tb_fetch.v"

vsim -voptargs="+acc" -wlf "$LOG_DIR/WF05.wlf" work_base.tb_fetch
onfinish stop

catch {
    delete wave *
    add wave -noupdate -group "Clock & Reset"  -radix binary      /tb_fetch/clk
    add wave -noupdate -group "Clock & Reset"  -radix binary      /tb_fetch/reset
    add wave -noupdate -group "Clock & Reset"  -radix unsigned    /tb_fetch/cycle

    add wave -noupdate -group "Fetch Datapath" -radix hexadecimal /tb_fetch/pc
    add wave -noupdate -group "Fetch Datapath" -radix hexadecimal /tb_fetch/dut/pcplus4
    add wave -noupdate -group "Fetch Datapath" -radix hexadecimal /tb_fetch/dut/imem/a
    add wave -noupdate -group "Fetch Datapath" -radix hexadecimal /tb_fetch/instr

    configure wave -namecolwidth 230
    configure wave -valuecolwidth 115
    configure wave -timelineunits ns
}

catch { log -r /* }
run -all

catch {
    wave cursor delete -all
    wave cursor add -time 15ns -name "Reset Active (PC=0)"      -lock 1
    wave cursor add -time 25ns -name "PC=0x00 (20020005)"       -lock 1
    wave cursor add -time 35ns -name "PC=0x04 (2003000c)"       -lock 1
    wave cursor add -time 85ns -name "PC=0x18 (10a7000a beq)"   -lock 1
    wave zoom full
    update
}
echo "WF05 ready. Export GUI screenshot via: File -> Export -> Image... -> simulation/questa/screenshots/WF05_fetch.png"
