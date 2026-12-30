# wave_exp6.do - Experiment 6: Sign Extension (signext) and Shift Left 2 (sl2)
# Note: see wave_exp6_mux2.do for the 2-to-1 multiplexer (tb_mux2) waveform.
if {[file exists "rtl/alu.v"]} { set PROJ_DIR [pwd] } elseif {[file exists "../rtl/alu.v"]} { set PROJ_DIR [file normalize ".."] } else { set PROJ_DIR [file normalize "../.."] }
cd "$PROJ_DIR/sim/out"
vsim -voptargs="+acc" -wlf "$PROJ_DIR/sim/out/native/EXP06_MUX_SignExt_Shift.wlf" work.tb_signext
onfinish stop
log -r /*

add wave -noupdate -divider {16-BIT IMMEDIATE INPUT}
add wave -noupdate -radix hexadecimal /tb_signext/imm

add wave -noupdate -divider {SIGN EXTENSION (signext)}
add wave -noupdate -radix hexadecimal /tb_signext/se
add wave -noupdate -radix hexadecimal /tb_signext/exp_se

add wave -noupdate -divider {SHIFT LEFT 2 (sl2)}
add wave -noupdate -radix hexadecimal /tb_signext/sh
add wave -noupdate -radix hexadecimal /tb_signext/exp_sh

add wave -noupdate -divider {VERIFICATION}
add wave -noupdate -radix unsigned /tb_signext/errors

configure wave -namecolwidth 170
configure wave -valuecolwidth 110
configure wave -signalnamewidth 1
configure wave -timelineunits ns
run -all
wave zoom range 0ns 5ns
