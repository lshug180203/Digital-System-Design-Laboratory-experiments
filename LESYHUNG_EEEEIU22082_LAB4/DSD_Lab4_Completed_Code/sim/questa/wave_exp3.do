# wave_exp3.do - Experiment 3: Datapath PC = PC + 4
if {[file exists "rtl/alu.v"]} { set PROJ_DIR [pwd] } elseif {[file exists "../rtl/alu.v"]} { set PROJ_DIR [file normalize ".."] } else { set PROJ_DIR [file normalize "../.."] }
cd "$PROJ_DIR/sim/out"
vsim -voptargs="+acc" -wlf "$PROJ_DIR/sim/out/native/EXP03_PC_Increment.wlf" work.tb_pc_inc
onfinish stop
log -r /*

add wave -noupdate -divider {CLOCK AND CONTROL}
add wave -noupdate -radix binary /tb_pc_inc/clk
add wave -noupdate -radix binary /tb_pc_inc/reset
add wave -noupdate -radix binary /tb_pc_inc/en

add wave -noupdate -divider {PROGRAM COUNTER}
add wave -noupdate -radix hexadecimal /tb_pc_inc/pc
add wave -noupdate -radix hexadecimal /tb_pc_inc/pcplus4

add wave -noupdate -divider {REFERENCE MODEL}
add wave -noupdate -radix hexadecimal /tb_pc_inc/exp_pc
add wave -noupdate -radix unsigned    /tb_pc_inc/errors

configure wave -namecolwidth 170
configure wave -valuecolwidth 110
configure wave -signalnamewidth 1
configure wave -timelineunits ns
run -all
wave zoom range 0ns 180ns
