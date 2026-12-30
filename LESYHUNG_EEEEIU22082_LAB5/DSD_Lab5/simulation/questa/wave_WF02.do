# ==============================================================================
# wave_WF02.do - WF02: 32-bit ALU, including signed slt overflow correction
# GUI Export: File -> Export -> Image... -> simulation/questa/screenshots/WF02_alu_slt_overflow.png
# ==============================================================================
if {[file exists "[pwd]/wave_WF02.do"] && [file exists "[pwd]/../../lab8"]} {
    set SCRIPT_DIR [file normalize [pwd]]
} elseif {[file exists "[pwd]/simulation/questa/wave_WF02.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/simulation/questa"]
} elseif {[file exists "[pwd]/../simulation/questa/wave_WF02.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/../simulation/questa"]
} elseif {[file exists "[pwd]/../wave_WF02.do"] && [file exists "[pwd]/../../../lab8"]} {
    set SCRIPT_DIR [file normalize "[pwd]/.."]
} else {
    set SCRIPT_DIR "C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa"
}
set LAB8_DIR   [file normalize "$SCRIPT_DIR/../../lab8"]
set RUN_DIR    [file normalize "$SCRIPT_DIR/run_dir"]
set LOG_DIR    [file normalize "$SCRIPT_DIR/logs"]
file mkdir $RUN_DIR; file mkdir $LOG_DIR; cd $RUN_DIR
file copy -force "$LAB8_DIR/tb/alu.tv" $RUN_DIR/

transcript file "$LOG_DIR/wave_WF02.log"
if {![file exists work_base]} { vlib work_base }
vlog -work work_base "$LAB8_DIR/rtl/alu.v" "$LAB8_DIR/tb/tb_alu.v"

vsim -voptargs="+acc" -wlf "$LOG_DIR/WF02.wlf" work_base.tb_alu
onfinish stop

catch {
    delete wave *
    add wave -noupdate -group "ALU Inputs"    -radix unsigned    /tb_alu/n
    add wave -noupdate -group "ALU Inputs"    -radix binary      /tb_alu/alucontrol
    add wave -noupdate -group "ALU Inputs"    -radix hexadecimal /tb_alu/a
    add wave -noupdate -group "ALU Inputs"    -radix hexadecimal /tb_alu/b

    add wave -noupdate -group "ALU Internals" -radix hexadecimal /tb_alu/dut/bb
    add wave -noupdate -group "ALU Internals" -radix hexadecimal /tb_alu/dut/sum
    add wave -noupdate -group "ALU Internals" -radix binary      /tb_alu/dut/ovf

    add wave -noupdate -group "ALU Outputs"   -radix hexadecimal /tb_alu/result
    add wave -noupdate -group "ALU Outputs"   -radix binary      /tb_alu/zero
    add wave -noupdate -group "ALU Outputs"   -radix hexadecimal /tb_alu/exp_result
    add wave -noupdate -group "ALU Outputs"   -radix binary      /tb_alu/exp_zero

    configure wave -namecolwidth 230
    configure wave -valuecolwidth 115
    configure wave -timelineunits ns
}

catch { log -r /* }
run -all

catch {
    wave cursor delete -all
    wave cursor add -time 4500ps  -name "ADD 5+7=C"                 -lock 1
    wave cursor add -time 8500ps  -name "SUB 5-5=0 (zero=1)"        -lock 1
    wave cursor add -time 14500ps -name "SLT -2^31 < 2^31-1 (ovf=1)" -lock 1
    wave cursor add -time 15500ps -name "SLT 2^31-1 < -2^31 (ovf=1)" -lock 1
    wave zoom full
    update
}
echo "WF02 ready. Export GUI screenshot via: File -> Export -> Image... -> simulation/questa/screenshots/WF02_alu_slt_overflow.png"
