# wave_exp2.do - Experiment 2: 32-bit Adder
if {[file exists "rtl/alu.v"]} { set PROJ_DIR [pwd] } elseif {[file exists "../rtl/alu.v"]} { set PROJ_DIR [file normalize ".."] } else { set PROJ_DIR [file normalize "../.."] }
cd "$PROJ_DIR/sim/out"
vsim -voptargs="+acc" -wlf "$PROJ_DIR/sim/out/native/EXP02_32bit_Adder.wlf" work.tb_adder
onfinish stop
log -r /*

add wave -noupdate -divider {ADDER OPERANDS (32-BIT)}
add wave -noupdate -radix hexadecimal /tb_adder/a
add wave -noupdate -radix hexadecimal /tb_adder/b

add wave -noupdate -divider {SUM OUTPUT}
add wave -noupdate -radix hexadecimal /tb_adder/y

add wave -noupdate -divider {VERIFICATION}
add wave -noupdate -radix unsigned /tb_adder/i
add wave -noupdate -radix unsigned /tb_adder/errors

configure wave -namecolwidth 170
configure wave -valuecolwidth 110
configure wave -signalnamewidth 1
configure wave -timelineunits ns
run -all
wave zoom range 0ns 10ns
