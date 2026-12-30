# ==============================================================================
# wave_WF08.do - WF08: Experiment 6 Extended CPU (ori zero-extension & bne taken)
# GUI Export: File -> Export -> Image... -> simulation/questa/screenshots/WF08_exp6_bne_ori.png
# ==============================================================================
if {[file exists "[pwd]/wave_WF08.do"] && [file exists "[pwd]/../../lab8"]} {
    set SCRIPT_DIR [file normalize [pwd]]
} elseif {[file exists "[pwd]/simulation/questa/wave_WF08.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/simulation/questa"]
} elseif {[file exists "[pwd]/../simulation/questa/wave_WF08.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/../simulation/questa"]
} elseif {[file exists "[pwd]/../wave_WF08.do"] && [file exists "[pwd]/../../../lab8"]} {
    set SCRIPT_DIR [file normalize "[pwd]/.."]
} else {
    set SCRIPT_DIR "C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa"
}
set LAB8_DIR   [file normalize "$SCRIPT_DIR/../../lab8"]
set RUN_DIR    [file normalize "$SCRIPT_DIR/run_dir"]
set LOG_DIR    [file normalize "$SCRIPT_DIR/logs"]
file mkdir $RUN_DIR; file mkdir $LOG_DIR; cd $RUN_DIR
file copy -force "$LAB8_DIR/prog/test_ext.dat" "$LAB8_DIR/prog/test_ext_trace.tv" $RUN_DIR/

transcript file "$LOG_DIR/wave_WF08.log"
if {![file exists work_exp6]} { vlib work_exp6 }
vlog -work work_exp6 \
    "$LAB8_DIR/rtl/mux2.v" "$LAB8_DIR/rtl/adder.v" "$LAB8_DIR/rtl/sl2.v" "$LAB8_DIR/exp6/immext.v" \
    "$LAB8_DIR/rtl/flopenr.v" "$LAB8_DIR/rtl/regfile.v" "$LAB8_DIR/rtl/alu.v" "$LAB8_DIR/exp6/aludec.v" \
    "$LAB8_DIR/exp6/maindec.v" "$LAB8_DIR/exp6/controller.v" "$LAB8_DIR/exp6/datapath.v" "$LAB8_DIR/exp6/mips.v" \
    "$LAB8_DIR/rtl/imem.v" "$LAB8_DIR/rtl/dmem.v" "$LAB8_DIR/rtl/top.v" "$LAB8_DIR/tb/tb_top.v"

vsim -voptargs="+acc" -GPROG="test_ext" -wlf "$LOG_DIR/WF08.wlf" work_exp6.tb_top
onfinish stop

catch {
    delete wave *
    add wave -noupdate -group "Clock & Fetch"        -radix binary      /tb_top/clk
    add wave -noupdate -group "Clock & Fetch"        -radix binary      /tb_top/reset
    add wave -noupdate -group "Clock & Fetch"        -radix unsigned    /tb_top/n
    add wave -noupdate -group "Clock & Fetch"        -radix hexadecimal /tb_top/dut/mips/pc
    add wave -noupdate -group "Clock & Fetch"        -radix hexadecimal /tb_top/dut/mips/instr

    add wave -noupdate -group "Exp6 Control Signals" -radix binary      /tb_top/dut/mips/c/regwrite
    add wave -noupdate -group "Exp6 Control Signals" -radix binary      /tb_top/dut/mips/c/regdst
    add wave -noupdate -group "Exp6 Control Signals" -radix binary      /tb_top/dut/mips/c/alusrc
    add wave -noupdate -group "Exp6 Control Signals" -radix binary      /tb_top/dut/mips/c/branch
    add wave -noupdate -group "Exp6 Control Signals" -radix binary      /tb_top/dut/mips/c/bne
    add wave -noupdate -group "Exp6 Control Signals" -radix binary      /tb_top/dut/mips/c/zeroext
    add wave -noupdate -group "Exp6 Control Signals" -radix binary      /tb_top/dut/mips/c/memwrite
    add wave -noupdate -group "Exp6 Control Signals" -radix binary      /tb_top/dut/mips/c/memtoreg
    add wave -noupdate -group "Exp6 Control Signals" -radix binary      /tb_top/dut/mips/c/jump
    add wave -noupdate -group "Exp6 Control Signals" -radix binary      /tb_top/dut/mips/c/pcsrc
    add wave -noupdate -group "Exp6 Control Signals" -radix binary      /tb_top/dut/mips/c/alucontrol

    add wave -noupdate -group "ALU & Immediate"      -radix hexadecimal /tb_top/dut/mips/dp/signimm
    add wave -noupdate -group "ALU & Immediate"      -radix hexadecimal /tb_top/dut/mips/dp/srca
    add wave -noupdate -group "ALU & Immediate"      -radix hexadecimal /tb_top/dut/mips/dp/srcb
    add wave -noupdate -group "ALU & Immediate"      -radix hexadecimal /tb_top/dut/mips/dp/aluout
    add wave -noupdate -group "ALU & Immediate"      -radix binary      /tb_top/dut/mips/dp/zero
    add wave -noupdate -group "ALU & Immediate"      -radix unsigned    /tb_top/dut/mips/dp/writereg
    add wave -noupdate -group "ALU & Immediate"      -radix hexadecimal /tb_top/dut/mips/dp/result

    add wave -noupdate -group "Data Memory Bus"      -radix binary      /tb_top/dut/memwrite
    add wave -noupdate -group "Data Memory Bus"      -radix hexadecimal /tb_top/dut/dataadr
    add wave -noupdate -group "Data Memory Bus"      -radix hexadecimal /tb_top/dut/writedata
    add wave -noupdate -group "Data Memory Bus"      -radix hexadecimal /tb_top/dut/mips/readdata

    configure wave -namecolwidth 250
    configure wave -valuecolwidth 110
    configure wave -timelineunits ns
}

catch { log -r /* }
run -all

catch {
    wave cursor delete -all
    wave cursor add -time 25ns  -name "Cyc0 ori 0x8001 (zeroext=1 -> 0x00008001)" -lock 1
    wave cursor add -time 85ns  -name "Cyc6 bne TAKEN (bne=1, zero=0, pcsrc=1)"   -lock 1
    wave cursor add -time 205ns -name "Cyc18 bne NOT taken (zero=1, pcsrc=0)"     -lock 1
    wave cursor add -time 215ns -name "Cyc19 sw mem[84]=15"                       -lock 1
    wave cursor add -time 225ns -name "Cyc20 sw mem[88]=0x80F1"                   -lock 1
    wave zoom full
    update
}
echo "WF08 ready. Export GUI screenshot via: File -> Export -> Image... -> simulation/questa/screenshots/WF08_exp6_bne_ori.png"
