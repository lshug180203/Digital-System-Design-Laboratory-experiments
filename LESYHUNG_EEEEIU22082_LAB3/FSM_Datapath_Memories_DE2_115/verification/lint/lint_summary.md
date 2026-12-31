# Static Lint Verification Report (Lab 3)

## Tool Availability Disclosure
- **Verilator (`verilator --lint-only -Wall`):** **NOT INSTALLED** on this Windows workstation.
- **Executed Strict Static Linters & Synthesizers:**
  1. **QuestaSim 2024.3 `vcom -2008` + `vlog -lint -pedanticerrors`** across `src/seq1011_moore_vhd.vhd`, all 13 `src/*.v` modules, and all 7 `fpga/*.v` top-levels (`verification/lint/questa_vlog_lint.log`).
  2. **Icarus Verilog 12.0 `iverilog -g2005 -Wall -t null`** across all pure-Verilog `src/*.v` and `fpga/*.v` modules (`verification/lint/iverilog_wall_lint.log`).
  3. **Intel Quartus Prime Lite 24.1std.0 Analysis & Synthesis** across all 7 top-level entities (`quartus/compile_summary_*.json`).

## Lint Summary Results
| Linter / Analyzer | Scope | Errors | Warnings | Inferred Latches |
|---|---|---:|---:|---:|
| QuestaSim `vcom -2008` + `vlog -lint -pedanticerrors` | 1 VHDL + 20 Verilog RTL/FPGA files | **0** | **0** | **0** |
| Icarus Verilog `iverilog -g2005 -Wall` | All pure-Verilog RTL/FPGA files | **0** | **0** | **0** |
| Quartus Prime 24.1 Synthesis (All 7 DE2-115 tops) | `lab3_ex1..ex5`, `lab3_ex2_vhd_top`, `lab3_bonus_lock` | **0** | Benign notices only | **0** |
