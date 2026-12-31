#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
for exp in Experiment1_7Segment Experiment2_ALU Experiment3_Storage Experiment4_Stopwatch Experiment5_Shift_LFSR; do
  DIR="$ROOT/EDA_Playground/$exp"
  TB=$(grep -o 'module tb_[A-Za-z0-9_]*' "$DIR/testbench.v" | head -1 | awk '{print $2}')
  echo "=== $exp ($TB) ==="
  iverilog -g2005 -s "$TB" -o "$DIR/sim.out" "$DIR/design.v" "$DIR/testbench.v"
  vvp "$DIR/sim.out"
done
