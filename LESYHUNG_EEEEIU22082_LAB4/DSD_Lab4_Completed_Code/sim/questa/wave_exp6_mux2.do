# wave_exp6_mux2.do - Experiment 6A: Parameterized 2-to-1 Multiplexer (tb_mux2)
if {[file exists "rtl/alu.v"]} { set PROJ_DIR [pwd] } elseif {[file exists "../rtl/alu.v"]} { set PROJ_DIR [file normalize ".."] } else { set PROJ_DIR [file normalize "../.."] }
cd "$PROJ_DIR/sim/out"
vsim -voptargs="+acc" -wlf "$PROJ_DIR/sim/out/native/EXP06_MUX2.wlf" work.tb_mux2
onfinish stop
log -r /*

add wave -noupdate -divider {MULTIPLEXER INPUTS}
add wave -noupdate -radix binary      /tb_mux2/s
add wave -noupdate -radix hexadecimal /tb_mux2/d0
add wave -noupdate -radix hexadecimal /tb_mux2/d1

add wave -noupdate -divider {MULTIPLEXER OUTPUT}
add wave -noupdate -radix hexadecimal /tb_mux2/y
add wave -noupdate -radix hexadecimal /tb_mux2/expected

add wave -noupdate -divider {VERIFICATION}
add wave -noupdate -radix unsigned /tb_mux2/i
add wave -noupdate -radix unsigned /tb_mux2/errors

configure wave -namecolwidth 170
configure wave -valuecolwidth 110
configure wave -signalnamewidth 1
configure wave -timelineunits ns
run -all
wave zoom range 248ns 268ns
