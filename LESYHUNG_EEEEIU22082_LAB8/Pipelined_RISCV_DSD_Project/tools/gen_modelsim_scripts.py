#!/usr/bin/env python3
"""gen_modelsim_scripts.py - Generate all 12 dedicated Questa/ModelSim .do scripts under modelsim/."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MS = os.path.join(ROOT, "modelsim")

SCRIPTS = {
    "sim_pipeline_registers.do": ("tb_flops", "", "pipeline_registers.vcd", [
        ("Clock & Controls", [
            ("-radix binary", "/tb_flops/clk"),
            ("-radix binary", "/tb_flops/reset"),
            ("-radix binary", "/tb_flops/en"),
            ("-radix binary", "/tb_flops/clear"),
            ("-radix hexadecimal", "/tb_flops/d"),
        ]),
        ("Register Outputs (q)", [
            ("-radix hexadecimal", "/tb_flops/u_r/q"),
            ("-radix hexadecimal", "/tb_flops/u_en/q"),
            ("-radix hexadecimal", "/tb_flops/u_rc/q"),
            ("-radix hexadecimal", "/tb_flops/u_enc/q"),
        ]),
    ]),
    "sim_alu.do": ("tb_alu", "", "alu_operations.vcd", [
        ("ALU Inputs & Outputs", [
            ("-radix binary", "/tb_alu/dut/alucontrol"),
            ("-radix hexadecimal", "/tb_alu/dut/a"),
            ("-radix hexadecimal", "/tb_alu/dut/b"),
            ("-radix hexadecimal", "/tb_alu/dut/sum"),
            ("-radix binary", "/tb_alu/dut/v"),
            ("-radix hexadecimal", "/tb_alu/dut/result"),
            ("-radix binary", "/tb_alu/dut/zero"),
        ]),
    ]),
    "sim_regfile_timing.do": ("tb_regfile", "", "regfile_timing.vcd", [
        ("Clock & Write Control", [
            ("-radix binary", "/tb_regfile/clk"),
            ("-radix binary", "/tb_regfile/we3"),
            ("-radix unsigned", "/tb_regfile/a3"),
            ("-radix hexadecimal", "/tb_regfile/wd3"),
        ]),
        ("Combinational Read Ports", [
            ("-radix unsigned", "/tb_regfile/a1"),
            ("-radix hexadecimal", "/tb_regfile/rd1"),
            ("-radix unsigned", "/tb_regfile/a2"),
            ("-radix hexadecimal", "/tb_regfile/rd2"),
        ]),
    ]),
    "sim_controller_pipeline.do": ("tb_controller", "", "controller_pipeline.vcd", [
        ("Clock, Reset & Cycle", [
            ("-radix binary", "/tb_controller/clk"),
            ("-radix binary", "/tb_controller/reset"),
            ("-radix unsigned", "/tb_controller/cycle"),
            ("-radix binary", "/tb_controller/FlushE"),
            ("-radix binary", "/tb_controller/ZeroE"),
        ]),
        ("Stage Instructions", [
            ("-radix hexadecimal", "/tb_controller/instrD"),
            ("-radix ascii", "/tb_controller/nD"),
            ("-radix ascii", "/tb_controller/nE"),
            ("-radix ascii", "/tb_controller/nM"),
            ("-radix ascii", "/tb_controller/nW"),
        ]),
        ("Decode Control", [
            ("-radix binary", "/tb_controller/ImmSrcD"),
        ]),
        ("Execute Control", [
            ("-radix binary", "/tb_controller/ALUControlE"),
            ("-radix binary", "/tb_controller/ALUSrcE"),
            ("-radix binary", "/tb_controller/ResultSrcE0"),
            ("-radix binary", "/tb_controller/PCSrcE"),
        ]),
        ("Memory Control", [
            ("-radix binary", "/tb_controller/MemWriteM"),
            ("-radix binary", "/tb_controller/RegWriteM"),
        ]),
        ("Writeback Control", [
            ("-radix binary", "/tb_controller/RegWriteW"),
            ("-radix binary", "/tb_controller/ResultSrcW"),
        ]),
    ]),
    "sim_fetch_stage.do": ("tb_step1", "", "fetch_stage.vcd", [
        ("Fetch Stage (Step 1)", [
            ("-radix binary", "/tb_step1/clk"),
            ("-radix binary", "/tb_step1/reset"),
            ("-radix binary", "/tb_step1/PCSrcE"),
            ("-radix hexadecimal", "/tb_step1/PCTargetE"),
            ("-radix hexadecimal", "/tb_step1/dut/PCNextF"),
            ("-radix hexadecimal", "/tb_step1/PCF"),
            ("-radix hexadecimal", "/tb_step1/PCPlus4F"),
            ("-radix hexadecimal", "/tb_step1/InstrF"),
        ]),
    ]),
    "sim_decode_stage.do": ("tb_step3", "", "decode_stage.vcd", [
        ("Decode Datapath (Step 3)", [
            ("-radix binary", "/tb_step3/clk"),
            ("-radix binary", "/tb_step3/reset"),
            ("-radix hexadecimal", "/tb_step3/PCD"),
            ("-radix hexadecimal", "/tb_step3/InstrD"),
            ("-radix unsigned", "/tb_step3/dut/Rs1D"),
            ("-radix unsigned", "/tb_step3/dut/Rs2D"),
            ("-radix hexadecimal", "/tb_step3/RD1D"),
            ("-radix hexadecimal", "/tb_step3/RD2D"),
            ("-radix hexadecimal", "/tb_step3/ImmExtD"),
        ]),
        ("Decode Control Signals", [
            ("-radix binary", "/tb_step3/ImmSrcD"),
            ("-radix binary", "/tb_step3/RegWriteD"),
            ("-radix binary", "/tb_step3/ALUSrcD"),
            ("-radix binary", "/tb_step3/MemWriteD"),
            ("-radix binary", "/tb_step3/ResultSrcD"),
            ("-radix binary", "/tb_step3/BranchD"),
            ("-radix binary", "/tb_step3/JumpD"),
            ("-radix binary", "/tb_step3/ALUControlD"),
        ]),
    ]),
    "sim_execute_stage.do": ("tb_step4", "", "execute_stage.vcd", [
        ("Execute Stage (Step 4)", [
            ("-radix binary", "/tb_step4/clk"),
            ("-radix binary", "/tb_step4/reset"),
            ("-radix hexadecimal", "/tb_step4/PCF"),
            ("-radix hexadecimal", "/tb_step4/PCE"),
            ("-radix hexadecimal", "/tb_step4/SrcAE"),
            ("-radix hexadecimal", "/tb_step4/SrcBE"),
            ("-radix binary", "/tb_step4/ALUControlE"),
            ("-radix hexadecimal", "/tb_step4/ALUResultE"),
            ("-radix binary", "/tb_step4/ZeroE"),
            ("-radix hexadecimal", "/tb_step4/PCTargetE"),
            ("-radix binary", "/tb_step4/PCSrcE"),
        ]),
    ]),
    "sim_memory_writeback.do": ("tb_top", "+dir=sim/riscvtest +trace", "memory_writeback.vcd", [
        ("Clock & Cycle", [
            ("-radix binary", "/tb_top/clk"),
            ("-radix binary", "/tb_top/reset"),
            ("-radix unsigned", "/tb_top/cycle"),
        ]),
        ("Memory Stage", [
            ("-radix hexadecimal", "/tb_top/dut/rv/dp/ALUResultM"),
            ("-radix hexadecimal", "/tb_top/dut/rv/dp/WriteDataM"),
            ("-radix hexadecimal", "/tb_top/dut/rv/dp/ReadDataM"),
            ("-radix binary", "/tb_top/dut/rv/dp/MemWriteM"),
        ]),
        ("Writeback Stage", [
            ("-radix hexadecimal", "/tb_top/dut/rv/dp/ResultW"),
            ("-radix binary", "/tb_top/dut/rv/dp/RegWriteW"),
            ("-radix unsigned", "/tb_top/dut/rv/dp/RdW"),
        ]),
    ]),
    "sim_forwarding.do": ("tb_top", "+dir=sim/t1_forward +trace", "forwarding.vcd", [
        ("Clock & Cycle", [
            ("-radix binary", "/tb_top/clk"),
            ("-radix unsigned", "/tb_top/cycle"),
        ]),
        ("Forwarding Inputs & Selects", [
            ("-radix unsigned", "/tb_top/dut/rv/dp/Rs1E"),
            ("-radix unsigned", "/tb_top/dut/rv/dp/Rs2E"),
            ("-radix unsigned", "/tb_top/dut/rv/dp/RdM"),
            ("-radix unsigned", "/tb_top/dut/rv/dp/RdW"),
            ("-radix binary", "/tb_top/dut/rv/RegWriteM"),
            ("-radix binary", "/tb_top/dut/rv/RegWriteW"),
            ("-radix binary", "/tb_top/dut/rv/ForwardAE"),
            ("-radix binary", "/tb_top/dut/rv/ForwardBE"),
        ]),
        ("Forwarded Operands", [
            ("-radix hexadecimal", "/tb_top/dut/rv/dp/SrcAE"),
            ("-radix hexadecimal", "/tb_top/dut/rv/dp/WriteDataE"),
            ("-radix hexadecimal", "/tb_top/dut/rv/dp/ALUResultM"),
            ("-radix hexadecimal", "/tb_top/dut/rv/dp/ResultW"),
        ]),
    ]),
    "sim_load_use_stall.do": ("tb_top", "+dir=sim/t2_lwstall +trace", "load_use_stall.vcd", [
        ("Clock & Cycle", [
            ("-radix binary", "/tb_top/clk"),
            ("-radix unsigned", "/tb_top/cycle"),
        ]),
        ("Load-Use Stall Signals", [
            ("-radix binary", "/tb_top/dut/rv/ResultSrcE0"),
            ("-radix unsigned", "/tb_top/dut/rv/dp/RdE"),
            ("-radix unsigned", "/tb_top/dut/rv/dp/Rs1D"),
            ("-radix unsigned", "/tb_top/dut/rv/dp/Rs2D"),
            ("-radix unsigned", "/tb_top/dut/rv/dp/Rs1E"),
            ("-radix unsigned", "/tb_top/dut/rv/dp/Rs2E"),
            ("-radix binary", "/tb_top/dut/rv/StallF"),
            ("-radix binary", "/tb_top/dut/rv/StallD"),
            ("-radix binary", "/tb_top/dut/rv/FlushE"),
            ("-radix binary", "/tb_top/dut/rv/ForwardAE"),
            ("-radix binary", "/tb_top/dut/rv/ForwardBE"),
        ]),
    ]),
    "sim_branch_flush.do": ("tb_top", "+dir=sim/t3_branch +trace", "branch_flush.vcd", [
        ("Clock & Cycle", [
            ("-radix binary", "/tb_top/clk"),
            ("-radix unsigned", "/tb_top/cycle"),
        ]),
        ("Branch & Flush Control", [
            ("-radix hexadecimal", "/tb_top/dut/rv/dp/PCF"),
            ("-radix hexadecimal", "/tb_top/dut/rv/dp/InstrD"),
            ("-radix hexadecimal", "/tb_top/dut/rv/dp/PCE"),
            ("-radix binary", "/tb_top/dut/rv/dp/ZeroE"),
            ("-radix binary", "/tb_top/dut/rv/dp/PCSrcE"),
            ("-radix hexadecimal", "/tb_top/dut/rv/dp/PCTargetE"),
            ("-radix binary", "/tb_top/dut/rv/FlushD"),
            ("-radix binary", "/tb_top/dut/rv/FlushE"),
        ]),
    ]),
    "sim_complete_processor.do": ("tb_top", "+dir=sim/riscvtest +trace", "complete_processor.vcd", []),
}

for fname, (top, plusargs, vcd_name, groups) in SCRIPTS.items():
    lines = [
        f"# {fname} - Questa/ModelSim waveform simulation script",
        "if {![file exists src/top.v] && [file exists ../src/top.v]} { cd .. }",
        "if {![file exists modelsim/work]} { do modelsim/compile.do }",
        f'vsim -voptargs="+acc" {plusargs} work.{top}'.replace("  ", " "),
        f"vcd file results/modelsim/waveforms/{vcd_name}",
        f"vcd add -r /{top}/*",
    ]
    if fname == "sim_complete_processor.do":
        lines.append("if {![batch_mode]} { do modelsim/wave.do }")
    else:
        lines.append("if {![batch_mode]} {")
        for gname, sigs in groups:
            lines.append(f'    add wave -noupdate -divider "{gname}"')
            for opt, path in sigs:
                lines.append(f"    add wave -noupdate {opt} {path}")
        lines.append("    configure wave -namecolwidth 240")
        lines.append("    configure wave -valuecolwidth 100")
        lines.append("    configure wave -signalnamewidth 1")
        lines.append("}")
    lines.append("onfinish stop")
    lines.append("run -all")
    lines.append("vcd flush")
    lines.append("if {![batch_mode]} { wave zoom full }")
    out_path = os.path.join(MS, fname)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    wf_do = os.path.join(ROOT, "results", "modelsim", "waveforms", vcd_name.replace(".vcd", ".do"))
    with open(wf_do, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

print(f"Generated {len(SCRIPTS)} individual Questa .do scripts in modelsim/ and results/modelsim/waveforms/.")
