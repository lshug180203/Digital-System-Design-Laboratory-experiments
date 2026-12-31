#!/usr/bin/env python3
"""Run all pure-Verilog Lab 3 testbenches with Icarus Verilog (-Wall -g2005) and archive logs & VCDs.
Note: Mixed-language Experiment 2 VHDL variants (tb_seq1011_moore_vhd, tb_lab3_ex2_vhd) run natively in QuestaSim 2024.3."""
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
    ("tb_key_pulse",    [os.path.join(S, "key_pulse.v")]),
    ("tb_seq1011",      [os.path.join(S, "seq1011_moore.v"), os.path.join(S, "seq1011_mealy.v")]),
    ("tb_tl_unit",      [os.path.join(S, "tick_gen.v"), os.path.join(S, "tl_timer.v"), os.path.join(S, "tl_fsm.v")]),
    ("tb_rom_scroller", [os.path.join(S, "msg_rom.v"), os.path.join(S, "scroller.v")]),
    ("tb_ram_recorder", [os.path.join(S, "ram16x8.v")]),
    ("tb_lab3_ex1",     [os.path.join(F, "lab3_ex1.v"), os.path.join(S, "key_pulse.v"), os.path.join(S, "hex7seg.v")]),
    ("tb_lab3_ex2",     [os.path.join(F, "lab3_ex2.v"), os.path.join(S, "key_pulse.v"), os.path.join(S, "seq1011_moore.v"), os.path.join(S, "seq1011_mealy.v"), os.path.join(S, "hex7seg.v")]),
    ("tb_lab3_ex3",     [os.path.join(F, "lab3_ex3.v"), os.path.join(S, "tick_gen.v"), os.path.join(S, "key_pulse.v"), os.path.join(S, "tl_timer.v"), os.path.join(S, "tl_fsm.v"), os.path.join(S, "hex7seg.v")]),
    ("tb_lab3_ex4",     [os.path.join(F, "lab3_ex4.v"), os.path.join(S, "tick_gen.v"), os.path.join(S, "scroller.v"), os.path.join(S, "msg_rom.v")]),
    ("tb_lab3_ex5",     [os.path.join(F, "lab3_ex5.v"), os.path.join(S, "tick_gen.v"), os.path.join(S, "key_pulse.v"), os.path.join(S, "recorder.v"), os.path.join(S, "ram16x8.v"), os.path.join(S, "hex7seg.v")]),
    ("tb_lab3_bonus",   [os.path.join(F, "lab3_bonus_lock.v"), os.path.join(S, "key_pulse.v"), os.path.join(S, "sw_debounce.v"), os.path.join(S, "combo_lock.v"), os.path.join(S, "hex7seg.v")]),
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
