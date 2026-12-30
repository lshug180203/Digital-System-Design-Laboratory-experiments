# wave_exp4.do - Experiment 4: Instruction Memory (ROM)
if {[file exists "rtl/alu.v"]} { set PROJ_DIR [pwd] } elseif {[file exists "../rtl/alu.v"]} { set PROJ_DIR [file normalize ".."] } else { set PROJ_DIR [file normalize "../.."] }
cd "$PROJ_DIR/sim/out"
vsim -voptargs="+acc" -wlf "$PROJ_DIR/sim/out/native/EXP04_Instruction_Memory.wlf" work.tb_imem
onfinish stop
log -r /*

add wave -noupdate -divider {INSTRUCTION MEMORY INTERFACE}
add wave -noupdate -radix unsigned    -label {word_addr a[5:0]} /tb_imem/a
add wave -noupdate -radix hexadecimal -label {instr rd[31:0]}   /tb_imem/rd

add wave -noupdate -divider {VERIFICATION}
add wave -noupdate -radix unsigned /tb_imem/i
add wave -noupdate -radix unsigned /tb_imem/errors

configure wave -namecolwidth 230
configure wave -valuecolwidth 110
configure wave -signalnamewidth 1
configure wave -timelineunits ns
run -all
wave zoom range 0ns 12ns
