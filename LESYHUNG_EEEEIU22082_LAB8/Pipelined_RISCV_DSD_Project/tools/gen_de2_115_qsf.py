#!/usr/bin/env python3
"""gen_de2_115_qsf.py - Generate fpga/de2_115/de2_115.qsf directly from official Terasic DE2_115_pin_assignments.csv."""
import csv
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, "fpga", "de2_115")

shutil.copyfile(os.path.join(ROOT, "fpga", "riscvtest64.txt"), os.path.join(BASE, "riscvtest64.txt"))

wanted_exact = {"CLOCK_50"}
wanted_prefixes = (
    "KEY[", "SW[", "LEDR[", "LEDG[",
    "HEX0[", "HEX1[", "HEX2[", "HEX3[",
    "HEX4[", "HEX5[", "HEX6[", "HEX7[",
)

pins = []
with open(os.path.join(BASE, "DE2_115_pin_assignments.csv"), encoding="utf-8") as f:
    hdr = None
    for line in f:
        if line.startswith("To,"):
            hdr = line.strip().split(",")
            break
    for row in csv.DictReader(f, fieldnames=hdr):
        to = row["To"].strip()
        if to in wanted_exact or any(to.startswith(p) for p in wanted_prefixes):
            pins.append((to, row["Location"].strip(), row["I/O Standard"].strip()))

assert len(pins) == 106, f"Expected 106 pins, got {len(pins)}"

qsf = [
    "# de2_115.qsf - Terasic DE2-115 (Cyclone IV E EP4CE115F29C7) Quartus Prime settings",
    "# Pin locations and I/O standards extracted directly from official Terasic DE2_115_pin_assignments.csv",
    'set_global_assignment -name FAMILY "Cyclone IV E"',
    "set_global_assignment -name DEVICE EP4CE115F29C7",
    "set_global_assignment -name TOP_LEVEL_ENTITY top_de2_115",
    "set_global_assignment -name ORIGINAL_QUARTUS_VERSION 24.1std.0",
    "set_global_assignment -name PROJECT_OUTPUT_DIRECTORY output_files",
    "set_global_assignment -name MIN_CORE_JUNCTION_TEMP 0",
    "set_global_assignment -name MAX_CORE_JUNCTION_TEMP 85",
    "set_global_assignment -name ERROR_CHECK_FREQUENCY_DIVISOR 1",
    "set_global_assignment -name NOMINAL_CORE_SUPPLY_VOLTAGE 1.2V",
    "set_global_assignment -name NUM_PARALLEL_PROCESSORS ALL",
    "# Keep regfile_dbg (negedge write + async read) and dmem_dbg in deterministic logic FFs",
    "# (eliminates Quartus Warning 276027 undefined dual-clock M9K read-during-write behavior)",
    "set_global_assignment -name AUTO_RAM_RECOGNITION OFF",
    "set_global_assignment -name AUTO_SHIFT_REGISTER_RECOGNITION OFF",
    "set_global_assignment -name SDC_FILE de2_115.sdc",
    "",
    "# Verilog RTL sources (relative to fpga/de2_115/)",
]

for vf in [
    "top_de2_115.v",
    "../cpu_board.v",
    "../debounce.v",
    "../hex7seg.v",
    "../lab_demos.v",
    "../imem_rom.v",
    "../regfile_dbg.v",
    "../dmem_dbg.v",
    "../datapath_dbg.v",
    "../riscv_dbg.v",
    "../../src/flopr.v",
    "../../src/flopenr.v",
    "../../src/floprc.v",
    "../../src/flopenrc.v",
    "../../src/mux2.v",
    "../../src/mux3.v",
    "../../src/adder.v",
    "../../src/extend.v",
    "../../src/alu.v",
    "../../src/maindec.v",
    "../../src/aludec.v",
    "../../src/hazard.v",
    "../../src/controller.v",
]:
    qsf.append(f"set_global_assignment -name VERILOG_FILE {vf}")

qsf.append("")
qsf.append("# Official Terasic DE2-115 pin locations and I/O standards (106 verified pins)")
for to, loc, iostd in pins:
    qsf.append(f"set_location_assignment {loc} -to {to}")
    if iostd:
        qsf.append(f'set_instance_assignment -name IO_STANDARD "{iostd}" -to {to}')

with open(os.path.join(BASE, "de2_115.qsf"), "w", encoding="utf-8") as f:
    f.write("\n".join(qsf) + "\n")

print(f"Wrote de2_115.qsf with {len(pins)} verified pin assignments.")
