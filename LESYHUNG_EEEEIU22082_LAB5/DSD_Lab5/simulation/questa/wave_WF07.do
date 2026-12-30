# ==============================================================================
# wave_WF07.do - WF07: Complete Processor running memfile.asm
#   Highlights: full 16-instruction run, beq not taken (Cyc 6), beq taken (Cyc 8),
#   sw to 80 (Cyc 12), lw from 80 (Cyc 13), j (Cyc 14), final sw of 7 to 84 (Cyc 15)
# GUI Export: File -> Export -> Image... -> simulation/questa/screenshots/WF07_memfile_cpu.png
# ==============================================================================
if {[file exists "[pwd]/wave_WF07.do"] && [file exists "[pwd]/../../lab8"]} {
    set SCRIPT_DIR [file normalize [pwd]]
} elseif {[file exists "[pwd]/simulation/questa/wave_WF07.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/simulation/questa"]
} elseif {[file exists "[pwd]/../simulation/questa/wave_WF07.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/../simulation/questa"]
} elseif {[file exists "[pwd]/../wave_WF07.do"] && [file exists "[pwd]/../../../lab8"]} {
    set SCRIPT_DIR [file normalize "[pwd]/.."]
} else {
    set SCRIPT_DIR "C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa"
}
set LAB8_DIR   [file normalize "$SCRIPT_DIR/../../lab8"]
set RUN_DIR    [file normalize "$SCRIPT_DIR/run_dir"]
set LOG_DIR    [file normalize "$SCRIPT_DIR/logs"]
file mkdir $RUN_DIR; file mkdir $LOG_DIR; cd $RUN_DIR
file copy -force "$LAB8_DIR/prog/memfile.dat" "$LAB8_DIR/prog/memfile_trace.tv" $RUN_DIR/

transcript file "$LOG_DIR/wave_WF07.log"
if {![file exists work_base]} { vlib work_base }
vlog -work work_base \
    "$LAB8_DIR/rtl/mux2.v" "$LAB8_DIR/rtl/adder.v" "$LAB8_DIR/rtl/sl2.v" "$LAB8_DIR/rtl/signext.v" \
    "$LAB8_DIR/rtl/flopenr.v" "$LAB8_DIR/rtl/regfile.v" "$LAB8_DIR/rtl/alu.v" "$LAB8_DIR/rtl/aludec.v" \
    "$LAB8_DIR/rtl/maindec.v" "$LAB8_DIR/rtl/controller.v" "$LAB8_DIR/rtl/datapath.v" "$LAB8_DIR/rtl/mips.v" \
    "$LAB8_DIR/rtl/imem.v" "$LAB8_DIR/rtl/dmem.v" "$LAB8_DIR/rtl/top.v" "$LAB8_DIR/tb/tb_top.v"

vsim -voptargs="+acc" -GPROG="memfile" -wlf "$LOG_DIR/WF07.wlf" work_base.tb_top
onfinish stop

catch {
    delete wave *
    add wave -noupdate -group "Clock & Fetch"    -radix binary      /tb_top/clk
    add wave -noupdate -group "Clock & Fetch"    -radix binary      /tb_top/reset
    add wave -noupdate -group "Clock & Fetch"    -radix unsigned    /tb_top/n
    add wave -noupdate -group "Clock & Fetch"    -radix hexadecimal /tb_top/dut/mips/pc
    add wave -noupdate -group "Clock & Fetch"    -radix hexadecimal /tb_top/dut/mips/instr

    add wave -noupdate -group "Control Signals"  -radix binary      /tb_top/dut/mips/c/regwrite
    add wave -noupdate -group "Control Signals"  -radix binary      /tb_top/dut/mips/c/regdst
    add wave -noupdate -group "Control Signals"  -radix binary      /tb_top/dut/mips/c/alusrc
    add wave -noupdate -group "Control Signals"  -radix binary      /tb_top/dut/mips/c/branch
    add wave -noupdate -group "Control Signals"  -radix binary      /tb_top/dut/mips/c/memwrite
    add wave -noupdate -group "Control Signals"  -radix binary      /tb_top/dut/mips/c/memtoreg
    add wave -noupdate -group "Control Signals"  -radix binary      /tb_top/dut/mips/c/jump
    add wave -noupdate -group "Control Signals"  -radix binary      /tb_top/dut/mips/c/pcsrc
    add wave -noupdate -group "Control Signals"  -radix binary      /tb_top/dut/mips/c/alucontrol

    add wave -noupdate -group "ALU & Datapath"   -radix hexadecimal /tb_top/dut/mips/dp/srca
    add wave -noupdate -group "ALU & Datapath"   -radix hexadecimal /tb_top/dut/mips/dp/srcb
    add wave -noupdate -group "ALU & Datapath"   -radix hexadecimal /tb_top/dut/mips/dp/aluout
    add wave -noupdate -group "ALU & Datapath"   -radix binary      /tb_top/dut/mips/dp/zero
    add wave -noupdate -group "ALU & Datapath"   -radix unsigned    /tb_top/dut/mips/dp/writereg
    add wave -noupdate -group "ALU & Datapath"   -radix hexadecimal /tb_top/dut/mips/dp/result

    add wave -noupdate -group "Data Memory Bus"  -radix binary      /tb_top/dut/memwrite
    add wave -noupdate -group "Data Memory Bus"  -radix hexadecimal /tb_top/dut/dataadr
    add wave -noupdate -group "Data Memory Bus"  -radix hexadecimal /tb_top/dut/writedata
    add wave -noupdate -group "Data Memory Bus"  -radix hexadecimal /tb_top/dut/mips/readdata

    configure wave -namecolwidth 245
    configure wave -valuecolwidth 110
    configure wave -timelineunits ns
}

catch { log -r /* }
run -all

catch {
    wave cursor delete -all
    wave cursor add -time 85ns  -name "Cyc6 beq NOT taken (PC=18)" -lock 1
    wave cursor add -time 105ns -name "Cyc8 beq TAKEN (PC=20->28)" -lock 1
    wave cursor add -time 145ns -name "Cyc12 sw mem[80]=7 (PC=34)" -lock 1
    wave cursor add -time 155ns -name "Cyc13 lw $2=7 (PC=38)"      -lock 1
    wave cursor add -time 165ns -name "Cyc14 j end (PC=3C->44)"    -lock 1
    wave cursor add -time 175ns -name "Cyc15 sw mem[84]=7 (PASS)"  -lock 1
    wave zoom full
    update
}
echo "WF07 ready. Export GUI screenshot via: File -> Export -> Image... -> simulation/questa/screenshots/WF07_memfile_cpu.png"
