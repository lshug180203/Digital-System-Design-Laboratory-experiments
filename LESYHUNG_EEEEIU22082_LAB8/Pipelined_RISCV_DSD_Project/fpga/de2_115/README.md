# Terasic DE2-115 Implementation – Pipelined RISC-V Processor (DSD Lab 8)

## Target Hardware
- **Board:** Terasic DE2-115 Development and Education Board
- **FPGA Device:** Intel/Altera Cyclone IV E `EP4CE115F29C7` (ordering part number `EP4CE115F29C7N`)
- **Clock Source:** `CLOCK_50` (50 MHz crystal oscillator on `PIN_Y2`, `3.3-V LVTTL`)
- **Pin Source:** All 106 pin locations and I/O standards in `de2_115.qsf` are extracted directly from the official Terasic `DE2_115_pin_assignments.csv`.

## Top-Level Controls and Displays (`LAB17`, default)
| Board Resource | Signal | Function |
|---|---|---|
| `KEY[0]` (`PIN_M23`) | `btn_reset = ~KEY[0]` | Active-low asynchronous reset (debounced, ~10.5 ms) |
| `KEY[1]` (`PIN_M21`) | `btn_step = ~KEY[1]` | Active-low single-step CPU clock (1 press = 1 clock cycle) |
| `SW[4:0]` | `addr[4:0]` | Register number (`x0`–`x31`) or data-memory word index (`Mem[addr*4]`) |
| `SW[7:5]` | `sel[2:0]` | Display select (`000` PCF, `001` InstrD, `010` ALUResultM, `011` reg, `100` mem, `101` cycles, `110` ResultW, `111` WriteDataM) |
| `SW[8]` | Half select | `0` = lower 16 bits, `1` = upper 16 bits on `HEX3..HEX0` (when `SW[10] = 0`) |
| `SW[9]` | `run` | `0` = manual single-step via `KEY[1]`, `1` = ~2.98 Hz automatic clock |
| `SW[10]` | Layout mode | `0` = manual Table 17.1 layout (`HEX3..0` half, `HEX4` FAE/FBE, `HEX5` sel, `HEX7..6` addr); `1` = full 32-bit `value[31:0]` on `HEX7..HEX0` |
| `LEDR[0]` | `StallD` / `StallF` | Load-use stall active |
| `LEDR[1]` | `FlushD` | Decode stage flush (taken branch/jump) |
| `LEDR[2]` | `FlushE` | Execute stage flush (stall or taken branch/jump) |
| `LEDR[4:3]` | `ForwardBE[1:0]` | Execute SrcB/WriteData forwarding select |
| `LEDR[6:5]` | `ForwardAE[1:0]` | Execute SrcA forwarding select |
| `LEDR[7]` | `cpu_clk` | Active CPU clock indicator |
| `LEDR[8]` | `MemWriteM` | Data memory write enable in Memory stage |
| `LEDR[9]` | `done` | Latched high when `Mem[100] == 25` (`riscvtest` pass) |
| `LEDG[0]` | `done` | Green completion indicator |
| `LEDG[1]` | `cpu_clk` | Green CPU clock heartbeat |
| `LEDG[2]` | `MemWriteM` | Green memory write indicator |
| `LEDG[5:3]` | `{FlushE, FlushD, StallD}` | Green hazard summary |
| `LEDG[8:6]` | `sel[2:0]` | Active display selection |

## Build Instructions (Quartus Prime Lite 24.1std)
1. Open `de2_115.qpf` in Quartus Prime Lite, or run from command line inside `fpga/de2_115/`:
   ```powershell
   & "C:\altera_lite\24.1std\quartus\bin64\quartus_sh.exe" --flow compile de2_115
   ```
2. Outputs are generated in `output_files/`:
   - `de2_115.sof` (SRAM Object File for JTAG programming)
   - `de2_115.map.summary`, `de2_115.fit.summary`, `de2_115.sta.rpt`

## Programming Instructions (Requires Physical DE2-115 Board + Explicit Confirmation)
1. Connect the Terasic DE2-115 board via USB-Blaster and power it on (RUN/PROG switch in `RUN` position).
2. Open Quartus Programmer, select `USB-Blaster`, add `output_files/de2_115.sof`, and click **Start**.
3. Verify `riscvtest`: press `KEY[0]` (reset), step `KEY[1]` 26 times (or toggle `SW[9]=1`), confirm `LEDR[9]` and `LEDG[0]` illuminate (`done=1`), and inspect `Mem[100]` (`SW[7:5]=100`, `SW[4:0]=11001`) = `00000019` (decimal 25) and `Mem[96]` (`addr=11000`) = `00000007`.
