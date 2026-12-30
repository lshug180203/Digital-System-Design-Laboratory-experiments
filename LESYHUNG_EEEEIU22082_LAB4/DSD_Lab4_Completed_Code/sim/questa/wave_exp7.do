# wave_exp7.do - Experiment 7: 32 x 32-bit Register File
if {[file exists "rtl/alu.v"]} { set PROJ_DIR [pwd] } elseif {[file exists "../rtl/alu.v"]} { set PROJ_DIR [file normalize ".."] } else { set PROJ_DIR [file normalize "../.."] }
cd "$PROJ_DIR/sim/out"
vsim -voptargs="+acc" -wlf "$PROJ_DIR/sim/out/native/EXP07_Register_File.wlf" work.tb_regfile
onfinish stop
log -r /*

add wave -noupdate -divider {CLOCK AND WRITE PORT}
add wave -noupdate -radix binary      /tb_regfile/clk
add wave -noupdate -radix binary      /tb_regfile/we3
add wave -noupdate -radix unsigned    /tb_regfile/wa3
add wave -noupdate -radix hexadecimal /tb_regfile/wd3

add wave -noupdate -divider {COMBINATIONAL READ PORTS}
add wave -noupdate -radix unsigned    /tb_regfile/ra1
add wave -noupdate -radix hexadecimal /tb_regfile/rd1
add wave -noupdate -radix unsigned    /tb_regfile/ra2
add wave -noupdate -radix hexadecimal /tb_regfile/rd2
add wave -noupdate -radix unsigned    /tb_regfile/ra3
add wave -noupdate -radix hexadecimal /tb_regfile/rd3

add wave -noupdate -divider {VERIFICATION}
add wave -noupdate -radix unsigned /tb_regfile/errors

configure wave -namecolwidth 170
configure wave -valuecolwidth 110
configure wave -signalnamewidth 1
configure wave -timelineunits ns
run -all
wave zoom range 314ns 327ns
