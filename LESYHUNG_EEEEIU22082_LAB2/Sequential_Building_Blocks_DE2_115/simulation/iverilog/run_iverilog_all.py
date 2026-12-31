#!/usr/bin/env python3
"""Run all pure-Verilog Lab 2 testbenches with Icarus Verilog (-Wall -g2005) and archive logs & VCDs.
Note: Mixed-language Experiment 6 (tb_bcd_counter_vhd, tb_lab2_ex6) uses VHDL-2008 and is verified natively in QuestaSim 2024.3."""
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

TESTS = [
    ("tb_hex7seg",    [os.path.join(S, "hex7seg.v")]),
    ("tb_alu4",       [os.path.join(S, "alu4.v")]),
    ("tb_storage",    [os.path.join(S, "d_latch.v"), os.path.join(S, "dff_async.v"), os.path.join(S, "dff_sync.v"), os.path.join(S, "reg_en.v")]),
    ("tb_tick_bcd",   [os.path.join(S, "tick_gen.v"), os.path.join(S, "bcd_counter.v")]),
    ("tb_shift_lfsr", [os.path.join(S, "knight_rider.v"), os.path.join(S, "lfsr8.v")]),
    ("tb_lab2_ex1",   [os.path.join(F, "lab2_ex1.v"), os.path.join(S, "hex7seg.v")]),
    ("tb_lab2_ex2",   [os.path.join(F, "lab2_ex2.v"), os.path.join(S, "alu4.v"), os.path.join(S, "hex7seg.v")]),
    ("tb_lab2_ex3",   [os.path.join(F, "lab2_ex3.v"), os.path.join(S, "d_latch.v"), os.path.join(S, "dff_async.v"), os.path.join(S, "dff_sync.v"), os.path.join(S, "reg_en.v"), os.path.join(S, "hex7seg.v")]),
    ("tb_lab2_ex4",   [os.path.join(F, "lab2_ex4.v"), os.path.join(S, "tick_gen.v"), os.path.join(S, "bcd_counter.v"), os.path.join(S, "hex7seg.v")]),
    ("tb_lab2_ex5",   [os.path.join(F, "lab2_ex5.v"), os.path.join(S, "tick_gen.v"), os.path.join(S, "knight_rider.v"), os.path.join(S, "lfsr8.v"), os.path.join(S, "hex7seg.v")]),
    ("tb_lab2_bonus", [os.path.join(F, "lab2_bonus_countdown.v"), os.path.join(S, "tick_gen.v"), os.path.join(S, "bcd_down_counter.v"), os.path.join(S, "pwm8.v"), os.path.join(S, "hex7seg.v")]),
]

failed = 0
for tb, srcs in TESTS:
    vvp_out = os.path.join(SIMDIR, tb + ".vvp")
    c = subprocess.run([IVERILOG, "-g2005", "-Wall", "-o", vvp_out, os.path.join(T, tb + ".v")] + srcs,
                       cwd=SIMDIR, capture_output=True, text=True)
    r = subprocess.run([VVP, "-n", vvp_out], cwd=SIMDIR, capture_output=True, text=True) if c.returncode == 0 else None
    log_txt = f"=== COMPILE (rc={c.returncode}) ===\n{c.stdout}{c.stderr}\n"
    if r:
        log_txt += f"=== RUN (rc={r.returncode}) ===\n{r.stdout}{r.stderr}\n"
    with open(os.path.join(ILOG, tb + ".log"), "w", encoding="utf-8") as lf:
        lf.write(log_txt)
    ok = (c.returncode == 0 and r is not None and r.returncode == 0
          and "FAIL" not in r.stdout and "ERROR" not in r.stdout)
    lines = [l for l in (r.stdout.splitlines() if r else [])
             if l.strip() and not l.startswith("VCD") and "$finish" not in l]
    summary = lines[-1] if lines else (c.stderr.strip()[:80] if c.stderr else "")
    print(f"{tb:18s}: {'PASS' if ok else 'FAIL'} | {summary}")
    if not ok:
        failed += 1

for fn in os.listdir(SIMDIR):
    if fn.endswith(".vcd"):
        shutil.copy2(os.path.join(SIMDIR, fn), os.path.join(IVCD, fn))

print(f"\nIcarus Verilog regression complete: {len(TESTS) - failed}/{len(TESTS)} passed")
sys.exit(1 if failed else 0)
