# Terasic DE2-115 FPGA Hardware Test Procedure

## Physical Hardware Availability Notice
- **Hardware Probe Performed:** `jtagconfig.exe` and `quartus_pgm.exe -l` were executed on the host workstation.
- **Actual Result:** `No JTAG hardware available` (`jtagconfig` exit code 4; `usb_blaster_detected: false`).
- **Status of Physical Board Testing:** **NOT PERFORMED** (no physical DE2-115 board / USB-Blaster attached to this machine).
- **Verified Readiness:** Full Quartus Prime Lite 24.1std.0 compilation succeeded with **0 errors** and **0 critical warnings**, generating the verified SRAM programming file `quartus/output_files/multicycle_mips_de2_115.sof` (3,541,784 bytes) with 106/106 pin assignments cross-verified against `DE2_115_pin_assignments.csv`. Full RTL simulation of `top_de2_115` (`tb_top_de2_115`) passed with 0 errors across Reset, 16-press STEP mode, all 8 display modes, HEX7–HEX0 active-low decoding, and RUN mode.

---

## Programming Procedure (When Physical DE2-115 Is Connected)
1. Connect DE2-115 power (12 V DC) and USB-Blaster cable to the **USB Blaster** port; verify the board **RUN/PROG** switch is in **RUN**.
2. Verify JTAG chain detection: `jtagconfig` should list `USB-Blaster` and device `EP4CE115F29`.
3. Open **Quartus Prime Programmer** (or run `quartus_pgm -c USB-Blaster -m JTAG -o "p;quartus/output_files/multicycle_mips_de2_115.sof"`), select `multicycle_mips_de2_115.sof`, and click **Start**.

---

## Hardware Interface Mapping (`top_de2_115`)
| Control / Indicator | DE2-115 Pin(s) | Function |
|---|---|---|
| `CLOCK_50` | `PIN_Y2` | 50 MHz system clock |
| `KEY[0]` | `PIN_M23` (active-low) | Asynchronous CPU Reset (debounced 10.5 ms) |
| `KEY[1]` | `PIN_M21` (active-low) | STEP single CPU clock pulse (debounced 10.5 ms) |
| `SW[9]` | `PIN_AB25` | Mode: `0` = STEP mode, `1` = RUN mode (~2.98 Hz) |
| `SW[7:5]` | `PIN_AB26, AD26, AC26` | 3-bit debug display selector (`sel`) |
| `SW[4:0]` | `PIN_AB27..AB28` | 5-bit register index or memory word index (`addr`) |
| `HEX7..HEX0` | 56 active-low pins | Full 32-bit hexadecimal debug value |
| `LEDR[3:0]` | `PIN_F21, E19, F19, G19` | Current Moore FSM state (`0..12`) |
| `LEDR[7]` | `PIN_H19` | CPU clock (`cpu_clk`) activity indicator |
| `LEDR[8]` | `PIN_J17` | `MemWrite` indicator (lights in S5) |
| `LEDR[9]` | `PIN_G17` | `Done` indicator (latches high when `Mem[84] <- 7`) |

---

## Test A – Asynchronous Reset Verification
1. Set `SW[9] = 0` (STEP mode), `SW[7:5] = 000` (PC).
2. Press and release `KEY[0]` (Reset).
3. **Expected:** `LEDR[3:0] = 0000` (S0), `HEX7..HEX0 = 00000000`, `LEDR[9] = 0` (Done off), `SW[7:5]=101` shows cycle counter `00000000`.

## Test B – STEP Mode Verification (`SW[9] = 0`, First 16 Presses)
Press `KEY[1]` once per row and check `LEDR[3:0]` (state), `SW[7:5]=000` (PC), and `SW[7:5]=001` (IR):

| Press | Expected State (`LEDR[3:0]`) | Expected PC (`sel=000`) | Expected IR (`sel=001`) | Additional Verification | Simulation Verified (`tb_top_de2_115`) | Hardware Status |
|---:|---|---|---|---|---|---|
| Reset | `S0 (0000)` | `00000000` | `00000000` | `cycles=0, done=0` | PASS | NOT PERFORMED |
| 1 | `S1 (0001)` | `00000004` | `20020005` | `addi $2, $0, 5` fetched | PASS | NOT PERFORMED |
| 2 | `S9 (1001)` | `00000004` | `20020005` | ADDIEx (`ALUOut <- 5`) | PASS | NOT PERFORMED |
| 3 | `S10 (1010)` | `00000004` | `20020005` | ADDIWB (`R[2] <- 5`) | PASS | NOT PERFORMED |
| 4 | `S0 (0000)` | `00000004` | `20020005` | `sel=011, addr=2 -> 00000005` | PASS | NOT PERFORMED |
| 5 | `S1 (0001)` | `00000008` | `2003000c` | `addi $3, $0, 12` fetched | PASS | NOT PERFORMED |
| 6 | `S9 (1001)` | `00000008` | `2003000c` | ADDIEx | PASS | NOT PERFORMED |
| 7 | `S10 (1010)` | `00000008` | `2003000c` | ADDIWB (`R[3] <- 12`) | PASS | NOT PERFORMED |
| 8 | `S0 (0000)` | `00000008` | `2003000c` | `sel=011, addr=3 -> 0000000c` | PASS | NOT PERFORMED |
| 9 | `S1 (0001)` | `0000000c` | `2067fff7` | `addi $7, $3, -9` fetched | PASS | NOT PERFORMED |
| 10 | `S9 (1001)` | `0000000c` | `2067fff7` | ADDIEx | PASS | NOT PERFORMED |
| 11 | `S10 (1010)` | `0000000c` | `2067fff7` | ADDIWB (`R[7] <- 3`) | PASS | NOT PERFORMED |
| 12 | `S0 (0000)` | `0000000c` | `2067fff7` | `sel=011, addr=7 -> 00000003` | PASS | NOT PERFORMED |
| 13 | `S1 (0001)` | `00000010` | `00e22025` | `or $4, $7, $2` fetched | PASS | NOT PERFORMED |
| 14 | `S6 (0110)` | `00000010` | `00e22025` | Execute (`3 \| 5 = 7`) | PASS | NOT PERFORMED |
| 15 | `S7 (0111)` | `00000010` | `00e22025` | ALUWB (`R[4] <- 7`) | PASS | NOT PERFORMED |
| 16 | `S0 (0000)` | `00000010` | `00e22025` | `sel=011, addr=4 -> 00000007`, `cycles=16` | PASS | NOT PERFORMED |

## Test C – Debug Display Selection (`SW[7:5]`)
Verify all eight `SW[7:5]` modes (`000=PC`, `001=IR`, `010=ALUOut`, `011=R[SW[4:0]]`, `100=Mem[SW[4:0]*4]`, `101=cycles`, `110=adr`, `111=writedata`). All 8 modes and `HEX7..HEX0` active-low outputs passed in `tb_top_de2_115`.

## Test D – RUN Mode Verification (`SW[9] = 1`)
1. Hold `KEY[0]` (Reset), flip `SW[9] = 1`, release `KEY[0]`.
2. Observe `LEDR[7]` blinking at `50 MHz / 2^24 ≈ 2.98 Hz`. After ~20.8 seconds (62 CPU cycles), `LEDR[9]` (`Done`) turns ON.
3. Verify on `HEX7..HEX0`:
   - `R[2]` (`sel=011, addr=00010`) = `00000007`
   - `R[7]` (`sel=011, addr=00111`) = `00000007`
   - `R[5]` (`sel=011, addr=00101`) = `0000000B`
   - `Mem[80]` (`sel=100, addr=10100`) = `00000007`
   - `Mem[84]` (`sel=100, addr=10101`) = `00000007`
   - `PC` (`sel=000`) toggles `00000048` / `0000004C` (`halt: j halt`)
   - `IR` (`sel=001`) = `08000012` (`j halt`)
