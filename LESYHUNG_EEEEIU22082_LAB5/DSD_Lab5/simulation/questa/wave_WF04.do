# ==============================================================================
# wave_WF04.do - WF04: Instruction ROM & Data Memory write and read
# GUI Export: File -> Export -> Image... -> simulation/questa/screenshots/WF04_dmem_imem.png
# ==============================================================================
if {[file exists "[pwd]/wave_WF04.do"] && [file exists "[pwd]/../../lab8"]} {
    set SCRIPT_DIR [file normalize [pwd]]
} elseif {[file exists "[pwd]/simulation/questa/wave_WF04.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/simulation/questa"]
} elseif {[file exists "[pwd]/../simulation/questa/wave_WF04.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/../simulation/questa"]
} elseif {[file exists "[pwd]/../wave_WF04.do"] && [file exists "[pwd]/../../../lab8"]} {
    set SCRIPT_DIR [file normalize "[pwd]/.."]
} else {
    set SCRIPT_DIR "C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa"
}
set LAB8_DIR   [file normalize "$SCRIPT_DIR/../../lab8"]
set RUN_DIR    [file normalize "$SCRIPT_DIR/run_dir"]
set LOG_DIR    [file normalize "$SCRIPT_DIR/logs"]
file mkdir $RUN_DIR; file mkdir $LOG_DIR; cd $RUN_DIR
file copy -force "$LAB8_DIR/prog/memfile.dat" $RUN_DIR/

transcript file "$LOG_DIR/wave_WF04.log"
if {![file exists work_base]} { vlib work_base }
vlog -work work_base "$LAB8_DIR/rtl/imem.v" "$LAB8_DIR/rtl/dmem.v" "$LAB8_DIR/tb/tb_mem.v"

vsim -voptargs="+acc" -wlf "$LOG_DIR/WF04.wlf" work_base.tb_mem
onfinish stop

catch {
    delete wave *
    add wave -noupdate -group "Instruction ROM (imem)" -radix unsigned    /tb_mem/ia
    add wave -noupdate -group "Instruction ROM (imem)" -radix hexadecimal /tb_mem/instr

    add wave -noupdate -group "Data Memory CPU Port"   -radix binary      /tb_mem/clk
    add wave -noupdate -group "Data Memory CPU Port"   -radix binary      /tb_mem/we
    add wave -noupdate -group "Data Memory CPU Port"   -radix hexadecimal /tb_mem/a
    add wave -noupdate -group "Data Memory CPU Port"   -radix hexadecimal /tb_mem/wd
    add wave -noupdate -group "Data Memory CPU Port"   -radix hexadecimal /tb_mem/rd

    add wave -noupdate -group "Data Memory Debug Port" -radix unsigned    /tb_mem/a2
    add wave -noupdate -group "Data Memory Debug Port" -radix hexadecimal /tb_mem/rd2

    configure wave -namecolwidth 230
    configure wave -valuecolwidth 115
    configure wave -timelineunits ns
}

catch { log -r /* }
run -all

catch {
    wave cursor delete -all
    wave cursor add -time 25ns -name "Write mem[80]=7"          -lock 1
    wave cursor add -time 35ns -name "Write mem[84]=CAFEF00D"   -lock 1
    wave cursor add -time 45ns -name "Write mem[0]=12345678"    -lock 1
    wave cursor add -time 55ns -name "we=0 Hold mem[84]"        -lock 1
    wave zoom full
    update
}
echo "WF04 ready. Export GUI screenshot via: File -> Export -> Image... -> simulation/questa/screenshots/WF04_dmem_imem.png"
