#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/Simulation/out"
mkdir -p "$OUT"
run_one() {
  local exp="$1" top="$2"
  echo "===== $exp ====="
  iverilog -g2005 -s "$top" -o "$OUT/$top.vvp" \
    "$ROOT/$exp/EDA_Playground/design.v" "$ROOT/$exp/EDA_Playground/testbench.v"
  (cd "$OUT" && vvp "$top.vvp")
}
run_one Experiment1_Synchronizer tb_lab3_ex1
run_one Experiment2_Sequence_Detector tb_lab3_ex2
run_one Experiment3_Traffic_Light tb_lab3_ex3
run_one Experiment4_ROM_Scroller tb_lab3_ex4
run_one Experiment5_RAM_Recorder tb_lab3_ex5
