#!/usr/bin/env python3
"""Run all baseline Multicycle MIPS testbenches with Icarus Verilog (-Wall) and archive logs & VCDs."""
import subprocess
import shutil
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SIMDIR = os.path.join(ROOT, "sim")
ILOG = os.path.join(ROOT, "simulation", "iverilog", "logs")
IVCD = os.path.join(ROOT, "simulation", "iverilog", "vcd")
S = os.path.join(ROOT, "src")
F = os.path.join(ROOT, "fpga")
T = os.path.join(ROOT, "tb")

os.makedirs(SIMDIR, exist_ok=True)
os.makedirs(ILOG, exist_ok=True)
os.makedirs(IVCD, exist_ok=True)

IVERILOG = shutil.which("iverilog") or "iverilog.cmd"
VVP = shutil.which("vvp") or "vvp.cmd"

CORE = [
    os.path.join(S, f)
    for f in [
        "flopr.v", "flopenr.v", "mux2.v", "mux3.v", "mux4.v",
        "sl2.v", "signext.v", "alu.v", "aludec.v", "regfile.v", "mem.v",
    ]
]


def copy_main():
    for fn in ["memfile.dat", "cpu_expected.tv", "cpu_regs.tv", "cpu_mem.tv"]:
        shutil.copy2(os.path.join(ROOT, "prog", "main", fn), os.path.join(SIMDIR, fn))
    shutil.copy2(os.path.join(T, "alu.tv"), os.path.join(SIMDIR, "alu.tv"))


TESTS = [
    ("tb_hex7seg_debounce", [os.path.join(F, "hex7seg.v"), os.path.join(F, "debounce.v")], [], None),
    ("tb_building_blocks_wave", [os.path.join(S, "flopenr.v"), os.path.join(S, "mux4.v"), os.path.join(S, "signext.v"), os.path.join(S, "sl2.v")], [], None),
    ("tb_mux2", [os.path.join(S, "mux2.v")], [], None),
    ("tb_mux3", [os.path.join(S, "mux3.v")], [], None),
    ("tb_mux4", [os.path.join(S, "mux4.v")], [], None),
    ("tb_signext_sl2", [os.path.join(S, "signext.v"), os.path.join(S, "sl2.v")], [], None),
    ("tb_flopr", [os.path.join(S, "flopr.v")], [], None),
    ("tb_flopenr", [os.path.join(S, "flopenr.v")], [], None),
    ("tb_alu", [os.path.join(S, "alu.v")], [], None),
    ("tb_aludec", [os.path.join(S, "aludec.v")], [], None),
    ("tb_regfile", [os.path.join(S, "regfile.v")], [], None),
    ("tb_mem", [os.path.join(S, "mem.v")], [], None),
    ("tb_dp_fetch", [os.path.join(S, "dp_fetch.v")] + CORE, [], None),
    ("tb_dp_rtype", [os.path.join(S, "dp_rtype.v")] + CORE, [], None),
    ("tb_dp_mem", [os.path.join(S, "dp_mem.v")] + CORE, [], None),
    ("tb_dp_full", [os.path.join(S, "datapath.v")] + CORE, [], None),
    ("tb_maindec_manual", [os.path.join(S, "maindec.v")], [], None),
    ("tb_maindec", [os.path.join(S, "maindec.v")], [], None),
    ("tb_controller", [os.path.join(S, "controller.v"), os.path.join(S, "maindec.v"), os.path.join(S, "aludec.v")], [], None),
    ("tb_top_manual", [os.path.join(S, "top.v"), os.path.join(S, "mips.v"), os.path.join(S, "controller.v"), os.path.join(S, "maindec.v"), os.path.join(S, "datapath.v")] + CORE, [], None),
    ("tb_top", [os.path.join(T, "mips_monitor.v"), os.path.join(S, "top.v"), os.path.join(S, "mips.v"), os.path.join(S, "controller.v"), os.path.join(S, "maindec.v"), os.path.join(S, "datapath.v")] + CORE, ["+cov"], None),
    ("tb_lab_demos", [os.path.join(F, "lab_demos.v"), os.path.join(S, "mux4.v"), os.path.join(S, "flopenr.v"), os.path.join(S, "alu.v"), os.path.join(S, "regfile.v"), os.path.join(S, "mem.v"), os.path.join(S, "maindec.v")], [], None),
    ("tb_cpu_board", [os.path.join(F, "cpu_board.v"), os.path.join(F, "mips_dbg.v"), os.path.join(F, "datapath_dbg.v"), os.path.join(F, "regfile_dbg.v"), os.path.join(F, "mem_dbg.v"), os.path.join(F, "debounce.v"), os.path.join(S, "maindec.v")] + CORE, [], None),
    ("tb_top_de2_115", [os.path.join(F, "top_de2_115.v"), os.path.join(F, "hex7seg.v"), os.path.join(F, "cpu_board.v"), os.path.join(F, "mips_dbg.v"), os.path.join(F, "datapath_dbg.v"), os.path.join(F, "regfile_dbg.v"), os.path.join(F, "mem_dbg.v"), os.path.join(F, "debounce.v"), os.path.join(S, "maindec.v")] + CORE, [], os.path.join(ROOT, "prog", "fpga", "memfile.dat")),
    ("tb_bne_edge_and_fpga", [os.path.join(F, "top_de2_115.v"), os.path.join(F, "hex7seg.v"), os.path.join(F, "cpu_board.v"), os.path.join(F, "mips_dbg.v"), os.path.join(F, "datapath_dbg.v"), os.path.join(F, "regfile_dbg.v"), os.path.join(F, "mem_dbg.v"), os.path.join(F, "debounce.v"), os.path.join(F, "lab_demos.v"), os.path.join(S, "controller.v"), os.path.join(S, "maindec.v")] + CORE, [], os.path.join(ROOT, "prog", "bne_fpga", "memfile.dat")),
]

failed = 0
for tb, srcs, args, mem_ov in TESTS:
    copy_main()
    if mem_ov:
        shutil.copy2(mem_ov, os.path.join(SIMDIR, "memfile.dat"))
    vvp_out = os.path.join(SIMDIR, tb + ".vvp")
    c = subprocess.run([IVERILOG, "-Wall", "-I", T, "-o", vvp_out, os.path.join(T, tb + ".v")] + srcs, cwd=SIMDIR, capture_output=True, text=True)
    r = subprocess.run([VVP, "-n", vvp_out] + args, cwd=SIMDIR, capture_output=True, text=True) if c.returncode == 0 else None
    log_txt = f"=== COMPILE (rc={c.returncode}) ===\n{c.stdout}{c.stderr}\n"
    if r:
        log_txt += f"=== RUN (rc={r.returncode}) ===\n{r.stdout}{r.stderr}\n"
    with open(os.path.join(ILOG, tb + ".log"), "w", encoding="utf-8") as lf:
        lf.write(log_txt)
    ok = c.returncode == 0 and r is not None and r.returncode == 0 and "FAIL" not in r.stdout and "ERROR" not in r.stdout
    lines = [l for l in (r.stdout.splitlines() if r else []) if l.strip() and not l.startswith("VCD") and "$finish" not in l]
    summary = lines[-1] if lines else (c.stderr.strip()[:80] if c.stderr else "")
    status = "PASS" if ok else "FAIL"
    print(f"{tb:22s}: {status} | {summary}")
    if not ok:
        failed += 1

for fn in os.listdir(SIMDIR):
    if fn.endswith(".vcd"):
        shutil.copy2(os.path.join(SIMDIR, fn), os.path.join(IVCD, fn))

# Lab 12: run tb_top +cov on prog/bne_test
for fn in ["memfile.dat", "cpu_expected.tv", "cpu_regs.tv", "cpu_mem.tv"]:
    shutil.copy2(os.path.join(ROOT, "prog", "bne_test", fn), os.path.join(SIMDIR, fn))
vvp_bne = os.path.join(SIMDIR, "tb_top_bne.vvp")
srcs_top = [os.path.join(T, "mips_monitor.v"), os.path.join(S, "top.v"), os.path.join(S, "mips.v"),
            os.path.join(S, "controller.v"), os.path.join(S, "maindec.v"), os.path.join(S, "datapath.v")] + CORE
c = subprocess.run([IVERILOG, "-Wall", "-I", T, "-o", vvp_bne, os.path.join(T, "tb_top.v")] + srcs_top, cwd=SIMDIR, capture_output=True, text=True)
r = subprocess.run([VVP, "-n", vvp_bne, "+cov"], cwd=SIMDIR, capture_output=True, text=True) if c.returncode == 0 else None
with open(os.path.join(ILOG, "tb_top_bne.log"), "w", encoding="utf-8") as lf:
    lf.write(f"=== COMPILE (rc={c.returncode}) ===\n{c.stdout}{c.stderr}\n")
    if r:
        lf.write(f"=== RUN (rc={r.returncode}) ===\n{r.stdout}{r.stderr}\n")
ok_bne = c.returncode == 0 and r is not None and r.returncode == 0 and "FAIL" not in r.stdout and "ERROR" not in r.stdout
lines_bne = [l for l in (r.stdout.splitlines() if r else []) if l.strip()]
print(f"{'tb_top_bne':22s}: {'PASS' if ok_bne else 'FAIL'} | {lines_bne[-1] if lines_bne else ''}")
if not ok_bne:
    failed += 1
copy_main()

total_tests = len(TESTS) + 1
print(f"\nIcarus Verilog regression complete: {total_tests - failed}/{total_tests} passed")
sys.exit(1 if failed else 0)
