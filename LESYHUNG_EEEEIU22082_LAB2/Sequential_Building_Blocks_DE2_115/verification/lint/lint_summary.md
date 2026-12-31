# Static Lint Verification Report (Lab 2)

## Tool Availability Disclosure
- **Verilator (`verilator --lint-only -Wall`):** **NOT INSTALLED** on this Windows workstation.
- **Executed Strict Static Linters & Synthesizers:**
  1. **QuestaSim 2024.3 `vcom -2008` + `vlog -lint -pedanticerrors`** across `src/bcd_counter_vhd.vhd`, all 12 `src/*.v` modules, and all 7 `fpga/*.v` top-levels (`verification/lint/questa_vlog_lint.log`).
  2. **Icarus Verilog 12.0 `iverilog -g2005 -Wall -t null`** across all pure-Verilog `src/*.v` and `fpga/*.v` modules (`verification/lint/iverilog_wall_lint.log`).
  3. **Intel Quartus Prime Lite 24.1std.0 Analysis & Synthesis** across all 7 top-level entities (`quartus/compile_summary_*.json`).

## Lint Summary Results
| Linter / Analyzer | Scope | Errors | Warnings | Unintended Latches |
|---|---|---:|---:|---:|
| QuestaSim `vcom -2008` + `vlog -lint -pedanticerrors` | 1 VHDL + 19 Verilog RTL/FPGA files | **0** | **0** | **0** (`d_latch` intentional only) |
| Icarus Verilog `iverilog -g2005 -Wall` | All pure-Verilog RTL/FPGA files | **0** | **0** | **0** |
| Quartus Prime 24.1 Synthesis (`lab2_ex1,2,4,5,6,bonus`) | 6 synchronous/combinational FPGA tops | **0** | Benign unused-pin notices | **0** |
| Quartus Prime 24.1 Synthesis (`lab2_ex3`) | Storage elements demo (`d_latch`) | **0** | `Warning (10240)` on `d_latch` (expected per manual p. 13) | **1 intentional** (`d_latch:u_lat|q`) |
