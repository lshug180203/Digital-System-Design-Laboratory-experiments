# ==============================================================================
# wave_WF09.do - WF09: DE2-115 Board Top-Level (reset, en, step, run, PC, LEDs, HEX)
# GUI Export: File -> Export -> Image... -> simulation/questa/screenshots/WF09_board_lab8_top.png
# ==============================================================================
if {[file exists "[pwd]/wave_WF09.do"] && [file exists "[pwd]/../../lab8"]} {
    set SCRIPT_DIR [file normalize [pwd]]
} elseif {[file exists "[pwd]/simulation/questa/wave_WF09.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/simulation/questa"]
} elseif {[file exists "[pwd]/../simulation/questa/wave_WF09.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/../simulation/questa"]
} elseif {[file exists "[pwd]/../wave_WF09.do"] && [file exists "[pwd]/../../../lab8"]} {
    set SCRIPT_DIR [file normalize "[pwd]/.."]
} else {
    set SCRIPT_DIR "C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa"
}
set LAB8_DIR   [file normalize "$SCRIPT_DIR/../../lab8"]
set RUN_DIR    [file normalize "$SCRIPT_DIR/run_dir"]
set LOG_DIR    [file normalize "$SCRIPT_DIR/logs"]
file mkdir $RUN_DIR; file mkdir $LOG_DIR; cd $RUN_DIR
file copy -force "$LAB8_DIR/prog/memfile.dat" "$LAB8_DIR/prog/fib.dat" $RUN_DIR/

transcript file "$LOG_DIR/wave_WF09.log"
if {![file exists work_base]} { vlib work_base }
vlog -work work_base \
    "$LAB8_DIR/rtl/mux2.v" "$LAB8_DIR/rtl/adder.v" "$LAB8_DIR/rtl/sl2.v" "$LAB8_DIR/rtl/signext.v" \
    "$LAB8_DIR/rtl/flopenr.v" "$LAB8_DIR/rtl/regfile.v" "$LAB8_DIR/rtl/alu.v" "$LAB8_DIR/rtl/aludec.v" \
    "$LAB8_DIR/rtl/maindec.v" "$LAB8_DIR/rtl/controller.v" "$LAB8_DIR/rtl/datapath.v" "$LAB8_DIR/rtl/mips.v" \
    "$LAB8_DIR/rtl/imem.v" "$LAB8_DIR/rtl/dmem.v" "$LAB8_DIR/board/lab8_board.v" "$LAB8_DIR/board/lab8_top.v" \
    "$LAB8_DIR/tb/tb_lab8_top.v"

vsim -voptargs="+acc" -wlf "$LOG_DIR/WF09.wlf" work_base.tb_lab8_top
onfinish stop

catch {
    delete wave *
    add wave -noupdate -group "DE2-115 Inputs"        -radix binary      /tb_lab8_top/CLOCK_50
    add wave -noupdate -group "DE2-115 Inputs"        -radix binary      /tb_lab8_top/KEY
    add wave -noupdate -group "DE2-115 Inputs"        -radix binary      /tb_lab8_top/SW

    add wave -noupdate -group "Reset & Clock Enable"  -radix binary      /tb_lab8_top/dut/reset
    add wave -noupdate -group "Reset & Clock Enable"  -radix binary      /tb_lab8_top/dut/prog
    add wave -noupdate -group "Reset & Clock Enable"  -radix binary      /tb_lab8_top/dut/step
    add wave -noupdate -group "Reset & Clock Enable"  -radix binary      /tb_lab8_top/dut/tick_fast
    add wave -noupdate -group "Reset & Clock Enable"  -radix binary      /tb_lab8_top/dut/en

    add wave -noupdate -group "CPU & Board Monitor"   -radix hexadecimal /tb_lab8_top/dut/pc
    add wave -noupdate -group "CPU & Board Monitor"   -radix hexadecimal /tb_lab8_top/dut/instr
    add wave -noupdate -group "CPU & Board Monitor"   -radix unsigned    /tb_lab8_top/dut/count
    add wave -noupdate -group "CPU & Board Monitor"   -radix binary      /tb_lab8_top/dut/pass
    add wave -noupdate -group "CPU & Board Monitor"   -radix binary      /tb_lab8_top/dut/halted

    add wave -noupdate -group "LEDs & HEX7..HEX0"     -radix hexadecimal /tb_lab8_top/dut/show
    add wave -noupdate -group "LEDs & HEX7..HEX0"     -radix binary      /tb_lab8_top/LEDR
    add wave -noupdate -group "LEDs & HEX7..HEX0"     -radix binary      /tb_lab8_top/LEDG
    add wave -noupdate -group "LEDs & HEX7..HEX0"     -radix binary      /tb_lab8_top/HEX3
    add wave -noupdate -group "LEDs & HEX7..HEX0"     -radix binary      /tb_lab8_top/HEX2
    add wave -noupdate -group "LEDs & HEX7..HEX0"     -radix binary      /tb_lab8_top/HEX1
    add wave -noupdate -group "LEDs & HEX7..HEX0"     -radix binary      /tb_lab8_top/HEX0

    configure wave -namecolwidth 240
    configure wave -valuecolwidth 115
    configure wave -timelineunits ns
}

catch { log -r /* }
run -all

catch {
    wave cursor delete -all
    wave cursor add -time 200ns  -name "After KEY1 Reset (PC=0)"       -lock 1
    wave cursor add -time 400ns  -name "After 1st KEY0 Step (PC=4)"    -lock 1
    wave cursor add -time 800ns  -name "After 3 Steps (R[7]=3)"        -lock 1
    wave cursor add -time 1500ns -name "memfile PASS (LEDG[0]=1)"      -lock 1
    wave zoom full
    update
}
echo "WF09 ready. Export GUI screenshot via: File -> Export -> Image... -> simulation/questa/screenshots/WF09_board_lab8_top.png"
