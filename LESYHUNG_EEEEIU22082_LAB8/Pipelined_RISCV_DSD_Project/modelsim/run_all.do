# run_all.do - Batch Questa/ModelSim regression for all DSD Lab 8 testbenches
if {![file exists src/top.v] && [file exists ../src/top.v]} {
    cd ..
}
file mkdir results/modelsim/transcripts
file mkdir results/modelsim/waveforms

do modelsim/compile.do

# Helper to run a testbench and capture its Questa transcript + VCD
proc run_tb {name top args vcd_out} {
    puts ">>> Running Questa: $name ($top $args)"
    set cmd [concat [list vsim -c -voptargs=+acc] $args [list work.$top]]
    eval $cmd
    if {$vcd_out ne ""} {
        vcd file $vcd_out
        vcd add -r /$top/*
    }
    onfinish stop
    run -all
    if {$vcd_out ne ""} {
        vcd flush
    }
    quit -sim
}

# Unit tests (Labs 1-6)
run_tb "tb_flops"      tb_flops      {} results/modelsim/waveforms/pipeline_registers.vcd
run_tb "tb_mux"        tb_mux        {} ""
run_tb "tb_extend"     tb_extend     {} ""
run_tb "tb_alu"        tb_alu        {} results/modelsim/waveforms/alu_operations.vcd
run_tb "tb_regfile"    tb_regfile    {} results/modelsim/waveforms/regfile_timing.vcd
run_tb "tb_mem"        tb_mem        {} ""
run_tb "tb_decoders"   tb_decoders   {} ""
run_tb "tb_controller" tb_controller {} results/modelsim/waveforms/controller_pipeline.vcd
run_tb "tb_hazard"     tb_hazard     {} ""

# Partial pipelines (Labs 7-11)
run_tb "tb_step1"      tb_step1      {} results/modelsim/waveforms/fetch_stage.vcd
run_tb "tb_step2"      tb_step2      {} ""
run_tb "tb_step3"      tb_step3      {} results/modelsim/waveforms/decode_stage.vcd
run_tb "tb_step4"      tb_step4      {} results/modelsim/waveforms/execute_stage.vcd
run_tb "tb_step5"      tb_step5      {} results/modelsim/waveforms/memory_stage.vcd

# Complete processor directed tests (Labs 13-15)
run_tb "top_riscvtest"  tb_top {+dir=sim/riscvtest +trace}  results/modelsim/waveforms/complete_processor.vcd
run_tb "top_t1_forward" tb_top {+dir=sim/t1_forward +trace} results/modelsim/waveforms/forwarding.vcd
run_tb "top_t2_lwstall" tb_top {+dir=sim/t2_lwstall +trace} results/modelsim/waveforms/load_use_stall.vcd
run_tb "top_t3_branch"  tb_top {+dir=sim/t3_branch +trace}  results/modelsim/waveforms/branch_flush.vcd
run_tb "textbook_tb"    testbench {} ""

# FPGA board wrapper, DE2-115 top-level, and demos (Lab 17)
run_tb "tb_board"       tb_board   {} results/modelsim/waveforms/fpga_board.vcd
run_tb "tb_demos"       tb_demos   {} ""
run_tb "tb_de2_115"     tb_de2_115 {} ""

puts "=== Questa run_all.do complete ==="
quit -f
