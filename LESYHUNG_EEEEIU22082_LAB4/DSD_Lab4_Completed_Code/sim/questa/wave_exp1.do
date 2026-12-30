# wave_exp1.do - Experiment 1: PC Register (flopr / flopenr)
if {[file exists "rtl/alu.v"]} { set PROJ_DIR [pwd] } elseif {[file exists "../rtl/alu.v"]} { set PROJ_DIR [file normalize ".."] } else { set PROJ_DIR [file normalize "../.."] }
cd "$PROJ_DIR/sim/out"
vsim -voptargs="+acc" -wlf "$PROJ_DIR/sim/out/native/EXP01_PC_Register.wlf" work.tb_flopenr
onfinish stop
log -r /*

add wave -noupdate -divider {CLOCK AND CONTROL}
add wave -noupdate -radix binary /tb_flopenr/clk
add wave -noupdate -radix binary /tb_flopenr/reset
add wave -noupdate -radix binary /tb_flopenr/en

add wave -noupdate -divider {DATA INPUT}
add wave -noupdate -radix hexadecimal /tb_flopenr/d

add wave -noupdate -divider {REGISTER OUTPUTS}
add wave -noupdate -radix hexadecimal -label {q (flopr)}   /tb_flopenr/q
add wave -noupdate -radix hexadecimal -label {qe (flopenr)} /tb_flopenr/qe

add wave -noupdate -divider {VERIFICATION}
add wave -noupdate -radix unsigned /tb_flopenr/errors

configure wave -namecolwidth 170
configure wave -valuecolwidth 100
configure wave -signalnamewidth 1
configure wave -timelineunits ns
run -all
wave zoom range 0ns 55ns
