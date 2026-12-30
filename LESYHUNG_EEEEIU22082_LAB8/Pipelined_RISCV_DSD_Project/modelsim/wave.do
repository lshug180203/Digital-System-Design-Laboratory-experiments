# wave.do - Complete Pipelined RISC-V Waveform Configuration (grouped by stage)
onerror {resume}
quietly WaveActivateNextPane {} 0

add wave -noupdate -divider {Clock & Reset}
add wave -noupdate /tb_top/clk
add wave -noupdate /tb_top/reset
add wave -noupdate -radix unsigned /tb_top/cycle

add wave -noupdate -divider {Fetch Stage (IF)}
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/PCF
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/InstrF
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/PCPlus4F
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/PCNextF

add wave -noupdate -divider {Decode Stage (ID)}
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/PCD
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/InstrD
add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/Rs1D
add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/Rs2D
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/RD1D
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/RD2D
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/ImmExtD

add wave -noupdate -divider {Execute Stage (EX)}
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/PCE
add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/Rs1E
add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/Rs2E
add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/RdE
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/SrcAE
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/SrcBE
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/WriteDataE
add wave -noupdate -radix binary /tb_top/dut/rv/dp/ALUControlE
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/ALUResultE
add wave -noupdate -radix binary /tb_top/dut/rv/dp/ZeroE
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/PCTargetE
add wave -noupdate -radix binary /tb_top/dut/rv/dp/PCSrcE

add wave -noupdate -divider {Memory Stage (MEM)}
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/ALUResultM
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/WriteDataM
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/ReadDataM
add wave -noupdate -radix binary /tb_top/dut/rv/dp/MemWriteM
add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/RdM
add wave -noupdate -radix binary /tb_top/dut/rv/RegWriteM

add wave -noupdate -divider {Writeback Stage (WB)}
add wave -noupdate -radix hexadecimal /tb_top/dut/rv/dp/ResultW
add wave -noupdate -radix binary /tb_top/dut/rv/dp/RegWriteW
add wave -noupdate -radix unsigned /tb_top/dut/rv/dp/RdW

add wave -noupdate -divider {Hazard Unit}
add wave -noupdate -radix binary /tb_top/dut/rv/ForwardAE
add wave -noupdate -radix binary /tb_top/dut/rv/ForwardBE
add wave -noupdate -radix binary /tb_top/dut/rv/StallF
add wave -noupdate -radix binary /tb_top/dut/rv/StallD
add wave -noupdate -radix binary /tb_top/dut/rv/FlushD
add wave -noupdate -radix binary /tb_top/dut/rv/FlushE

configure wave -namecolwidth 260
configure wave -valuecolwidth 100
configure wave -signalnamewidth 1
configure wave -timelineunits ns
WaveRestoreCursors {{Cursor 1} {120 ns} 0} {{Cursor 2} {190 ns} 0} {{Cursor 3} {270 ns} 0}
wave zoom full
