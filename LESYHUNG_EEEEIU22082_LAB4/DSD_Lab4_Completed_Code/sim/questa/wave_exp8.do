# wave_exp8.do - Experiment 8: 32-bit MIPS ALU
if {[file exists "rtl/alu.v"]} { set PROJ_DIR [pwd] } elseif {[file exists "../rtl/alu.v"]} { set PROJ_DIR [file normalize ".."] } else { set PROJ_DIR [file normalize "../.."] }
cd "$PROJ_DIR/sim/out"
vsim -voptargs="+acc" -wlf "$PROJ_DIR/sim/out/native/EXP08_ALU.wlf" work.tb_alu
onfinish stop
log -r /*

add wave -noupdate -divider {ALU CONTROL}
add wave -noupdate -radix binary /tb_alu/alucontrol

add wave -noupdate -divider {ALU OPERANDS (32-BIT)}
add wave -noupdate -radix hexadecimal /tb_alu/a
add wave -noupdate -radix hexadecimal /tb_alu/b

add wave -noupdate -divider {ALU OUTPUTS}
add wave -noupdate -radix hexadecimal /tb_alu/result
add wave -noupdate -radix binary      /tb_alu/zero

add wave -noupdate -divider {EXPECTED AND CHECK}
add wave -noupdate -radix hexadecimal /tb_alu/exp_result
add wave -noupdate -radix binary      /tb_alu/exp_zero
add wave -noupdate -radix unsigned    /tb_alu/errors

configure wave -namecolwidth 170
configure wave -valuecolwidth 110
configure wave -signalnamewidth 1
configure wave -timelineunits ns
run -all
wave zoom range 0ns 16ns
