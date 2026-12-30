# ==============================================================================
# wave_WF01.do - WF01: mux2 and flopenr (hold when en = 0)
# GUI Export: File -> Export -> Image... -> simulation/questa/screenshots/WF01_mux2_flopenr.png
# ==============================================================================
if {[file exists "[pwd]/wave_WF01.do"] && [file exists "[pwd]/../../lab8"]} {
    set SCRIPT_DIR [file normalize [pwd]]
} elseif {[file exists "[pwd]/simulation/questa/wave_WF01.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/simulation/questa"]
} elseif {[file exists "[pwd]/../simulation/questa/wave_WF01.do"]} {
    set SCRIPT_DIR [file normalize "[pwd]/../simulation/questa"]
} elseif {[file exists "[pwd]/../wave_WF01.do"] && [file exists "[pwd]/../../../lab8"]} {
    set SCRIPT_DIR [file normalize "[pwd]/.."]
} else {
    set SCRIPT_DIR "C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa"
}
set LAB8_DIR   [file normalize "$SCRIPT_DIR/../../lab8"]
set RUN_DIR    [file normalize "$SCRIPT_DIR/run_dir"]
set LOG_DIR    [file normalize "$SCRIPT_DIR/logs"]
file mkdir $RUN_DIR; file mkdir $LOG_DIR; cd $RUN_DIR

transcript file "$LOG_DIR/wave_WF01.log"
if {![file exists work_base]} { vlib work_base }
vlog -work work_base "$LAB8_DIR/rtl/mux2.v" "$LAB8_DIR/rtl/flopr.v" "$LAB8_DIR/rtl/flopenr.v" \
    "$LAB8_DIR/tb/tb_mux2.v" "$LAB8_DIR/tb/tb_flopenr.v"

vsim -voptargs="+acc" -wlf "$LOG_DIR/WF01.wlf" work_base.tb_flopenr work_base.tb_mux2
onfinish stop

catch {
    delete wave *
    add wave -noupdate -group "flopenr vs flopr (PC Register Hold Test)" -radix binary      /tb_flopenr/clk
    add wave -noupdate -group "flopenr vs flopr (PC Register Hold Test)" -radix binary      /tb_flopenr/reset
    add wave -noupdate -group "flopenr vs flopr (PC Register Hold Test)" -radix binary      /tb_flopenr/en
    add wave -noupdate -group "flopenr vs flopr (PC Register Hold Test)" -radix hexadecimal /tb_flopenr/d
    add wave -noupdate -group "flopenr vs flopr (PC Register Hold Test)" -radix hexadecimal /tb_flopenr/q
    add wave -noupdate -group "flopenr vs flopr (PC Register Hold Test)" -radix hexadecimal /tb_flopenr/qe

    add wave -noupdate -group "mux2 (4-bit 2:1 Multiplexer)"             -radix binary      /tb_mux2/s
    add wave -noupdate -group "mux2 (4-bit 2:1 Multiplexer)"             -radix hexadecimal /tb_mux2/d0
    add wave -noupdate -group "mux2 (4-bit 2:1 Multiplexer)"             -radix hexadecimal /tb_mux2/d1
    add wave -noupdate -group "mux2 (4-bit 2:1 Multiplexer)"             -radix hexadecimal /tb_mux2/y
    add wave -noupdate -group "mux2 (4-bit 2:1 Multiplexer)"             -radix hexadecimal /tb_mux2/expected

    configure wave -namecolwidth 250
    configure wave -valuecolwidth 110
    configure wave -timelineunits ns
}

catch { log -r /* }
# First run completes tb_flopenr at 46 ns ($finish stopped by onfinish stop); second run finishes tb_mux2 at 512 ns
run -all
run -all

catch {
    wave cursor delete -all
    wave cursor add -time 15ns  -name "en=1 load 0x4"      -lock 1
    wave cursor add -time 25ns  -name "en=1 load 0x44"     -lock 1
    wave cursor add -time 35ns  -name "en=0 HOLD qe=0x44"  -lock 1
    wave cursor add -time 45ns  -name "en=1 load 0x88"     -lock 1
    wave zoom range 0ns 55ns
    update
}
echo "WF01 ready (zoomed 0..55 ns to highlight flopenr en=0 hold; use 'wave zoom full' to see all 512 mux2 vectors)."
echo "Export GUI screenshot via: File -> Export -> Image... -> simulation/questa/screenshots/WF01_mux2_flopenr.png"
