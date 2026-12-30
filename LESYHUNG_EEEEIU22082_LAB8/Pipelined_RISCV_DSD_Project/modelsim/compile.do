# compile.do - Compile DSD Lab 8 Pipelined RISC-V RTL, steps, FPGA wrapper, and testbenches in Questa/ModelSim
if {![file exists src/top.v] && [file exists ../src/top.v]} {
    cd ..
}

if {[file exists modelsim/work]} {
    vdel -lib modelsim/work -all
}
vlib modelsim/work
vmap work modelsim/work

# 1. Core RTL building blocks and complete processor (src/)
vlog -work work -vlog01compat \
    src/flopr.v \
    src/flopenr.v \
    src/floprc.v \
    src/flopenrc.v \
    src/mux2.v \
    src/mux3.v \
    src/adder.v \
    src/extend.v \
    src/alu.v \
    src/regfile.v \
    src/imem.v \
    src/dmem.v \
    src/maindec.v \
    src/aludec.v \
    src/controller.v \
    src/hazard.v \
    src/datapath.v \
    src/riscv.v \
    src/top.v

# 2. Intermediate pipeline steps (steps/)
vlog -work work -vlog01compat \
    steps/forward.v \
    steps/hazard_ls.v \
    steps/step1_fetch.v \
    steps/step2_decode.v \
    steps/step3_decode_ctrl.v \
    steps/step4_execute.v \
    steps/step5_memory.v \
    steps/step6_writeback.v \
    steps/step7_forward.v \
    steps/step8_stall.v

# 3. FPGA wrapper & debug modules (fpga/)
vlog -work work -vlog01compat \
    fpga/imem_rom.v \
    fpga/debounce.v \
    fpga/hex7seg.v \
    fpga/lab_demos.v \
    fpga/regfile_dbg.v \
    fpga/dmem_dbg.v \
    fpga/datapath_dbg.v \
    fpga/riscv_dbg.v \
    fpga/cpu_board.v \
    fpga/de2_115/top_de2_115.v

# 4. Unit, step, system, and board testbenches (tb/)
vlog -work work -vlog01compat \
    tb/tb_flops.v \
    tb/tb_mux.v \
    tb/tb_extend.v \
    tb/tb_alu.v \
    tb/tb_regfile.v \
    tb/tb_mem.v \
    tb/tb_decoders.v \
    tb/tb_controller.v \
    tb/tb_hazard.v \
    tb/tb_step1.v \
    tb/tb_step2.v \
    tb/tb_step3.v \
    tb/tb_step4.v \
    tb/tb_step5.v \
    tb/tb_top.v \
    tb/testbench.v \
    tb/tb_board.v \
    tb/tb_demos.v \
    tb/tb_de2_115.v

echo "=== Questa compilation complete ==="
