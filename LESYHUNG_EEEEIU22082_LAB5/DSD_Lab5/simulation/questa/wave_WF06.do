# ==============================================================================
# wave_WF06.do - WF06: Controller Truth-Table Verification (Table 10)
# GUI Export: File -> Export -> Image... -> simulation/questa/screenshots/WF06_controller.png
# ==============================================================================
if {[file exists "[pwd]/wave_WF06.do"] && [file exists "[pwd]/../../lab8"]} {
    set SCRIPT_DIR [file normalize [pwd]]
} elseif {[file exists "[pwd]/simulation/questa/wave_WF06.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/simulation/questa"]
} elseif {[file exists "[pwd]/../simulation/questa/wave_WF06.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/../simulation/questa"]
} elseif {[file exists "[pwd]/../wave_WF06.do"] && [file exists "[pwd]/../../../lab8"]} {
    set SCRIPT_DIR [file normalize "[pwd]/.."]
} else {
    set SCRIPT_DIR "C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa"
}
set LAB8_DIR   [file normalize "$SCRIPT_DIR/../../lab8"]
set RUN_DIR    [file normalize "$SCRIPT_DIR/run_dir"]
set LOG_DIR    [file normalize "$SCRIPT_DIR/logs"]
file mkdir $RUN_DIR; file mkdir $LOG_DIR; cd $RUN_DIR

transcript file "$LOG_DIR/wave_WF06.log"
if {![file exists work_base]} { vlib work_base }
vlog -work work_base "$LAB8_DIR/rtl/maindec.v" "$LAB8_DIR/rtl/aludec.v" \
    "$LAB8_DIR/rtl/controller.v" "$LAB8_DIR/tb/tb_controller.v"

vsim -voptargs="+acc" -wlf "$LOG_DIR/WF06.wlf" work_base.tb_controller
onfinish stop

catch {
    delete wave *
    add wave -noupdate -group "Controller Inputs"   -radix unsigned /tb_controller/n
    add wave -noupdate -group "Controller Inputs"   -radix binary   /tb_controller/op
    add wave -noupdate -group "Controller Inputs"   -radix binary   /tb_controller/funct
    add wave -noupdate -group "Controller Inputs"   -radix binary   /tb_controller/zero

    add wave -noupdate -group "Main Decoder Bits"   -radix binary   /tb_controller/regwrite
    add wave -noupdate -group "Main Decoder Bits"   -radix binary   /tb_controller/regdst
    add wave -noupdate -group "Main Decoder Bits"   -radix binary   /tb_controller/alusrc
    add wave -noupdate -group "Main Decoder Bits"   -radix binary   /tb_controller/branch
    add wave -noupdate -group "Main Decoder Bits"   -radix binary   /tb_controller/memwrite
    add wave -noupdate -group "Main Decoder Bits"   -radix binary   /tb_controller/memtoreg
    add wave -noupdate -group "Main Decoder Bits"   -radix binary   /tb_controller/jump
    add wave -noupdate -group "Main Decoder Bits"   -radix binary   /tb_controller/dut/aluop

    add wave -noupdate -group "ALU & Branch Output" -radix binary   /tb_controller/alucontrol
    add wave -noupdate -group "ALU & Branch Output" -radix binary   /tb_controller/pcsrc

    configure wave -namecolwidth 235
    configure wave -valuecolwidth 100
    configure wave -timelineunits ns
}

catch { log -r /* }
run -all

catch {
    wave cursor delete -all
    wave cursor add -time 500ps   -name "add (R-type)"     -lock 1
    wave cursor add -time 6500ps  -name "lw"               -lock 1
    wave cursor add -time 7500ps  -name "sw"               -lock 1
    wave cursor add -time 8500ps  -name "beq (zero=0)"     -lock 1
    wave cursor add -time 9500ps  -name "beq (zero=1)"     -lock 1
    wave cursor add -time 10500ps -name "j"                -lock 1
    wave zoom full
    update
}
echo "WF06 ready. Export GUI screenshot via: File -> Export -> Image... -> simulation/questa/screenshots/WF06_controller.png"
