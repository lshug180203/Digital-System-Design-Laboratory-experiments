# wave_exp9.do - Experiment 9: 64 x 32-bit Data Memory (RAM)
if {[file exists "rtl/alu.v"]} { set PROJ_DIR [pwd] } elseif {[file exists "../rtl/alu.v"]} { set PROJ_DIR [file normalize ".."] } else { set PROJ_DIR [file normalize "../.."] }
cd "$PROJ_DIR/sim/out"
vsim -voptargs="+acc" -wlf "$PROJ_DIR/sim/out/native/EXP09_Data_Memory.wlf" work.tb_dmem
onfinish stop
log -r /*

add wave -noupdate -divider {CLOCK AND WRITE ENABLE}
add wave -noupdate -radix binary /tb_dmem/clk
add wave -noupdate -radix binary /tb_dmem/we

add wave -noupdate -divider {DATA MEMORY INTERFACE}
add wave -noupdate -radix hexadecimal /tb_dmem/a
add wave -noupdate -radix hexadecimal /tb_dmem/wd
add wave -noupdate -radix hexadecimal /tb_dmem/rd

add wave -noupdate -divider {DEBUG READ PORT}
add wave -noupdate -radix unsigned    -label {a2 (debug)}  /tb_dmem/dut/a2
add wave -noupdate -radix hexadecimal -label {rd2 (debug)} /tb_dmem/dut/rd2

add wave -noupdate -divider {VERIFICATION}
add wave -noupdate -radix unsigned /tb_dmem/errors

configure wave -namecolwidth 170
configure wave -valuecolwidth 110
configure wave -signalnamewidth 1
configure wave -timelineunits ns
run -all
wave zoom range 0ns 105ns
