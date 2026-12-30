# Digital System Design Laboratory — Microprocessor Architecture Series (DE2-115 FPGA)

![FPGA](https://img.shields.io/badge/FPGA-Terasic%20DE2--115-0068B5?style=flat-square&logo=intel)
![Device](https://img.shields.io/badge/Cyclone%20IV%20E-EP4CE115F29C7-0071C5?style=flat-square)
![HDL](https://img.shields.io/badge/HDL-Verilog--2005-2E7D32?style=flat-square)
![Quartus](https://img.shields.io/badge/Quartus%20Prime%20Lite-24.1std.0-1565C0?style=flat-square)
![Simulator](https://img.shields.io/badge/QuestaSim%20%7C%20Icarus%20Verilog-2024.3%20%7C%2012.0-6A1B9A?style=flat-square)
![ISA](https://img.shields.io/badge/ISA-MIPS32%20%26%20RISC--V%20RV32I-D84315?style=flat-square)

Kho lưu trữ tổng hợp toàn bộ mã nguồn **Verilog RTL**, **Testbench tự động (Self-Checking Testbenches)**, **kịch bản mô phỏng QuestaSim / ModelSim & Icarus Verilog**, **dự án tổng hợp Quartus Prime & file nạp `.sof`**, **ảnh chụp sóng / phần cứng thực tế trên kit Terasic DE2-115**, cùng **báo cáo kỹ thuật đầy đủ (`.docx` & `.pdf`)** cho chuỗi 5 bài thực hành thiết kế vi xử lý (**Lab 4 – Lab 8**) môn **Digital System Design Laboratory**.

- **Sinh viên thực hiện:** Lê Sỹ Hùng (`EEEEIU22082`)
- **Trường:** International University – Vietnam National University Ho Chi Minh City (IU – VNU-HCM)
- **Nền tảng phần cứng mục tiêu:** Terasic DE2-115 (`Intel/Altera Cyclone IV E EP4CE115F29C7`, xung nhịp chính `CLOCK_50` = 50 MHz)

---

## Mục lục (Table of Contents)

1. [Lộ trình kiến trúc (Architectural Progression)](#1-lộ-trình-kiến-trúc-architectural-progression)
2. [Bảng tổng hợp 5 bài Lab & Kết quả Tổng hợp FPGA](#2-bảng-tổng-hợp-5-bài-lab--kết-quả-tổng-hợp-fpga)
3. [Cấu trúc thư mục toàn Repository](#3-cấu-trúc-thư-mục-toàn-repository)
4. [ Môi trường Phần cứng & Công cụ EDA](#4-môi-trường-phần-cứng--công-cụ-eda)
5. [Chi tiết từng bài thực hành (Labs 4 – 8)](#5-chi-tiết-từng-bài-thực-hành-labs-4--8)
   - [Lab 4 — Basic Building Blocks of the Single-Cycle Microprocessor](#51-lab-4--basic-building-blocks-of-the-single-cycle-microprocessor)
   - [Lab 5 — Single-Cycle MIPS Microprocessor](#52-lab-5--single-cycle-mips-microprocessor)
   - [Lab 6 — Multicycle MIPS Microprocessor](#53-lab-6--multicycle-mips-microprocessor)
   - [Lab 7 — 5-Stage Pipelined MIPS Microprocessor](#54-lab-7--5-stage-pipelined-mips-microprocessor)
   - [Lab 8 — 5-Stage Pipelined RISC-V (RV32I) Microprocessor](#55-lab-8--5-stage-pipelined-risc-v-rv32i-microprocessor)
6. [Hướng dẫn Chạy Mô phỏng & Tổng hợp FPGA Nhanh](#6-hướng-dẫn-chạy-mô-phỏng--tổng-hợp-fpga-nhanh)
7. [Danh mục Tài liệu, Báo cáo & Bitstream (`.sof`)](#7-danh-mục-tài-liệu-báo-cáo--bitstream-sof)

---

## 1. Lộ trình kiến trúc (Architectural Progression)

Chuỗi thí nghiệm đi từ các khối datapath cơ bản đến các bộ vi xử lý 32-bit hoàn chỉnh theo cả hai kiến trúc tập lệnh **MIPS32** và **RISC-V (RV32I)** dựa trên giáo trình chuẩn *Digital Design and Computer Architecture* (David Money Harris & Sarah L. Harris):

```mermaid
flowchart LR
    L4["Lab 4<br/>CPU Building Blocks<br/>(PC, Adder, ROM/RAM,<br/>RegFile, ALU, R-Type)"]
    L5["Lab 5<br/>Single-Cycle MIPS32<br/>(CPI = 1.0, Harvard Mem,<br/>Base + bne/ori + jal/jr)"]
    L6["Lab 6<br/>Multicycle MIPS32<br/>(13-State FSM, Unified Mem,<br/>Resource Sharing + bne)"]
    L7["Lab 7<br/>5-Stage Pipelined MIPS32<br/>(IF-ID-EX-MEM-WB,<br/>Forwarding, Stall, Flush)"]
    L8["Lab 8<br/>5-Stage Pipelined RISC-V<br/>(RV32I + bne/jalr,<br/>Random & Mutation Verified)"]

    L4 --> L5 --> L6 --> L7 --> L8
```

---

## 2. Bảng tổng hợp 5 bài Lab & Kết quả Tổng hợp FPGA

Tất cả các dự án đều được tổng hợp trên **Quartus Prime Lite 24.1std.0 (Build 1077)** cho chip **Cyclone IV E `EP4CE115F29C7`** với bảng gán chân chuẩn [`DE2_115_pin_assignments.csv`](DE2_115_pin_assignments.csv) và được kiểm chứng chéo trên cả hai trình mô phỏng **QuestaSim 2024.3** và **Icarus Verilog 12.0**:

| Bài Lab | Kiến trúc Vi xử lý | Tập lệnh (ISA) | Kiểm chứng Mô phỏng | Tài nguyên FPGA (`EP4CE115F29C7`) | Đạt Timing (Slow 85 °C) | Bitstream (`.sof`) |
|---|---|---|---|---|---|---|
| **[Lab 4](LESYHUNG_EEEEIU22082_LAB4/)** | 10 Khối cơ bản của CPU (Exp 1–10) | Các khối con MIPS32 + R-Type Datapath | **13/13 PASS** (Icarus + QuestaSim) | `40` – `2,149` LEs<br/>`0` – `998` Regs, `106` Pins | `67.75` – `234.41 MHz` (Slack `+5.240 ns` ở E10) | **10 files** (`lab4_e1_top.sof` .. `lab4_e10_top.sof`) |
| **[Lab 5](LESYHUNG_EEEEIU22082_LAB5/)** | Single-Cycle MIPS32 (Ex 1–6 + Bonus) | 10 lệnh cơ sở + `bne`, `ori` + Bonus `andi`, `slti`, `jal`, `jr` | **31/31 PASS** (Icarus + QuestaSim) | Ex5: `5,602` LEs, `3,187` Regs<br/>Ex6: `5,462` LEs, `3,187` Regs | Ex5: `50.28 MHz`<br/>Ex6: `50.89 MHz` (@ 50 MHz) | **2 files** (`lab8.sof`, `lab8_exp6.sof`) |
| **[Lab 6](LESYHUNG_EEEEIU22082_LAB6/)** | Multicycle MIPS32 (13-State FSM, Ex 0–12) | `lw`, `sw`, `add`, `sub`, `and`, `or`, `slt`, `beq`, `bne`, `addi`, `j` | **26/26 PASS** + 100% FSM State/Arc Coverage + 5 Bug Injections | `4,940` LEs (`4%`)<br/>`3,521` Regs, `2,048` Mem bits, `95` Pins | `CLOCK_50` Setup Slack `+16.263 ns`, Hold `+0.403 ns` | **1 file** (`multicycle_mips_de2_115.sof`) |
| **[Lab 7](LESYHUNG_EEEEIU22082_LAB7/)** | 5-Stage Pipelined MIPS32 (Labs 1–13) | 10 lệnh MIPS32 (`add`, `sub`, `and`, `or`, `slt`, `addi`, `lw`, `sw`, `beq`, `j`) + `nop` | **13/13 PASS** (Icarus + QuestaSim) + **9/9** Fault Injections Caught | `3,577` LEs (`3%`)<br/>`2,513` Regs, `3` M9Ks, `106` Pins | `CLOCK_50` `Fmax = 237.14 MHz` (Slack `+15.783 ns`) | **1 file** (`de2_115.sof`) |
| **[Lab 8](LESYHUNG_EEEEIU22082_LAB8/)** | 5-Stage Pipelined RISC-V (Labs 1–18) | RV32I subset (`lw`, `sw`, `R-type`, `I-type`, `beq`, `jal`) + Ext (`bne`, `jalr`) | **26/26** Icarus + **22/22** Questa + **200/200** Random + **18/18 (100%)** Mutants Killed | `5,737` LEs (`5%`)<br/>`3,687` Regs, `0` M9K, `106` Pins | `cpu_clk` `46.76 MHz` (Slack `+10.857 ns` @ 40 ns), `CLOCK_50` `210.17 MHz` | **1 file** (`de2_115.sof`) |

---

## 3. Cấu trúc thư mục toàn Repository

```text
Digital-System-Design-Laboratory-experiments/
├── README.md                                          # Tài liệu tổng quan toàn bộ kho lưu trữ (file này)
├── DE2_115_pin_assignments.csv                        # Bảng gán chân chính thức của Terasic cho kit DE2-115
├── .gitignore                                         # Loại bỏ file khóa tạm (~$*, *__lock, wlft*)
│
├── LESYHUNG_EEEEIU22082_LAB4/                         # LAB 4: Các khối xây dựng cơ bản của CPU đơn chu kỳ
│   ├── DSD_Lab4_Building_Blocks_of_CPU_Design.docx    # Tài liệu hướng dẫn Lab 4
│   └── DSD_Lab4_Completed_Code/
│       ├── rtl/                                       # 13 module Verilog-2005 (flopr, flopenr, adder, pc_inc, imem, fetch, mux2, signext, sl2, regfile, alu, dmem, rtype_dp)
│       ├── board/                                     # lab4_board.v, lab4.sdc, và 10 top-level (lab4_e1_top .. lab4_e10_top)
│       ├── tb/                                        # 12 testbench chuẩn + alu.tv + tb_extra_boards.v
│       ├── prog/                                      # mipsasm.py & chương trình kiểm thử lab4_prog (.asm/.dat/.lst)
│       ├── sim/                                       # run_all.sh (Icarus), questa/*.do, logs, .wlf, và 12 ảnh chụp sóng GUI
│       ├── quartus/                                   # Dự án Quartus lab4.qpf/.qsf + 10 file .sof cho từng thí nghiệm
│       └── report/                                    # Lab4_Technical_Report (.docx/.pdf) + QuestaSim_Waveform_Verification_Report (.docx/.pdf) + ảnh phần cứng
│
├── LESYHUNG_EEEEIU22082_LAB5/                         # LAB 5: Vi xử lý Single-Cycle MIPS32 hoàn chỉnh
│   ├── DSD Lab 5_ Single_Cycle_Microprocessor Design_updated_16_11_2026.docx
│   └── DSD_Lab5/
│       ├── original_backup/                           # Bản sao lưu nguyên gốc bộ khung sinh viên
│       ├── lab8/                                      # RTL cơ sở (rtl/), mở rộng bne/ori (exp6/), bonus andi/slti/jal/jr (bonus/), board/, tb/, prog/, sim/
│       ├── simulation/questa/                         # run_all.do (31 targets), wave_WF01..WF09.do, logs/, .wlf
│       ├── quartus/                                   # Dự án FPGA cho Ex5 (lab8.sof) & Ex6 (exp6_board/output_files/lab8_exp6.sof)
│       ├── documentation/                             # Phân tích mã nguồn, lời giải Pre-Lab Q1–Q6, tổng hợp regression & timing
│       └── report/                                    # DSD_Lab5_Report (.docx/.pdf), sơ đồ kiến trúc, script tạo báo cáo
│
├── LESYHUNG_EEEEIU22082_LAB6/                         # LAB 6: Vi xử lý Multicycle MIPS32 (FSM 13 trạng thái)
│   ├── DSD_Lab_Manual_MultiCycle_MIPS_FPGA_v6.docx    # Tài liệu hướng dẫn Lab 6
│   └── Multicycle_MIPS_DE2_115/
│       ├── src/                                       # RTL đầy đủ (datapath, maindec 13-state w/ bne, aludec, controller, mem hợp nhất, mips, top)
│       ├── fpga/                                      # Wrapper DE2-115 có cổng debug (top_de2_115, cpu_board, mips_dbg, debounce, hex7seg, de2_115.sdc)
│       ├── tb/                                        # 24 testbenches + mips_monitor.v (kiểm tra giao thức & độ phủ FSM)
│       ├── prog/                                      # asm.py assembler/golden model + 6 chương trình .asm
│       ├── simulation/                                # questa/ (26 logs, 18 GUI screenshots, 18 giải thích sóng) & iverilog/ (26 runs)
│       ├── verification/                              # Audit lint, báo cáo độ phủ FSM 13/13 trạng thái, kiểm thử tiêm lỗi (5 bugs)
│       ├── quartus/ & quartus_lab0/                   # Dự án Quartus & bitstream multicycle_mips_de2_115.sof
│       └── report/                                    # Multicycle_MIPS_Laboratory_Report (.docx/.pdf)
│
├── LESYHUNG_EEEEIU22082_LAB7/                         # LAB 7: Vi xử lý 5-Stage Pipelined MIPS32
│   ├── DSD_Lab_7_Manual_Pipelined_MIPS_FPGA_v2.docx   # Tài liệu hướng dẫn Lab 7
│   ├── DSD_Lab7_Pipelined_MIPS_DE2_115_Report.docx    # Báo cáo kỹ thuật Lab 7 (Word)
│   ├── DSD_Lab7_Pipelined_MIPS_DE2_115_Report.pdf     # Báo cáo kỹ thuật Lab 7 (PDF)
│   ├── Deliverables_Verification_Checklist.md         # Checklist kiểm chứng đầy đủ 42 hình & 22 bảng
│   └── DSD_Lab_Pipelined_MIPS_code/
│       ├── src/ & steps/                              # RTL 5 tầng ống dẫn (IF, ID, EX, MEM, WB), hazard unit, forwarding, stall/flush
│       ├── tb/ & prog/                                # Testbenches theo từng tầng (Labs 1–13), fault injection (F1–F9), chương trình MIPS
│       ├── results/modelsim/                          # Kịch bản .do, logs biên dịch và 13 ảnh chụp sóng QuestaSim 2024.3
│       └── fpga/de2_115/                              # Dự án Quartus top_de2_115 & bitstream output_files/de2_115.sof
│
└── LESYHUNG_EEEEIU22082_LAB8/                         # LAB 8: Vi xử lý 5-Stage Pipelined RISC-V (RV32I)
    ├── DSD_Lab_8_Manual_Pipelined_RISCV_FPGA.docx     # Tài liệu hướng dẫn Lab 8
    ├── code/                                          # Bộ mã nguồn gốc đối chiếu & kiểm thử nhanh
    └── Pipelined_RISCV_DSD_Project/
        ├── src/, steps/, ext/                         # 19 module RTL RV32I 5 tầng, các bước trung gian Step 1–8, và mở rộng bne/jalr
        ├── tb/, tests/, tests_ext/                    # Testbenches đơn vị, từng bước, toàn hệ thống, board DE2-115 & chương trình RV32I .s
        ├── tools/                                     # rvgold.py, rv32asm.py, rand_test.py (200 random tests), mutate.py (18 mutants), run_all_win.py
        ├── modelsim/ & results/                       # 22 kịch bản hồi quy Questa 2024.3, 12 ảnh sóng GUI, kết quả Quartus & 12 ảnh test phần cứng DE2-115
        ├── fpga/de2_115/                              # Dự án Quartus DE2-115 (0 warnings STA) & bitstream output_files/de2_115.sof
        └── docs/                                      # Pipelined_RISCV_DSD_Lab_Report (.docx/.pdf), 13 sơ đồ kỹ thuật, verification_summary.md
```

---

## 4. Môi trường Phần cứng & Công cụ EDA

### Phần cứng FPGA
- **Board:** Terasic DE2-115 Development and Education Board
- **FPGA Device:** Intel / Altera Cyclone IV E `EP4CE115F29C7` (`114,480` LEs, `3,981,312` M9K RAM bits, `529` user I/O pins)
- **Xung nhịp hệ thống:** `CLOCK_50` (50 MHz, chu kỳ `20.0 ns` tại chân `PIN_Y2`)
- **Ngoại vi sử dụng:**
  - `KEY[3:0]` — Nút nhấn active-low có mạch chống dội (`debounce` / `key_pulse`) dùng cho `reset` và `single-step`
  - `SW[17:0]` — 18 công tắc gạt chọn chế độ chạy (`step`/`auto-run`), chọn chương trình, chọn thanh ghi/địa chỉ bộ nhớ debug
  - `HEX7`–`HEX0` — 8 LED 7 đoạn active-low hiển thị giá trị 32-bit dạng thập lục phân (`PC`, `Instr`, `ALUOut`, `RegFile`, `DataMem`)
  - `LEDR[17:0]` & `LEDG[8:0]` — Hiển thị trạng thái điều khiển, cờ `zero`/`done`, trạng thái FSM, tín hiệu `Stall`/`Flush`/`Forward`

### Phần mềm & Toolchain đã kiểm chứng
- **Tổng hợp & Đóng gói FPGA:** Intel Quartus Prime Lite Edition `24.1std.0 Build 1077`
- **Mô phỏng RTL & Sóng GUI:** Questa Intel Starter FPGA Edition-64 `2024.3` (`vlog`, `vsim`, `wlfman`)
- **Mô phỏng Mã nguồn mở:** Icarus Verilog `12.0` (`iverilog -g2005 -Wall`, `vvp`) & GTKWave `3.3.100`
- **Công cụ Assembler, Golden Model & Tự động hóa:** Python `3.x` (`mipsasm.py`, `asm.py`, `rvgold.py`, `rv32asm.py`, `rand_test.py`, `mutate.py`)

---

## 5. Chi tiết từng bài thực hành (Labs 4 – 8)

### 5.1 Lab 4 — Basic Building Blocks of the Single-Cycle Microprocessor
- **Thư mục chính:** [`LESYHUNG_EEEEIU22082_LAB4/DSD_Lab4_Completed_Code/`](LESYHUNG_EEEEIU22082_LAB4/DSD_Lab4_Completed_Code/)
- **Nội dung 10 thí nghiệm (Exp 1 – Exp 10):**
  1. **Exp 1 (`flopr`, `flopenr`):** Thanh ghi PC 32-bit có reset bất đồng bộ và chân cho phép xung nhịp `en`.
  2. **Exp 2 (`adder`):** Bộ cộng tổ hợp 32-bit không cờ nhớ ra (`PC + 4` và địa chỉ nhảy nhánh).
  3. **Exp 3 (`pc_inc`):** Khối tăng chương trình `PC = PC + 4` dùng clock-enable chuẩn (`key_pulse` / `tick_gen` 1 Hz), không chia xung clock trực tiếp.
  4. **Exp 4 (`imem`):** Bộ nhớ lệnh ROM `64 × 32-bit` nạp từ `lab4_prog.dat` bằng `$readmemh`, đánh địa chỉ theo từ nhớ `pc[7:2]`.
  5. **Exp 5 (`fetch`):** Datapath nạp lệnh hoàn chỉnh kết hợp `pc_inc` + `imem`.
  6. **Exp 6 (`mux2`, `signext`, `sl2`):** Bộ dồn kênh 2:1 tham số hóa, mở rộng dấu 16→32 bit và dịch trái 2 bit.
  7. **Exp 7 (`regfile`):** Tệp 32 thanh ghi 32-bit (2 cổng đọc tổ hợp, 1 cổng ghi đồng bộ cạnh lên, `$zero` cứng bằng `0`, kèm cổng đọc debug `ra3/rd3`).
  8. **Exp 8 (`alu`):** Khối ALU 32-bit hỗ trợ `AND` (`000`), `OR` (`001`), `ADD` (`010`), `SUB` (`110`), `SLT` có dấu chống tràn số học (`111`) và cờ `zero`.
  9. **Exp 9 (`dmem`):** Bộ nhớ dữ liệu RAM `64 × 32-bit` (ghi đồng bộ, đọc bất đồng bộ theo `a[7:2]`, kèm cổng đọc debug `a2/rd2`).
  10. **Exp 10 (`rtype_dp`):** Tích hợp `regfile` + `alu` + `mux2` thực thi nhóm lệnh R-type trực tiếp trên phần cứng.
- **Kết quả nổi bật:** Vượt qua **12/12** testbench chuẩn + **1** testbench mở rộng (`tb_extra_boards.v`) với `0` lỗi trên cả Icarus Verilog và QuestaSim 2024.3; biên dịch đầy đủ **10 file `.sof`** cho từng bài; chụp đủ **12 ảnh sóng GUI QuestaSim** và đính kèm ảnh kiểm chứng phần cứng trong báo cáo.

---

### 5.2 Lab 5 — Single-Cycle MIPS Microprocessor
- **Thư mục chính:** [`LESYHUNG_EEEEIU22082_LAB5/DSD_Lab5/`](LESYHUNG_EEEEIU22082_LAB5/DSD_Lab5/)
- **Nội dung thiết kế:**
  - Hoàn thiện bộ điều khiển (`maindec`, `aludec`, `controller`) và datapath vi xử lý MIPS đơn chu kỳ thực thi 10 lệnh cơ sở (`add`, `sub`, `and`, `or`, `slt`, `addi`, `lw`, `sw`, `beq`, `j`).
  - **Experiment 6 (Mở rộng ISA):** Bổ sung đường mở rộng không dấu (`zeroext`), tín hiệu điều khiển mở rộng cho lệnh **`bne`** và **`ori`**, kiểm chứng bằng `test_ext.asm`.
  - **Bonus 1 & Bonus 3:** Mở rộng thêm các lệnh **`andi`**, **`slti`**, **`jal`**, và **`jr`** trong `lab8/bonus/`.
- **Kết quả nổi bật:** Vượt qua trọn vẹn **31/31** mục tiêu kiểm thử hồi quy trên cả QuestaSim 2024.3 và Icarus Verilog (`0` cảnh báo biên dịch); tổng hợp thành công cả hai bitstream `lab8.sof` (`Fmax = 50.28 MHz`) và `lab8_exp6.sof` (`Fmax = 50.89 MHz`), đạt yêu cầu xung nhịp `50 MHz` ở góc nhiệt độ xấu nhất (`Slow 1200mV 85C`).

---

### 5.3 Lab 6 — Multicycle MIPS Microprocessor
- **Thư mục chính:** [`LESYHUNG_EEEEIU22082_LAB6/Multicycle_MIPS_DE2_115/`](LESYHUNG_EEEEIU22082_LAB6/Multicycle_MIPS_DE2_115/)
- **Nội dung thiết kế (Exercises 0 – 12):**
  - Thiết kế kiến trúc đa chu kỳ dùng **bộ nhớ hợp nhất** (Unified Instruction/Data Memory `mem.v`) và **tái sử dụng một bộ ALU duy nhất** cho cả tính `PC + 4`, địa chỉ nhánh, địa chỉ bộ nhớ và phép toán thanh ghi.
  - Bộ điều khiển máy trạng thái hữu hạn **13 trạng thái (`maindec.v`)** bao gồm mở rộng lệnh **`bne`** cùng các thanh ghi trung gian không kiến trúc (`IR`, `MDR`, `A`, `B`, `ALUOut`).
  - Hệ thống kiểm chứng chuyên sâu với `mips_monitor.v` theo dõi giao thức phần cứng và đo độ phủ FSM.
- **Kết quả nổi bật:** **26/26** bài chạy hồi quy PASS trên cả QuestaSim và Icarus; đạt **100% độ phủ 13 trạng thái & 19 cung chuyển tiếp FSM**; phát hiện thành công 5 kịch bản tiêm lỗi (Bug Injection); xuất **18 ảnh chụp sóng GUI QuestaSim** kèm tài liệu giải thích từng sóng; tổng hợp thành công `multicycle_mips_de2_115.sof` (`4,940` LEs, Setup Slack `+16.263 ns`).

---

### 5.4 Lab 7 — 5-Stage Pipelined MIPS Microprocessor
- **Thư mục chính:** [`LESYHUNG_EEEEIU22082_LAB7/`](LESYHUNG_EEEEIU22082_LAB7/)
- **Nội dung thiết kế (Labs 1 – 13):**
  - Chia datapath và bộ điều khiển thành 5 tầng ống dẫn: **Fetch (IF) → Decode (ID) → Execute (EX) → Memory (MEM) → Writeback (WB)** với các thanh ghi tầng `flopr`, `floprc`, `flopenr`, `flopenrc` và tệp thanh ghi ghi cạnh xuống (`negedge clk`).
  - **Khối xử lý xung đột (`hazard.v`):**
    - *Data Forwarding 2 mức:* Chuyển tiếp từ tầng `MEM` (`10`) và `WB` (`01`) về đầu vào ALU ở tầng `EX` (`ForwardAE`, `ForwardBE`) và bộ so sánh nhánh sớm ở tầng `ID` (`ForwardAD`, `ForwardBD`).
    - *Load-Use & Branch Hazard Stall:* Đóng băng `StallF`, `StallD` và chèn bong bóng `FlushE` khi có phụ thuộc `lw` hoặc phụ thuộc toán hạng `beq` chưa sẵn sàng.
    - *Control Hazard Flush:* Xóa lệnh nạp sai bằng `FlushD` (1 chu kỳ) khi nhảy nhánh `beq` thành công hoặc gặp lệnh `j` ở tầng Decode.
- **Kết quả nổi bật:** **13/13** bài mô phỏng theo từng giai đoạn PASS tuyệt đối; bắt được **9/9** lỗi tiêm (Fault Injection `F1–F9`); đính kèm **13 ảnh chụp sóng QuestaSim 2024.3** và **7 ảnh chụp thực nghiệm trên kit DE2-115**; tổng hợp Quartus đạt `3,577` LEs (`3%`) và `Fmax = 237.14 MHz` trên miền `CLOCK_50`.

---

### 5.5 Lab 8 — 5-Stage Pipelined RISC-V (RV32I) Microprocessor
- **Thư mục chính:** [`LESYHUNG_EEEEIU22082_LAB8/Pipelined_RISCV_DSD_Project/`](LESYHUNG_EEEEIU22082_LAB8/Pipelined_RISCV_DSD_Project/)
- **Nội dung thiết kế (Labs 1 – 18):**
  - Vi xử lý ống dẫn 5 tầng theo kiến trúc tập lệnh mở **RISC-V RV32I** (`lw`, `sw`, `add`, `sub`, `and`, `or`, `slt`, `addi`, `andi`, `ori`, `slti`, `beq`, `jal`) cùng phần mở rộng Bài 18 (**`bne`**, **`jalr`**).
  - Bộ mở rộng hằng số tức thời đa định dạng (`extend.v`: I-type, S-type, B-type, J-type), giải mã nhánh tại tầng Execute (`PCSrcE` tạo `FlushD` & `FlushE`), chuyển tiếp dữ liệu `EX/MEM → EX` và `MEM/WB → EX`, chèn stall cho xung đột `lw`.
  - Cấu hình Quartus `AUTO_RAM_RECOGNITION OFF` đảm bảo thanh ghi ghi cạnh xuống (`regfile_dbg`) khớp định thời 100% giữa RTL simulation và silicon thực tế (**0 cảnh báo Timing Analyzer** trên cả 3 góc PVT).
- **Kết quả nổi bật:**
  - **26/26** bài kiểm thử Icarus + **22/22** bài kiểm thử QuestaSim 2024.3 PASS (`0` lỗi, `0` cảnh báo).
  - **Constrained-Random Verification:** Vượt qua **200/200** chương trình sinh ngẫu nhiên (`11,294` lệnh, CPI trung bình `1.112`) đối chiếu từng chu kỳ với mô hình vàng `rvgold.py`.
  - **Mutation Testing:** Tiêu diệt **18/18 (100.0%)** đột biến phần cứng khi kết hợp kiểm thử mức đơn vị và mức hệ thống.
  - **Kiểm chứng trên board DE2-115 thật:** Đã nạp `de2_115.sof` qua JTAG và lưu trữ **12 ảnh chụp thực tế** trong `results/hardware/photos/`.

---

## 6. Hướng dẫn Chạy Mô phỏng & Tổng hợp FPGA Nhanh

### Lab 4
```powershell
cd LESYHUNG_EEEEIU22082_LAB4/DSD_Lab4_Completed_Code
# Icarus Verilog (12 official testbenches)
& "C:\Program Files\Git\bin\sh.exe" sim/run_all.sh
# QuestaSim 2024.3 (13 testbenches + .wlf waveforms)
& "C:\altera_lite\24.1std\questa_fse\win64\vsim.exe" -c -l "sim/out/logs/questa_run_all.log" -do "sim/questa/run_all.do"
```

### Lab 5
```powershell
cd LESYHUNG_EEEEIU22082_LAB5/DSD_Lab5
# QuestaSim 2024.3 (toàn bộ 31 targets: unit + controller + base CPU + exp6 + bonus + board)
& "C:\altera_lite\24.1std\questa_fse\win64\vsim.exe" -c -do "do simulation/questa/run_all.do; quit -f"
# Tổng hợp Quartus (Base CPU & Exp6 Extended CPU)
cd quartus
& "C:\altera_lite\24.1std\quartus\bin64\quartus_sh.exe" --flow compile lab8
```

### Lab 6
```powershell
cd LESYHUNG_EEEEIU22082_LAB6/Multicycle_MIPS_DE2_115
# Icarus Verilog (26 runs)
python simulation/iverilog/run_iverilog_all.py
# QuestaSim 2024.3 (26 runs)
cd simulation/questa
& "C:\altera_lite\24.1std\questa_fse\win64\vsim.exe" -c -do "do run_all.do; quit -f"
```

### Lab 7
```powershell
cd LESYHUNG_EEEEIU22082_LAB7/DSD_Lab_Pipelined_MIPS_code
# Tổng hợp FPGA Quartus Prime Lite cho DE2-115
cd fpga/de2_115
& "C:\altera_lite\24.1std\quartus\bin64\quartus_sh.exe" --flow compile de2_115
```

### Lab 8
```powershell
cd LESYHUNG_EEEEIU22082_LAB8/Pipelined_RISCV_DSD_Project
# Icarus Verilog trên Windows (26 regression + 200 random tests + 18 mutants)
python tools/run_all_win.py
# QuestaSim 2024.3 (22 testbenches bao gồm tb_de2_115)
& "C:\altera_lite\24.1std\questa_fse\win64\vsim.exe" -c -do modelsim/run_all.do
# Tổng hợp FPGA Quartus Prime Lite
cd fpga/de2_115
& "C:\altera_lite\24.1std\quartus\bin64\quartus_sh.exe" --flow compile de2_115
```

---

## 7. Danh mục Tài liệu, Báo cáo & Bitstream (`.sof`)

| Bài Lab | Đề bài / Lab Manual (`.docx`) | Báo cáo Kỹ thuật (`.pdf`) | Báo cáo Kỹ thuật (`.docx`) | File nạp FPGA (`.sof`) |
|---|---|---|---|---|
| **Lab 4** | [Lab 4 Manual](LESYHUNG_EEEEIU22082_LAB4/DSD_Lab4_Building_Blocks_of_CPU_Design.docx) | [Lab4_Technical_Report.pdf](LESYHUNG_EEEEIU22082_LAB4/DSD_Lab4_Completed_Code/report/Lab4_Technical_Report.pdf)<br/>[QuestaSim_Waveform_Report.pdf](LESYHUNG_EEEEIU22082_LAB4/DSD_Lab4_Completed_Code/report/QuestaSim_Waveform_Verification_Report.pdf) | [Lab4_Technical_Report.docx](LESYHUNG_EEEEIU22082_LAB4/DSD_Lab4_Completed_Code/report/Lab4_Technical_Report.docx)<br/>[QuestaSim_Waveform_Report.docx](LESYHUNG_EEEEIU22082_LAB4/DSD_Lab4_Completed_Code/report/QuestaSim_Waveform_Verification_Report.docx) | [10 `.sof` files (Exp 1–10)](LESYHUNG_EEEEIU22082_LAB4/DSD_Lab4_Completed_Code/quartus/output_files_per_exp/) |
| **Lab 5** | [Lab 5 Manual](LESYHUNG_EEEEIU22082_LAB5/DSD%20Lab%205_%20Single_Cycle_Microprocessor%20Design_updated_16_11_2026.docx) | [DSD_Lab5_Report.pdf](LESYHUNG_EEEEIU22082_LAB5/DSD_Lab5/report/DSD_Lab5_Report.pdf) | [DSD_Lab5_Report.docx](LESYHUNG_EEEEIU22082_LAB5/DSD_Lab5/report/DSD_Lab5_Report.docx) | [lab8.sof](LESYHUNG_EEEEIU22082_LAB5/DSD_Lab5/quartus/output_files/lab8.sof)<br/>[lab8_exp6.sof](LESYHUNG_EEEEIU22082_LAB5/DSD_Lab5/quartus/exp6_board/output_files/lab8_exp6.sof) |
| **Lab 6** | [Lab 6 Manual](LESYHUNG_EEEEIU22082_LAB6/DSD_Lab_Manual_MultiCycle_MIPS_FPGA_v6.docx) | [Multicycle_MIPS_Report.pdf](LESYHUNG_EEEEIU22082_LAB6/Multicycle_MIPS_DE2_115/report/Multicycle_MIPS_Laboratory_Report.pdf) | [Multicycle_MIPS_Report.docx](LESYHUNG_EEEEIU22082_LAB6/Multicycle_MIPS_DE2_115/report/Multicycle_MIPS_Laboratory_Report.docx) | [multicycle_mips_de2_115.sof](LESYHUNG_EEEEIU22082_LAB6/Multicycle_MIPS_DE2_115/quartus/output_files/multicycle_mips_de2_115.sof) |
| **Lab 7** | [Lab 7 Manual](LESYHUNG_EEEEIU22082_LAB7/DSD_Lab_7_Manual_Pipelined_MIPS_FPGA_v2.docx) | [DSD_Lab7_Report.pdf](LESYHUNG_EEEEIU22082_LAB7/DSD_Lab7_Pipelined_MIPS_DE2_115_Report.pdf) | [DSD_Lab7_Report.docx](LESYHUNG_EEEEIU22082_LAB7/DSD_Lab7_Pipelined_MIPS_DE2_115_Report.docx) | [de2_115.sof](LESYHUNG_EEEEIU22082_LAB7/DSD_Lab_Pipelined_MIPS_code/fpga/de2_115/output_files/de2_115.sof) |
| **Lab 8** | [Lab 8 Manual](LESYHUNG_EEEEIU22082_LAB8/DSD_Lab_8_Manual_Pipelined_RISCV_FPGA.docx) | [Pipelined_RISCV_Report.pdf](LESYHUNG_EEEEIU22082_LAB8/Pipelined_RISCV_DSD_Project/docs/Pipelined_RISCV_DSD_Lab_Report.pdf) | [Pipelined_RISCV_Report.docx](LESYHUNG_EEEEIU22082_LAB8/Pipelined_RISCV_DSD_Project/docs/Pipelined_RISCV_DSD_Lab_Report.docx) | [de2_115.sof](LESYHUNG_EEEEIU22082_LAB8/Pipelined_RISCV_DSD_Project/fpga/de2_115/output_files/de2_115.sof) |

---

## Tác giả (Author)

- **Họ và tên:** Lê Sỹ Hùng
- **Mã số sinh viên:** `EEEEIU22082`
- **GitHub:** [@lshug180203](https://github.com/lshug180203)
