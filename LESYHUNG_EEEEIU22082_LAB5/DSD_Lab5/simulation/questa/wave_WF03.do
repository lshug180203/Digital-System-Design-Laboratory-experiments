# ==============================================================================
# wave_WF03.do - WF03: Register File write then combinational read, $0 stays 0
# GUI Export: File -> Export -> Image... -> simulation/questa/screenshots/WF03_regfile.png
# ==============================================================================
if {[file exists "[pwd]/wave_WF03.do"] && [file exists "[pwd]/../../lab8"]} {
    set SCRIPT_DIR [file normalize [pwd]]
} elseif {[file exists "[pwd]/simulation/questa/wave_WF03.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/simulation/questa"]
} elseif {[file exists "[pwd]/../simulation/questa/wave_WF03.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/../simulation/questa"]
} elseif {[file exists "[pwd]/../wave_WF03.do"] && [file exists "[pwd]/../../../lab8"]} {
    set SCRIPT_DIR [file normalize "[pwd]/.."]
} else {
    set SCRIPT_DIR "C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa"
}
set LAB8_DIR   [file normalize "$SCRIPT_DIR/../../lab8"]
set RUN_DIR    [file normalize "$SCRIPT_DIR/run_dir"]
set LOG_DIR    [file normalize "$SCRIPT_DIR/logs"]
file mkdir $RUN_DIR; file mkdir $LOG_DIR; cd $RUN_DIR

transcript file "$LOG_DIR/wave_WF03.log"
if {![file exists work_base]} { vlib work_base }
vlog -work work_base "$LAB8_DIR/rtl/regfile.v" "$LAB8_DIR/tb/tb_regfile.v"

vsim -voptargs="+acc" -wlf "$LOG_DIR/WF03.wlf" work_base.tb_regfile
onfinish stop

catch {
    delete wave *
    add wave -noupdate -group "Write Port (Sync)"   -radix binary      /tb_regfile/clk
    add wave -noupdate -group "Write Port (Sync)"   -radix binary      /tb_regfile/we3
    add wave -noupdate -group "Write Port (Sync)"   -radix unsigned    /tb_regfile/wa3
    add wave -noupdate -group "Write Port (Sync)"   -radix hexadecimal /tb_regfile/wd3

    add wave -noupdate -group "Read Ports 1 & 2"    -radix unsigned    /tb_regfile/ra1
    add wave -noupdate -group "Read Ports 1 & 2"    -radix hexadecimal /tb_regfile/rd1
    add wave -noupdate -group "Read Ports 1 & 2"    -radix unsigned    /tb_regfile/ra2
    add wave -noupdate -group "Read Ports 1 & 2"    -radix hexadecimal /tb_regfile/rd2

    add wave -noupdate -group "Debug Read Port 3"   -radix unsigned    /tb_regfile/ra3
    add wave -noupdate -group "Debug Read Port 3"   -radix hexadecimal /tb_regfile/rd3

    configure wave -namecolwidth 230
    configure wave -valuecolwidth 115
    configure wave -timelineunits ns
}

catch { log -r /* }
run -all

catch {
    wave cursor delete -all
    wave cursor add -time 5ns   -name "Write $0"             -lock 1
    wave cursor add -time 55ns  -name "Write $5=0x05050505"  -lock 1
    wave cursor add -time 316ns -name "Read $0=0 & $31"      -lock 1
    wave cursor add -time 355ns -name "we3=0 Hold $5"        -lock 1
    wave zoom full
    update
}
echo "WF03 ready. Export GUI screenshot via: File -> Export -> Image... -> simulation/questa/screenshots/WF03_regfile.png"
