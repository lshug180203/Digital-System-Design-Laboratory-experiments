# wave_exp5.do - Experiment 5: Instruction Fetch Datapath
if {[file exists "rtl/alu.v"]} { set PROJ_DIR [pwd] } elseif {[file exists "../rtl/alu.v"]} { set PROJ_DIR [file normalize ".."] } else { set PROJ_DIR [file normalize "../.."] }
cd "$PROJ_DIR/sim/out"
vsim -voptargs="+acc" -wlf "$PROJ_DIR/sim/out/native/EXP05_Instruction_Fetch.wlf" work.tb_fetch
onfinish stop
log -r /*

add wave -noupdate -divider {CLOCK AND CONTROL}
add wave -noupdate -radix binary /tb_fetch/clk
add wave -noupdate -radix binary /tb_fetch/reset
add wave -noupdate -radix binary /tb_fetch/en

add wave -noupdate -divider {FETCH DATAPATH}
add wave -noupdate -radix hexadecimal /tb_fetch/pc
add wave -noupdate -radix hexadecimal /tb_fetch/instr

add wave -noupdate -divider {VERIFICATION}
add wave -noupdate -radix unsigned /tb_fetch/cycle
add wave -noupdate -radix unsigned /tb_fetch/errors

configure wave -namecolwidth 170
configure wave -valuecolwidth 110
configure wave -signalnamewidth 1
configure wave -timelineunits ns
run -all
wave zoom range 0ns 145ns
