#!/usr/bin/env bash
# run_lab.sh - Run Lab 3 Icarus Verilog and QuestaSim 2024.3 regression suites
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
python "$ROOT/simulation/iverilog/run_iverilog_all.py"
cd "$ROOT/simulation/questa"
"/c/altera_lite/24.1std/questa_fse/win64/vsim.exe" -c -do "do run_all.do; quit -f"
