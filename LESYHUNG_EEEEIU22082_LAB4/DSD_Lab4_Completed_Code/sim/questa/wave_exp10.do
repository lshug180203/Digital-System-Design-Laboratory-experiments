# wave_exp10.do - Experiment 10: Register File + ALU (R-Type Datapath)
if {[file exists "rtl/alu.v"]} { set PROJ_DIR [pwd] } elseif {[file exists "../rtl/alu.v"]} { set PROJ_DIR [file normalize ".."] } else { set PROJ_DIR [file normalize "../.."] }
cd "$PROJ_DIR/sim/out"
vsim -voptargs="+acc" -wlf "$PROJ_DIR/sim/out/native/EXP10_Register_File_ALU.wlf" work.tb_rtype_dp
onfinish stop
log -r /*

add wave -noupdate -divider {CLOCK AND CONTROL}
add wave -noupdate -radix binary /tb_rtype_dp/clk
add wave -noupdate -radix binary /tb_rtype_dp/we
add wave -noupdate -radix binary /tb_rtype_dp/load
add wave -noupdate -radix binary /tb_rtype_dp/alucontrol

add wave -noupdate -divider {REGISTER ADDRESSES}
add wave -noupdate -radix unsigned /tb_rtype_dp/rs
add wave -noupdate -radix unsigned /tb_rtype_dp/rt
add wave -noupdate -radix unsigned /tb_rtype_dp/rd

add wave -noupdate -divider {R-TYPE DATAPATH}
add wave -noupdate -radix hexadecimal /tb_rtype_dp/imm
add wave -noupdate -radix hexadecimal /tb_rtype_dp/srca
add wave -noupdate -radix hexadecimal /tb_rtype_dp/srcb
add wave -noupdate -radix hexadecimal /tb_rtype_dp/aluout
add wave -noupdate -radix hexadecimal /tb_rtype_dp/rdval
add wave -noupdate -radix binary      /tb_rtype_dp/zero

add wave -noupdate -divider {VERIFICATION}
add wave -noupdate -radix unsigned /tb_rtype_dp/errors

configure wave -namecolwidth 170
configure wave -valuecolwidth 110
configure wave -signalnamewidth 1
configure wave -timelineunits ns
run -all
wave zoom range 0ns 205ns
