# wave.do - Reusable waveform configuration builder for WF01..WF08 in QuestaSim
# Usage in Questa GUI:
#   vsim -voptargs="+acc" work.tb_top_manual
#   set WF_GROUP WF07
#   do wave.do

if {![info exists WF_GROUP]} {
    set WF_GROUP WF07
}

catch {delete wave *}
configure wave -namecolwidth 230
configure wave -valuecolwidth 110
configure wave -signalnamewidth 1
configure wave -timelineunits ns

switch $WF_GROUP {
    "WF01" {
        add wave -divider "WF01 - Building Blocks (flopenr, mux4, signext, sl2)"
        catch {add wave -radix binary /tb_building_blocks_wave/clk /tb_building_blocks_wave/reset /tb_building_blocks_wave/en}
        catch {add wave -radix hex /tb_building_blocks_wave/d /tb_building_blocks_wave/q}
        catch {add wave -radix binary /tb_building_blocks_wave/sel}
        catch {add wave -radix hex /tb_building_blocks_wave/d0 /tb_building_blocks_wave/d1 /tb_building_blocks_wave/d2 /tb_building_blocks_wave/d3 /tb_building_blocks_wave/mux_y}
        catch {add wave -radix hex /tb_building_blocks_wave/imm /tb_building_blocks_wave/signimm /tb_building_blocks_wave/signimm_sl2}
    }
    "WF02" {
        add wave -divider "WF02 - ALU & ALU Decoder"
        catch {add wave -radix hex /tb_alu/a /tb_alu/b /tb_alu/result}
        catch {add wave -radix binary /tb_alu/alucontrol /tb_alu/zero /tb_alu/dut/ovf}
        catch {add wave -radix binary /tb_aludec/aluop /tb_aludec/funct /tb_aludec/alucontrol}
    }
    "WF03" {
        add wave -divider "WF03 - Register File (32x32)"
        add wave -radix binary /tb_regfile/clk /tb_regfile/we3
        add wave -radix unsigned /tb_regfile/ra1 /tb_regfile/ra2 /tb_regfile/wa3
        add wave -radix hex /tb_regfile/wd3 /tb_regfile/rd1 /tb_regfile/rd2
    }
    "WF04" {
        add wave -divider "WF04 - Unified Memory (64x32)"
        add wave -radix binary /tb_mem/clk /tb_mem/we
        add wave -radix hex /tb_mem/a /tb_mem/wd /tb_mem/rd
    }
    "WF05" {
        add wave -divider "WF05 - Fetch Datapath (Lab 6)"
        add wave -radix binary /tb_dp_fetch/clk /tb_dp_fetch/reset /tb_dp_fetch/pcen /tb_dp_fetch/irwrite
        add wave -radix hex /tb_dp_fetch/pc /tb_dp_fetch/adr /tb_dp_fetch/readdata /tb_dp_fetch/instr /tb_dp_fetch/dut/aluresult
    }
    "WF06" {
        add wave -divider "WF06 - Main Controller Moore FSM & PCEn/ALUControl (Lab 9 & 12)"
        catch {add wave -radix binary /tb_maindec/clk /tb_maindec/reset /tb_maindec/op}
        catch {add wave -radix unsigned /tb_maindec/state /tb_maindec/dut/nextstate}
        catch {add wave -radix binary /tb_maindec/pcwrite /tb_maindec/memwrite /tb_maindec/irwrite /tb_maindec/regwrite}
        catch {add wave -radix binary /tb_maindec/alusrca /tb_maindec/branch /tb_maindec/bne /tb_maindec/iord /tb_maindec/memtoreg /tb_maindec/regdst}
        catch {add wave -radix binary /tb_maindec/alusrcb /tb_maindec/pcsrc /tb_maindec/aluop}
        catch {add wave -radix binary /tb_controller/clk /tb_controller/reset /tb_controller/op /tb_controller/funct /tb_controller/zero /tb_controller/pcen /tb_controller/alucontrol}
    }
    "WF07" {
        add wave -divider "WF07 - Complete Multicycle MIPS Processor (Lab 10)"
        add wave -radix binary /tb_top_manual/clk /tb_top_manual/reset
        add wave -radix unsigned /tb_top_manual/dut/mips/c/md/state
        add wave -radix hex /tb_top_manual/dut/mips/dp/pc /tb_top_manual/dut/mips/dp/instr
        add wave -divider "ALU & Datapath"
        add wave -radix hex /tb_top_manual/dut/mips/dp/srca /tb_top_manual/dut/mips/dp/srcb
        add wave -radix hex /tb_top_manual/dut/mips/dp/aluresult /tb_top_manual/dut/mips/dp/aluout
        add wave -radix binary /tb_top_manual/dut/mips/zero /tb_top_manual/dut/mips/pcen
        add wave -divider "Register & Memory Writes"
        add wave -radix binary /tb_top_manual/dut/mips/regwrite /tb_top_manual/memwrite
        add wave -radix unsigned /tb_top_manual/dut/mips/dp/writereg
        add wave -radix hex /tb_top_manual/dut/mips/dp/wd3 /tb_top_manual/adr /tb_top_manual/writedata /tb_top_manual/dut/readdata
    }
    "WF08" {
        add wave -divider "WF08 - DE2-115 FPGA Wrapper (Lab 11)"
        add wave -radix binary /tb_cpu_board/clk /tb_cpu_board/btn_reset /tb_cpu_board/btn_step /tb_cpu_board/run /tb_cpu_board/cclk
        add wave -radix unsigned /tb_cpu_board/state
        add wave -radix hex /tb_cpu_board/dut/pc /tb_cpu_board/dut/instr /tb_cpu_board/dut/aluout
        add wave -radix unsigned /tb_cpu_board/dut/cycles
        add wave -radix binary /tb_cpu_board/mw /tb_cpu_board/done
        add wave -radix binary /tb_cpu_board/sel
        add wave -radix unsigned /tb_cpu_board/addr
        add wave -radix hex /tb_cpu_board/value
    }
}

catch {wave zoom full}
