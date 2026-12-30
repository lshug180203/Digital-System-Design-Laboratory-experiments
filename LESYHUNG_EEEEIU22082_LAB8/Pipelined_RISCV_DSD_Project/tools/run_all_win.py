#!/usr/bin/env python3
"""run_all_win.py - Cross-platform runner equivalent to run_all.sh for DSD Lab 8.
Runs all 26 regression checks, 200 constrained-random tests, and 18-mutant fault injection,
saving all logs and VCDs under logs/, sim/, and results/simulation/.
"""
import glob
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

IVERILOG = shutil.which("iverilog") or "iverilog"
VVP = shutil.which("vvp") or "vvp"
PYTHON = sys.executable

os.makedirs("sim", exist_ok=True)
os.makedirs("logs", exist_ok=True)
os.makedirs("results/simulation", exist_ok=True)

shutil.copyfile("tests/riscvtest.txt", "riscvtest.txt")
shutil.copyfile("fpga/riscvtest64.txt", "riscvtest64.txt")

all_src = sorted(glob.glob("src/*.v"))
LIB = [f for f in all_src if os.path.basename(f) not in ("riscv.v", "top.v")]
CORE = LIB + ["src/riscv.v", "src/top.v"]

lines = []
def log(msg=""):
    print(msg)
    lines.append(msg)

def run_cmd(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr

pass_cnt = 0
fail_cnt = 0
def check_log(logpath):
    global pass_cnt, fail_cnt
    txt = open(logpath, encoding="utf-8", errors="replace").read()
    pass_lines = [l for l in txt.splitlines() if l.startswith("PASS")]
    if pass_lines:
        pass_cnt += 1
        for l in pass_lines:
            log("  " + l)
    else:
        fail_cnt += 1
        log("  FAIL  " + logpath)

log("=== Lab 1-6: unit tests of the building blocks ===")
for t in ["tb_flops", "tb_mux", "tb_extend", "tb_alu", "tb_regfile", "tb_mem", "tb_decoders", "tb_controller", "tb_hazard"]:
    rc, out = run_cmd([IVERILOG, "-g2005", "-Wall", "-s", t, "-o", f"sim/{t}", f"tb/{t}.v"] + CORE)
    if rc != 0:
        log(f"  COMPILE ERROR {t}:\n{out}")
    rc, out = run_cmd([VVP, "-n", f"sim/{t}"])
    open(f"logs/{t}.log", "w", encoding="utf-8").write(out)
    check_log(f"logs/{t}.log")

log("=== test programs: assemble + golden model ===")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import rv32asm
for t in ["riscvtest", "riscvtest_nops", "riscvtest_fwd", "riscvtest_br", "t1_forward", "t2_lwstall", "t3_branch"]:
    os.makedirs(f"sim/{t}", exist_ok=True)
    rv32asm.assemble_file(f"tests/{t}.s", f"sim/{t}/prog.hex")
    _, out = run_cmd([PYTHON, "tools/rvgold.py", f"sim/{t}/prog.hex", f"sim/{t}"])
    for l in out.strip().splitlines():
        log("  " + l)

_, out = run_cmd([PYTHON, "tools/step_expect.py", "tests/riscvtest.txt"])
for l in out.strip().splitlines():
    log("  " + l)

log("=== Lab 7-11: steps 1-5 (partial pipelines) ===")
for n in range(1, 6):
    sf = sorted(glob.glob(f"steps/step{n}_*.v"))[0]
    rc, out = run_cmd([IVERILOG, "-g2005", "-s", f"tb_step{n}", "-o", f"sim/tb_step{n}", f"tb/tb_step{n}.v", sf] + LIB)
    if rc != 0:
        log(f"  COMPILE ERROR tb_step{n}:\n{out}")
    rc, out = run_cmd([VVP, "-n", f"sim/tb_step{n}"])
    open(f"logs/tb_step{n}.log", "w", encoding="utf-8").write(out)
    check_log(f"logs/tb_step{n}.log")

log("=== Lab 12-15: steps 6-9, every core with every program ===")
run_cmd([IVERILOG, "-g2005", "-DDUT=step6_top", "-s", "tb_top", "-o", "sim/tb_step6", "tb/tb_top.v", "steps/step6_writeback.v"] + LIB)
run_cmd([IVERILOG, "-g2005", "-DDUT=step7_top", "-s", "tb_top", "-o", "sim/tb_step7", "tb/tb_top.v", "steps/step7_forward.v", "steps/forward.v"] + LIB)
run_cmd([IVERILOG, "-g2005", "-DDUT=step8_top", "-s", "tb_top", "-o", "sim/tb_step8", "tb/tb_top.v", "steps/step8_stall.v", "steps/hazard_ls.v", "steps/forward.v"] + LIB)
run_cmd([IVERILOG, "-g2005", "-s", "tb_top", "-o", "sim/tb_top", "tb/tb_top.v"] + CORE)

log(f"  {'program':<16s} {'step6':<8s} {'step7':<8s} {'step8':<8s} {'step9(top)':<8s}")
for t in ["riscvtest_nops", "riscvtest_fwd", "t1_forward", "riscvtest_br", "t2_lwstall", "riscvtest", "t3_branch"]:
    row = f"  {t:<16s}"
    for c in ["step6", "step7", "step8", "top"]:
        _, out = run_cmd([VVP, "-n", f"sim/tb_{c}", f"+dir=sim/{t}"])
        open(f"logs/{c}_{t}.log", "w", encoding="utf-8").write(out)
        if any(l.startswith("PASS") for l in out.splitlines()):
            row += f" {'PASS':<8s}"
        else:
            row += f" {'fail':<8s}"
    log(row)

for t in ["riscvtest", "t1_forward", "t2_lwstall", "t3_branch"]:
    check_log(f"logs/top_{t}.log")

# Generate trace + VCDs for key directed tests
for t in ["riscvtest", "t1_forward", "t2_lwstall", "t3_branch"]:
    _, out = run_cmd([VVP, "-n", "sim/tb_top", f"+dir=sim/{t}", "+trace", "+vcd"])
    open(f"logs/{t}_trace.log", "w", encoding="utf-8").write(out)

run_cmd([IVERILOG, "-g2005", "-s", "testbench", "-o", "sim/testbench", "tb/testbench.v"] + CORE)
_, out = run_cmd([VVP, "-n", "sim/testbench"])
open("logs/testbench.log", "w", encoding="utf-8").write(out)
for l in out.splitlines():
    if "Simulation" in l:
        log("  textbook testbench: " + l)

log("=== Lab 16: constrained-random tests and mutation analysis ===")
_, out = run_cmd([PYTHON, "tools/rand_test.py", "200"])
open("logs/rand_test.log", "w", encoding="utf-8").write(out)
for l in out.strip().splitlines():
    log("  " + l)

_, out = run_cmd([PYTHON, "tools/mutate.py"])
open("logs/mutate.log", "w", encoding="utf-8").write(out)
if out.strip():
    log("  " + out.strip().splitlines()[-1])

log("=== Lab 17: FPGA wrapper ===")
FPGA = [
    "fpga/imem_rom.v", "fpga/debounce.v", "fpga/hex7seg.v",
    "fpga/regfile_dbg.v", "fpga/dmem_dbg.v", "fpga/datapath_dbg.v",
    "fpga/riscv_dbg.v", "fpga/cpu_board.v",
]
FLIB = [f for f in all_src if os.path.basename(f) not in ("riscv.v", "top.v", "regfile.v", "dmem.v", "datapath.v", "imem.v")]
run_cmd([IVERILOG, "-g2005", "-s", "tb_board", "-o", "sim/tb_board", "tb/tb_board.v"] + FPGA + FLIB)
_, out = run_cmd([VVP, "-n", "sim/tb_board"])
open("logs/tb_board.log", "w", encoding="utf-8").write(out)
check_log("logs/tb_board.log")

run_cmd([IVERILOG, "-g2005", "-s", "tb_demos", "-o", "sim/tb_demos", "tb/tb_demos.v", "fpga/lab_demos.v"] + LIB)
_, out = run_cmd([VVP, "-n", "sim/tb_demos"])
open("logs/tb_demos.log", "w", encoding="utf-8").write(out)
check_log("logs/tb_demos.log")

log("=== Lab 18: extension bne / jalr ===")
EXT = [f for f in all_src if os.path.basename(f) not in ("maindec.v", "controller.v", "datapath.v", "riscv.v")] + [
    "ext/maindec.v", "ext/controller.v", "ext/datapath.v", "ext/riscv.v"
]
run_cmd([IVERILOG, "-g2005", "-s", "tb_top", "-o", "sim/tb_ext", "tb/tb_top.v"] + EXT)
for t in ["t4_bne", "t5_call"]:
    os.makedirs(f"sim/ext_{t}", exist_ok=True)
    rv32asm.assemble_file(f"tests_ext/{t}.s", f"sim/ext_{t}/prog.hex")
    run_cmd([PYTHON, "tools/rvgold.py", f"sim/ext_{t}/prog.hex", f"sim/ext_{t}", "--ext"])
for t in ["riscvtest", "t1_forward", "t2_lwstall", "t3_branch"]:
    os.makedirs(f"sim/ext_{t}", exist_ok=True)
    shutil.copyfile(f"sim/{t}/prog.hex", f"sim/ext_{t}/prog.hex")
    run_cmd([PYTHON, "tools/rvgold.py", f"sim/ext_{t}/prog.hex", f"sim/ext_{t}", "--ext"])
for t in ["riscvtest", "t1_forward", "t2_lwstall", "t3_branch", "t4_bne", "t5_call"]:
    _, out = run_cmd([VVP, "-n", "sim/tb_ext", f"+dir=sim/ext_{t}"])
    open(f"logs/ext_{t}.log", "w", encoding="utf-8").write(out)
    check_log(f"logs/ext_{t}.log")

log(f"=== summary: {pass_cnt} PASS, {fail_cnt} FAIL ===")
open("results/simulation/regression_summary.log", "w", encoding="utf-8").write("\n".join(lines) + "\n")
for fn in glob.glob("logs/*.log"):
    shutil.copy2(fn, os.path.join("results/simulation", os.path.basename(fn)))
sys.exit(0 if fail_cnt == 0 else 1)
