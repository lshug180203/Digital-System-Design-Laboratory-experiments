# Digital System Design Laboratory — Complete FPGA & Microprocessor Engineering Portfolio (Labs 1 – 8 | DE2-115)

![FPGA](https://img.shields.io/badge/FPGA-Terasic%20DE2--115-0068B5?style=flat-square&logo=intel)
![Device](https://img.shields.io/badge/Cyclone%20IV%20E-EP4CE115F29C7-0071C5?style=flat-square)
![HDL](https://img.shields.io/badge/HDL-Verilog--2005%20%26%20VHDL--2008-2E7D32?style=flat-square)
![Quartus](https://img.shields.io/badge/Quartus%20Prime%20Lite-24.1std.0-1565C0?style=flat-square)
![Simulator](https://img.shields.io/badge/QuestaSim%20%7C%20Icarus%20Verilog-2024.3%20%7C%2012.0-6A1B9A?style=flat-square)
![ISA](https://img.shields.io/badge/ISA-MIPS32%20%26%20RISC--V%20RV32I-D84315?style=flat-square)

Kho lưu trữ tổng hợp trọn bộ **8 bài thực hành (Lab 1 – Lab 8)** môn **Digital System Design Laboratory**, bao gồm toàn bộ mã nguồn **Verilog RTL & VHDL-2008**, **Testbench tự động kiểm chứng (Self-Checking Testbenches)**, **kịch bản mô phỏng QuestaSim / ModelSim & Icarus Verilog**, **dự án tổng hợp Quartus Prime & 43 file nạp `.sof`**, **ảnh chụp dạng sóng GUI & thực nghiệm phần cứng trên kit Terasic DE2-115**, cùng **báo cáo kỹ thuật hoàn chỉnh (`.docx` & `.pdf`)**.

Chương trình bao quát toàn bộ lộ trình thiết kế hệ thống số hiện đại: từ mạch logic tổ hợp cơ bản, khối số học/hiển thị/tuần tự đồng bộ, máy trạng thái hữu hạn (FSM) kết hợp Datapath & bộ nhớ nhúng ROM/M9K RAM (đa ngôn ngữ Verilog + VHDL), cho đến các bộ vi xử lý 32-bit hoàn chỉnh theo kiến trúc **MIPS32** (Single-Cycle, Multicycle, 5-Stage Pipelined) và **RISC-V RV32I** (5-Stage Pipelined).

- **Sinh viên thực hiện:** Lê Sỹ Hùng (`EEEEIU22082`)
- **Trường:** International University – Vietnam National University Ho Chi Minh City (IU – VNU-HCM)
- **Nền tảng phần cứng mục tiêu:** Terasic DE2-115 (`Intel/Altera Cyclone IV E EP4CE115F29C7`, xung nhịp chính `CLOCK_50` = 50 MHz)

---

## Mục lục (Table of Contents)

1. [Lộ trình Kiến trúc Toàn khóa (Labs 1 – 8)](#1-lộ-trình-kiến-trúc-toàn-khóa-labs-1--8)
2. [Bảng tổng hợp 8 bài Lab & Kết quả Tổng hợp FPGA](#2-bảng-tổng-hợp-8-bài-lab--kết-quả-tổng-hợp-fpga)
3. [Cấu trúc thư mục toàn Repository](#3-cấu-trúc-thư-mục-toàn-repository)
4. [Môi trường Phần cứng & Công cụ EDA](#4-môi-trường-phần-cứng--công-cụ-eda)
5. [Chi tiết từng bài thực hành (Labs 1 – 8)](#5-chi-tiết-từng-bài-thực-hành-labs-1--8)
   - [Lab 1 — Basic Combinational Logic Circuits in FPGA](#51-lab-1--basic-combinational-logic-circuits-in-fpga)
   - [Lab 2 — Arithmetic, Display, and Sequential Building Blocks (Verilog & VHDL)](#52-lab-2--arithmetic-display-and-sequential-building-blocks-verilog--vhdl)
   - [Lab 3 — Finite State Machines, Controller-Datapath Design, and Synchronous Memories (ROM, M9K RAM)](#53-lab-3--finite-state-machines-controller-datapath-design-and-synchronous-memories-rom-m9k-ram)
   - [Lab 4 — Basic Building Blocks of the Single-Cycle Microprocessor](#54-lab-4--basic-building-blocks-of-the-single-cycle-microprocessor)
   - [Lab 5 — Single-Cycle MIPS Microprocessor](#55-lab-5--single-cycle-mips-microprocessor)
   - [Lab 6 — Multicycle MIPS Microprocessor](#56-lab-6--multicycle-mips-microprocessor)
   - [Lab 7 — 5-Stage Pipelined MIPS Microprocessor](#57-lab-7--5-stage-pipelined-mips-microprocessor)
   - [Lab 8 — 5-Stage Pipelined RISC-V (RV32I) Microprocessor](#58-lab-8--5-stage-pipelined-risc-v-rv32i-microprocessor)
6. [Hướng dẫn Chạy Mô phỏng & Tổng hợp FPGA Nhanh](#6-hướng-dẫn-chạy-mô-phỏng--tổng-hợp-fpga-nhanh)
7. [Danh mục Tài liệu, Báo cáo & Bitstream (`.sof`)](#7-danh-mục-tài-liệu-báo-cáo--bitstream-sof)

---

## 1. Lộ trình Kiến trúc Toàn khóa (Labs 1 – 8)

Chuỗi 8 bài thực hành được chia thành hai giai đoạn nối tiếp chặt chẽ theo giáo trình *Digital Design and Computer Architecture* (David Money Harris & Sarah L. Harris): **Giai đoạn I (Labs 1 – 3)** xây dựng nền tảng RTL chuẩn công nghiệp từ cổng logic, mạch tuần tự một miền xung nhịp đến FSM và bộ nhớ đồng bộ; **Giai đoạn II (Labs 4 – 8)** tích hợp thành các vi xử lý 32-bit **MIPS32** và **RISC-V (RV32I)**:

```mermaid
flowchart LR
    subgraph P1["Giai đoạn I — Nền tảng RTL, Tuần tự, FSM & Bộ nhớ (Labs 1 – 3)"]
        L1["Lab 1<br/>Combinational Logic<br/>(Gates, Half/Full Adder,<br/>4-Bit RCA, MUX 2:1 & 4:1)"]
        L2["Lab 2<br/>Sequential Building Blocks<br/>(7-Seg, 4-Bit ALU, Latch/DFF,<br/>BCD Stopwatch, LFSR, VHDL)"]
        L3["Lab 3<br/>FSM, Datapath & Memories<br/>(2-FF Sync, 1011 Moore/Mealy,<br/>Traffic FSM, Sync ROM & M9K)"]
        L1 --> L2 --> L3
    end

    subgraph P2["Giai đoạn II — Kiến trúc Vi xử lý 32-Bit MIPS32 & RISC-V (Labs 4 – 8)"]
        L4["Lab 4<br/>CPU Building Blocks<br/>(PC, Adder, ROM/RAM,<br/>RegFile, ALU, R-Type)"]
        L5["Lab 5<br/>Single-Cycle MIPS32<br/>(CPI = 1.0, Harvard Mem,<br/>Base + bne/ori + jal/jr)"]
        L6["Lab 6<br/>Multicycle MIPS32<br/>(13-State FSM, Unified Mem,<br/>Resource Sharing + bne)"]
        L7["Lab 7<br/>5-Stage Pipelined MIPS32<br/>(IF-ID-EX-MEM-WB,<br/>Forwarding, Stall, Flush)"]
        L8["Lab 8<br/>5-Stage Pipelined RISC-V<br/>(RV32I + bne/jalr,<br/>Random & Mutation Verified)"]
        L4 --> L5 --> L6 --> L7 --> L8
    end

    L3 --> L4
```

---

## 2. Bảng tổng hợp 8 bài Lab & Kết quả Tổng hợp FPGA

Tất cả dự án đều nhắm tới chip **Cyclone IV E `EP4CE115F29C7`** trên kit **Terasic DE2-115** (gán chân theo chuẩn [`DE2_115_pin_assignments.csv`](DE2_115_pin_assignments.csv)) và được kiểm chứng nghiêm ngặt bằng mô phỏng RTL / phân tích định thời tĩnh (TimeQuest STA):

| Bài Lab | Chủ đề / Kiến trúc Thiết kế | Ngôn ngữ / Phạm vi | Kiểm chứng Mô phỏng & Tiêm lỗi | Tài nguyên FPGA (`EP4CE115F29C7`) | Đạt Timing (Slow 85 °C) | Bitstream (`.sof`) |
|---|---|---|---|---|---|---|
| **[Lab 1](LESYHUNG_EEEEIU22082_LAB1/)** | Mạch Logic Tổ hợp Cơ bản (Exp 1–6) | Verilog (Behavioral, Dataflow, Gate/Structural) | Testbench cho từng mô hình + Kiểm chứng thực tế trên kit DE2-115 | `1` – `6` LEs (`<1%`)<br/>`0` Regs, `44` Pins | Mạch tổ hợp thuần túy (`0` thanh ghi) | **6 files** (`Lab1_Ex1.sof` .. `Lab1_Ex6.sof`) |
| **[Lab 2](LESYHUNG_EEEEIU22082_LAB2/)** | Khối Số học, Hiển thị & Tuần tự (Exp 1–6 + Bonus) | Verilog-2001 + VHDL-2008 (Co-Simulation) | **13/13** QuestaSim + **11/11** Icarus PASS + **5/5** Bugs Caught | `17` – `231` LEs (`<1%`)<br/>`0` – `108` Regs, `106` Pins | `153.89` – `191.06 MHz` (Slack `+13.502` .. `+14.766 ns`) | **7 files** (`lab2_ex1.sof` .. `lab2_bonus_countdown.sof`) |
| **[Lab 3](LESYHUNG_EEEEIU22082_LAB3/)** | FSM, Controller-Datapath & Bộ nhớ ROM/M9K (Exp 1–5 + Bonus) | Verilog-2001 + VHDL-2008 (One-Hot FSM & M9K) | **13/13** QuestaSim + **11/11** Icarus PASS + **5/5** Bugs Caught | `53` – `260` LEs (`<1%`)<br/>`28` – `155` Regs, `128` M9K bits, `106` Pins | `112.68` – `214.36 MHz` (Slack `+11.125` .. `+15.335 ns`) | **7 files** (`lab3_ex1.sof` .. `lab3_bonus_lock.sof`) |
| **[Lab 4](LESYHUNG_EEEEIU22082_LAB4/)** | 10 Khối cơ bản của CPU đơn chu kỳ (Exp 1–10) | Verilog-2005 (MIPS32 Subsystems + R-Type DP) | **13/13 PASS** (Icarus + QuestaSim) | `40` – `2,149` LEs<br/>`0` – `998` Regs, `106` Pins | `67.75` – `234.41 MHz` (Slack `+5.240 ns` ở E10) | **10 files** (`lab4_e1_top.sof` .. `lab4_e10_top.sof`) |
| **[Lab 5](LESYHUNG_EEEEIU22082_LAB5/)** | Single-Cycle MIPS32 (Ex 1–6 + Bonus) | 10 lệnh cơ sở + `bne`, `ori` + Bonus `andi`, `slti`, `jal`, `jr` | **31/31 PASS** (Icarus + QuestaSim) | Ex5: `5,602` LEs, `3,187` Regs<br/>Ex6: `5,462` LEs, `3,187` Regs | Ex5: `50.28 MHz`<br/>Ex6: `50.89 MHz` (@ 50 MHz) | **2 files** (`lab8.sof`, `lab8_exp6.sof`) |
| **[Lab 6](LESYHUNG_EEEEIU22082_LAB6/)** | Multicycle MIPS32 (13-State FSM, Ex 0–12) | `lw`, `sw`, `add`, `sub`, `and`, `or`, `slt`, `beq`, `bne`, `addi`, `j` | **26/26 PASS** + 100% FSM State/Arc Coverage + **5/5** Bugs Caught | `4,940` LEs (`4%`)<br/>`3,521` Regs, `2,048` Mem bits, `95` Pins | `CLOCK_50` Setup Slack `+16.263 ns`, Hold `+0.403 ns` | **1 file** (`multicycle_mips_de2_115.sof`) |
| **[Lab 7](LESYHUNG_EEEEIU22082_LAB7/)** | 5-Stage Pipelined MIPS32 (Labs 1–13) | 10 lệnh MIPS32 (`add`, `sub`, `and`, `or`, `slt`, `addi`, `lw`, `sw`, `beq`, `j`) + `nop` | **13/13 PASS** (Icarus + QuestaSim) + **9/9** Fault Injections Caught | `3,577` LEs (`3%`)<br/>`2,513` Regs, `3` M9Ks, `106` Pins | `CLOCK_50` `Fmax = 237.14 MHz` (Slack `+15.783 ns`) | **1 file** (`de2_115.sof`) |
| **[Lab 8](LESYHUNG_EEEEIU22082_LAB8/)** | 5-Stage Pipelined RISC-V (Labs 1–18) | RV32I subset (`lw`, `sw`, `R-type`, `I-type`, `beq`, `jal`) + Ext (`bne`, `jalr`) | **26/26** Icarus + **22/22** Questa + **200/200** Random + **18/18 (100%)** Mutants Killed | `5,737` LEs (`5%`)<br/>`3,687` Regs, `0` M9K, `106` Pins | `cpu_clk` `46.76 MHz` (Slack `+10.857 ns` @ 40 ns), `CLOCK_50` `210.17 MHz` | **1 file** (`de2_115.sof`) |

> *Tổng cộng kho lưu trữ lưu giữ **35 file `.sof` chính thức** theo từng bài thí nghiệm (43 file `.sof` tính cả các bản `output_files/` dự phòng) sẵn sàng nạp trực tiếp lên kit DE2-115.*

---

## 3. Cấu trúc thư mục toàn Repository

```text
Digital-System-Design-Laboratory-experiments/
├── README.md                                          # Tài liệu tổng quan toàn bộ kho lưu trữ Labs 1 – 8 (file này)
├── DE2_115_pin_assignments.csv                        # Bảng gán chân chính thức của Terasic cho kit DE2-115
├── .gitignore                                         # Loại bỏ file khóa tạm (~$*, *__lock, wlft*, /transcript)
│
├── LESYHUNG_EEEEIU22082_LAB1/                         # LAB 1: Mạch logic tổ hợp cơ bản trên FPGA (Behavioral/Dataflow/Gate)
│   ├── DSD Lab1_ Basic Combination Logic Circuits_updated_12_10_2026.pdf       # Báo cáo Lab 1 đầy đủ (66 trang + ảnh DE2-115)
│   ├── DSD Lab1_ Basic Combination Logic Circuits_updated_12_10_2026 (2).docx  # Bản Word gốc của báo cáo Lab 1
│   └── EXPERIMENT1/ .. EXPERIMENT6/                   # 6 bài thí nghiệm (All Gates, Half Adder, Full Adder, 4-bit Adder, MUX 2:1, MUX 4:1) + .qpf/.qsf/.sof
│
├── LESYHUNG_EEEEIU22082_LAB2/                         # LAB 2: Khối số học, hiển thị 7 đoạn & mạch tuần tự (Verilog + VHDL-2008)
│   ├── DSD_Lab_Manual_Sequential_Building_Blocks_FPGA.docx
│   └── Sequential_Building_Blocks_DE2_115/
│       ├── src/                                       # 13 module RTL (hex7seg, alu4, d_latch, dff_*, reg_en, tick_gen, bcd_counter, knight_rider, lfsr8, bcd_counter_vhd.vhd, bcd_down_counter, pwm8)
│       ├── fpga/                                      # 7 top-level DE2-115 (lab2_ex1 .. lab2_ex6, lab2_bonus_countdown) + de2_115.qsf/.sdc
│       ├── tb/                                        # 13 self-checking testbenches (2,048-vec ALU, VHDL-2008, mixed Verilog+VHDL, stopwatch 59:59->00:00)
│       ├── simulation/                                # questa/ (13 logs, WF01..WF10 GUI PNGs, .wlf, .do) & iverilog/ (11 runs)
│       ├── verification/                              # Static lint (0 warnings), functional coverage, regression & 5/5 bug injections
│       ├── quartus/                                   # Dự án lab2_de2_115.qpf/.qsf + bitstreams/ (7 file .sof) + compile_summary_*.json
│       ├── documentation/ & hardware_evidence/        # Phân tích kiến trúc, mã nguồn, mô phỏng & trạng thái phần cứng
│       └── report/                                    # Sequential_Building_Blocks_Laboratory_Report (.docx/.pdf) + 5 sơ đồ kỹ thuật
│
├── LESYHUNG_EEEEIU22082_LAB3/                         # LAB 3: Máy trạng thái hữu hạn (FSM), Controller-Datapath & ROM/M9K RAM
│   ├── DSD_Lab_Manual_FSM_Datapath_Memories_FPGA.docx
│   └── FSM_Datapath_Memories_DE2_115/
│       ├── src/                                       # 14 module RTL (key_pulse, seq1011_moore/mealy, seq1011_moore_vhd.vhd, tl_fsm/timer, msg_rom, scroller, ram16x8 M9K, recorder, sw_debounce, combo_lock)
│       ├── fpga/                                      # 7 top-level DE2-115 (lab3_ex1, lab3_ex2, lab3_ex2_vhd_top, lab3_ex3..ex5, lab3_bonus_lock) + de2_115.qsf/.sdc
│       ├── tb/                                        # 13 self-checking testbenches (256-bit random FSM, mixed VHDL, traffic safety monitor, M9K read-first)
│       ├── simulation/                                # questa/ (13 logs, WF01..WF10 GUI PNGs, .wlf, .do) & iverilog/ (11 runs)
│       ├── verification/                              # Static lint (0 warnings), FSM/memory coverage, regression & 5/5 bug injections
│       ├── quartus/                                   # Dự án lab3_de2_115.qpf/.qsf + bitstreams/ (7 file .sof) + compile_summary_*.json
│       ├── documentation/ & hardware_evidence/        # Phân tích kiến trúc, mã nguồn, mô phỏng & trạng thái phần cứng
│       └── report/                                    # FSM_Datapath_Memories_Laboratory_Report (.docx/.pdf) + 5 sơ đồ kỹ thuật
│
├── LESYHUNG_EEEEIU22082_LAB4/                         # LAB 4: Các khối xây dựng cơ bản của CPU đơn chu kỳ
│   ├── DSD_Lab4_Building_Blocks_of_CPU_Design.docx
│   └── DSD_Lab4_Completed_Code/
│       ├── rtl/ & board/                              # 13 module datapath MIPS32 + lab4_board.v + 10 top-level (lab4_e1_top .. lab4_e10_top)
│       ├── tb/ & prog/                                # 13 testbenches + mipsasm.py & chương trình kiểm thử lab4_prog
│       ├── sim/                                       # run_all.sh (Icarus), questa/*.do, logs, .wlf, và 12 ảnh chụp sóng GUI
│       ├── quartus/                                   # Dự án Quartus lab4.qpf/.qsf + 10 file .sof cho từng thí nghiệm
│       └── report/                                    # Lab4_Technical_Report (.docx/.pdf) + QuestaSim_Waveform_Verification_Report (.docx/.pdf) + ảnh phần cứng
│
├── LESYHUNG_EEEEIU22082_LAB5/                         # LAB 5: Vi xử lý Single-Cycle MIPS32 hoàn chỉnh
│   ├── DSD Lab 5_ Single_Cycle_Microprocessor Design_updated_16_11_2026.docx
│   └── DSD_Lab5/
│       ├── lab8/                                      # RTL cơ sở (rtl/), mở rộng bne/ori (exp6/), bonus andi/slti/jal/jr (bonus/), board/, tb/, prog/, sim/
│       ├── simulation/questa/                         # run_all.do (31 targets), wave_WF01..WF09.do, logs/, .wlf
│       ├── quartus/                                   # Dự án FPGA cho Ex5 (lab8.sof) & Ex6 (exp6_board/output_files/lab8_exp6.sof)
│       ├── documentation/                             # Phân tích mã nguồn, lời giải Pre-Lab Q1–Q6, tổng hợp regression & timing
│       └── report/                                    # DSD_Lab5_Report (.docx/.pdf), sơ đồ kiến trúc, script tạo báo cáo
│
├── LESYHUNG_EEEEIU22082_LAB6/                         # LAB 6: Vi xử lý Multicycle MIPS32 (FSM 13 trạng thái)
│   ├── DSD_Lab_Manual_MultiCycle_MIPS_FPGA_v6.docx
│   └── Multicycle_MIPS_DE2_115/
│       ├── src/ & fpga/                               # RTL đa chu kỳ (datapath, maindec 13-state w/ bne, mem hợp nhất) + wrapper DE2-115 debug
│       ├── tb/ & prog/                                # 24 testbenches + mips_monitor.v + asm.py assembler/golden model + 6 chương trình .asm
│       ├── simulation/ & verification/                # questa/ (26 logs, 18 GUI PNGs) + iverilog/ (26 runs) + 100% FSM coverage + 5/5 bug injections
│       ├── quartus/                                   # Dự án Quartus & bitstream multicycle_mips_de2_115.sof
│       └── report/                                    # Multicycle_MIPS_Laboratory_Report (.docx/.pdf)
│
├── LESYHUNG_EEEEIU22082_LAB7/                         # LAB 7: Vi xử lý 5-Stage Pipelined MIPS32
│   ├── DSD_Lab_7_Manual_Pipelined_MIPS_FPGA_v2.docx
│   ├── DSD_Lab7_Pipelined_MIPS_DE2_115_Report.docx & .pdf
│   ├── Deliverables_Verification_Checklist.md         # Checklist kiểm chứng đầy đủ 42 hình & 22 bảng
│   └── DSD_Lab_Pipelined_MIPS_code/
│       ├── src/, steps/, tb/, prog/                   # RTL 5 tầng (IF..WB), hazard unit, testbenches Labs 1–13, fault injection F1–F9
│       ├── results/modelsim/                          # Kịch bản .do, logs biên dịch và 13 ảnh chụp sóng QuestaSim 2024.3
│       └── fpga/de2_115/                              # Dự án Quartus top_de2_115 & bitstream output_files/de2_115.sof
│
└── LESYHUNG_EEEEIU22082_LAB8/                         # LAB 8: Vi xử lý 5-Stage Pipelined RISC-V (RV32I)
    ├── DSD_Lab_8_Manual_Pipelined_RISCV_FPGA.docx
    ├── code/                                          # Bộ mã nguồn gốc đối chiếu & kiểm thử nhanh
    └── Pipelined_RISCV_DSD_Project/
        ├── src/, steps/, ext/, tb/, tests/, tests_ext/# 19 module RTL RV32I 5 tầng, Step 1–8, mở rộng bne/jalr & bộ testbench toàn diện
        ├── tools/                                     # rvgold.py, rv32asm.py, rand_test.py (200 random tests), mutate.py (18 mutants), run_all_win.py
        ├── modelsim/, results/, fpga/de2_115/         # 22 kịch bản Questa 2024.3, 12 ảnh sóng GUI, de2_115.sof & 12 ảnh test phần cứng DE2-115
        └── docs/                                      # Pipelined_RISCV_DSD_Lab_Report (.docx/.pdf), 13 sơ đồ kỹ thuật, verification_summary.md
```

---

## 4. Môi trường Phần cứng & Công cụ EDA

### Phần cứng FPGA
- **Board:** Terasic DE2-115 Development and Education Board
- **FPGA Device:** Intel / Altera Cyclone IV E `EP4CE115F29C7` (`114,480` LEs, `432` khối M9K = `3,981,312` RAM bits, `529` user I/O pins)
- **Xung nhịp hệ thống:** `CLOCK_50` (50 MHz, chu kỳ `20.0 ns` tại chân `PIN_Y2`, chuẩn `3.3-V LVTTL`)
- **Ngoại vi sử dụng xuyên suốt Labs 1 – 8:**
  - `KEY[3:0]` — 4 nút nhấn active-low có Schmitt trigger kết hợp đồng bộ hóa 2-FF / tạo xung 1 chu kỳ (`key_pulse`) hoặc chống dội (`debounce`)
  - `SW[17:0]` — 18 công tắc gạt nhập dữ liệu toán hạng, điều khiển chế độ chạy (`step`/`auto-run`, tốc độ, nạp mã khóa) và chọn thanh ghi/địa chỉ debug
  - `HEX7`–`HEX0` — 8 LED 7 đoạn active-low hiển thị MSSV (`2082` / `00022082`), đồng hồ `MM:SS`, chuỗi cuộn ROM, hoặc thanh ghi 32-bit của CPU (`PC`, `Instr`, `ALUOut`, `RegFile`, `DataMem`)
  - `LEDR[17:0]` & `LEDG[8:0]` — Hiển thị kết quả cổng logic, cờ ALU (`N, V, C, Z`), hiệu ứng Knight Rider / PWM, đèn giao thông, cảnh báo khóa số và trạng thái FSM / Pipeline (`Stall`, `Flush`, `Forward`)

### Phần mềm & Toolchain đã kiểm chứng
- **Tổng hợp & Phân tích Định thời FPGA:** Intel Quartus Prime Lite Edition `24.1std.0 Build 1077` (cùng Quartus II `13.1` ở Lab 1)
- **Mô phỏng RTL Đa ngôn ngữ (Verilog + VHDL-2008) & Sóng GUI:** Questa Intel Starter FPGA Edition-64 `2024.3` (`vlog -lint`, `vcom -2008`, `vsim`)
- **Mô phỏng Mã nguồn mở:** Icarus Verilog `12.0` (`iverilog -g2005 -Wall`, `vvp`) & GTKWave `3.3.100`
- **Tự động hóa, Assembler, Golden Model & Báo cáo:** Python `3.x` (`mipsasm.py`, `asm.py`, `rvgold.py`, `rv32asm.py`, `rand_test.py`, `mutate.py`, `capture_waveforms.py`, `generate_diagrams.py`, `build_report.py`)

---

## 5. Chi tiết từng bài thực hành (Labs 1 – 8)

### 5.1 Lab 1 — Basic Combinational Logic Circuits in FPGA
- **Thư mục chính:** [`LESYHUNG_EEEEIU22082_LAB1/`](LESYHUNG_EEEEIU22082_LAB1/)
- **Nội dung 6 thí nghiệm (Exp 1 – Exp 6)** — so sánh đối chiếu 3 phương pháp mô tả phần cứng (**Behavioral**, **Dataflow**, **Gate-Level / Structural**):
  1. **Exp 1 (`Lab1_Ex1`):** Hiện thực đồng thời 7 cổng logic cơ bản (`AND`, `OR`, `NOT`, `NAND`, `NOR`, `XOR`, `XNOR`) ánh xạ từ `SW[2:1]` ra `LEDG[6:0]`.
  2. **Exp 2 (`Lab1_Ex2`):** Bộ cộng bán phần (**Half Adder** — `Sum`, `Carry`) theo cả 3 mô hình.
  3. **Exp 3 (`Lab1_Ex3`):** Bộ cộng toàn phần 1-bit (**Full Adder** — `S`, `Cout`) theo cả 3 mô hình.
  4. **Exp 4 (`Lab1_Ex4`):** Bộ cộng nối tiếp 4-bit (**4-Bit Ripple-Carry Adder**) ghép phân cấp từ 4 khối `full_adder_STRU` đối chiếu với mô hình Dataflow (`SW[3:0] + SW[7:4] + SW[8]`).
  5. **Exp 5 (`Lab1_Ex5`):** Bộ dồn kênh **2-to-1 Multiplexer** theo 3 mô hình.
  6. **Exp 6 (`Lab1_Ex6`):** Bộ dồn kênh **4-to-1 Multiplexer** giải mã từ `{SW[5], SW[4]}` chọn `SW[3:0]`.
- **Kết quả nổi bật:** Biên dịch đầy đủ **6 file `.sof`** cho chip `EP4CE115F29C7` (`1`–`6` LEs, `0` thanh ghi), viết testbench mô phỏng cho từng phương pháp và kiểm chứng thực nghiệm trực tiếp trên kit DE2-115 trong báo cáo 66 trang.

---

### 5.2 Lab 2 — Arithmetic, Display, and Sequential Building Blocks (Verilog & VHDL)
- **Thư mục chính:** [`LESYHUNG_EEEEIU22082_LAB2/Sequential_Building_Blocks_DE2_115/`](LESYHUNG_EEEEIU22082_LAB2/Sequential_Building_Blocks_DE2_115/)
- **Nội dung 6 thí nghiệm + Bonus (Exp 1 – Exp 6 & Bonus):**
  1. **Exp 1 (`hex7seg`, `lab2_ex1`):** Bộ giải mã LED 7 đoạn active-low `0..F` không suy diễn latch, hiển thị cố định MSSV `2082` (`EEEEIU22082`) trên `HEX7..HEX4`, giải mã `SW[15:0]` trên `HEX3..HEX0` và xóa màn hình qua `SW[17]`.
  2. **Exp 2 (`alu4`, `lab2_ex2`):** Khối ALU 4-bit 8 phép toán (`ADD`, `SUB`, `AND`, `OR`, `XOR`, `NOT`, `SHL`, `SHR`) xuất đầy đủ 4 cờ trạng thái `N, V, C, Z` theo quy ước carry/no-borrow chuẩn ARM/PIC.
  3. **Exp 3 (`d_latch`, `dff_async`, `dff_sync`, `reg_en`, `lab2_ex3`):** So sánh trực tiếp tính trong suốt theo mức của D-Latch (chủ đích tạo Warning 10240) với D Flip-Flop reset bất đồng bộ, DFF reset đồng bộ và thanh ghi có `en`.
  4. **Exp 4 (`tick_gen`, `bcd_counter`, `lab2_ex4`):** Thiết kế đồng bộ một miền xung nhịp `CLOCK_50` duy nhất với xung cho phép 1 chu kỳ (`tick_gen`) ghép tầng 4 bộ đếm BCD tạo đồng hồ bấm giờ `MM:SS` (`00:00` → `59:59` → `00:00`).
  5. **Exp 5 (`knight_rider`, `lfsr8`, `lab2_ex5`):** Thanh ghi dịch hai chiều 18-LED **Knight Rider** tự đảo chiều ở biên kết hợp bộ sinh chuỗi giả ngẫu nhiên **8-bit Fibonacci LFSR** chu kỳ cực đại 255 trạng thái (`x^8 + x^6 + x^5 + x^4 + 1`) có bảo vệ hạt giống `0x00 -> 0x01`.
  6. **Exp 6 (`bcd_counter_vhd.vhd`, `lab2_ex6`):** Viết thực thể bộ đếm BCD bằng **VHDL-2008** và đồng mô phỏng / tổng hợp hỗn hợp trực tiếp bên trong wrapper Verilog `lab2_ex6` (cho kết quả tổng hợp khớp tuyệt đối `141` LEs với bản thuần Verilog).
  7. **Bonus (`bcd_down_counter`, `pwm8`, `lab2_bonus_countdown`):** Đồng hồ đếm ngược `MM:SS` nạp giá trị đặt từ `SW`, nháy báo động `00:00` điều chế độ sáng bằng khối **PWM 8-bit (`195.3 kHz`)**.
- **Kết quả nổi bật:** **13/13** testbench PASS trên QuestaSim 2024.3 (bao gồm quét vét cạn `2,048` vector ALU và co-simulation Verilog+VHDL), **11/11** PASS trên Icarus Verilog, bắt **5/5** lỗi tiêm, chụp **10 ảnh sóng GUI (`WF01`–`WF10`)** và tổng hợp thành công **7 file `.sof`** (`Fmax = 153.89 – 191.06 MHz`).

---

### 5.3 Lab 3 — Finite State Machines, Controller-Datapath Design, and Synchronous Memories (ROM, M9K RAM)
- **Thư mục chính:** [`LESYHUNG_EEEEIU22082_LAB3/FSM_Datapath_Memories_DE2_115/`](LESYHUNG_EEEEIU22082_LAB3/FSM_Datapath_Memories_DE2_115/)
- **Nội dung 5 thí nghiệm + Bonus (Exp 1 – Exp 5 & Bonus):**
  1. **Exp 1 (`key_pulse`, `lab3_ex1`):** Chuỗi đồng bộ hóa chống siêu ổn định 2-FF (`s1, s2`) kết hợp mạch phát hiện cạnh xuống 1 chu kỳ (`pulse = s3 & ~s2`), đối chiếu bộ đếm số lần nhấn thật với bộ đếm mức thô trên `HEX`.
  2. **Exp 2 (`seq1011_moore`, `seq1011_mealy`, `seq1011_moore_vhd.vhd`, `lab3_ex2`, `lab3_ex2_vhd_top`):** Bộ phát hiện chuỗi chồng lấp `"1011"` so sánh trực tiếp **Moore 5 trạng thái** và **Mealy 4 trạng thái** (sớm hơn 1 nhịp trước cạnh xung), kèm phiên bản **VHDL-2008** cho kết quả tổng hợp y hệt từng bit (`53` LEs, `28` Regs, `112.68 MHz` One-Hot FSM).
  3. **Exp 3 (`tl_fsm`, `tl_timer`, `lab3_ex3`):** Phân tách chuẩn **Controller – Datapath** cho hệ thống đèn giao thông 6 pha chu kỳ 22 giây có nút xin đường cho người đi bộ rút ngắn pha xanh (`t > 2 -> T_SHORT = 2`) và đảm bảo an toàn loại trừ tương hỗ tuyệt đối.
  4. **Exp 4 (`msg_rom`, `scroller`, `lab3_ex4`):** Bộ nhớ **ROM đồng bộ `32 × 7-bit`** lưu thông điệp cá nhân hóa `"HELLO dSd LAb3 - 00022082   "` cuộn qua thanh ghi dịch 56-bit trên `HEX7..HEX0` với 4 tốc độ (`1/2/4/8` ký tự/giây) và tạm dừng.
  5. **Exp 5 (`ram16x8`, `recorder`, `lab3_ex5`):** Khối **RAM đồng bộ một cổng `16 × 8-bit` kiểu Read-First** suy diễn trực tiếp vào khối phần cứng **Cyclone IV E M9K (`128` memory bits)**, điều khiển bởi FSM 3 trạng thái (`REC`, `WRITE` 1 chu kỳ, `PLAY` lặp vòng có chốt chặn danh sách rỗng & đầy 16 mẫu).
  6. **Bonus (`sw_debounce`, `combo_lock`, `lab3_bonus_lock`):** Mạch chống dội công tắc cơ học `10 ms` (`500,000` chu kỳ `CLOCK_50`) ghép với FSM khóa số điện tử 4 chữ số lập trình lại được qua RAM (mặc định `2-0-8-2` theo MSSV, khóa báo động `ST_ALARM` khi nhập sai 3 lần liên tiếp).
- **Kết quả nổi bật:** **13/13** testbench PASS trên QuestaSim 2024.3, **11/11** PASS trên Icarus Verilog (`0` warnings), phát hiện **5/5** lỗi tiêm, chụp **10 ảnh sóng GUI (`WF01`–`WF10`)** và tổng hợp thành công **7 file `.sof`** (`Fmax = 112.68 – 214.36 MHz`).

---

### 5.4 Lab 4 — Basic Building Blocks of the Single-Cycle Microprocessor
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
- **Kết quả nổi bật:** Vượt qua **13/13** testbench với `0` lỗi trên cả Icarus Verilog và QuestaSim 2024.3; biên dịch đầy đủ **10 file `.sof`** cho từng bài; chụp đủ **12 ảnh sóng GUI QuestaSim** và đính kèm ảnh kiểm chứng phần cứng trong báo cáo.

---

### 5.5 Lab 5 — Single-Cycle MIPS Microprocessor
- **Thư mục chính:** [`LESYHUNG_EEEEIU22082_LAB5/DSD_Lab5/`](LESYHUNG_EEEEIU22082_LAB5/DSD_Lab5/)
- **Nội dung thiết kế:**
  - Hoàn thiện bộ điều khiển (`maindec`, `aludec`, `controller`) và datapath vi xử lý MIPS đơn chu kỳ thực thi 10 lệnh cơ sở (`add`, `sub`, `and`, `or`, `slt`, `addi`, `lw`, `sw`, `beq`, `j`).
  - **Experiment 6 (Mở rộng ISA):** Bổ sung đường mở rộng không dấu (`zeroext`), tín hiệu điều khiển mở rộng cho lệnh **`bne`** và **`ori`**, kiểm chứng bằng `test_ext.asm`.
  - **Bonus 1 & Bonus 3:** Mở rộng thêm các lệnh **`andi`**, **`slti`**, **`jal`**, và **`jr`** trong `lab8/bonus/`.
- **Kết quả nổi bật:** Vượt qua trọn vẹn **31/31** mục tiêu kiểm thử hồi quy trên cả QuestaSim 2024.3 và Icarus Verilog (`0` cảnh báo biên dịch); tổng hợp thành công cả hai bitstream `lab8.sof` (`Fmax = 50.28 MHz`) và `lab8_exp6.sof` (`Fmax = 50.89 MHz`), đạt yêu cầu xung nhịp `50 MHz` ở góc nhiệt độ xấu nhất (`Slow 1200mV 85C`).

---

### 5.6 Lab 6 — Multicycle MIPS Microprocessor
- **Thư mục chính:** [`LESYHUNG_EEEEIU22082_LAB6/Multicycle_MIPS_DE2_115/`](LESYHUNG_EEEEIU22082_LAB6/Multicycle_MIPS_DE2_115/)
- **Nội dung thiết kế (Exercises 0 – 12):**
  - Thiết kế kiến trúc đa chu kỳ dùng **bộ nhớ hợp nhất** (Unified Instruction/Data Memory `mem.v`) và **tái sử dụng một bộ ALU duy nhất** cho cả tính `PC + 4`, địa chỉ nhánh, địa chỉ bộ nhớ và phép toán thanh ghi.
  - Bộ điều khiển máy trạng thái hữu hạn **13 trạng thái (`maindec.v`)** bao gồm mở rộng lệnh **`bne`** cùng các thanh ghi trung gian không kiến trúc (`IR`, `MDR`, `A`, `B`, `ALUOut`).
  - Hệ thống kiểm chứng chuyên sâu với `mips_monitor.v` theo dõi giao thức phần cứng và đo độ phủ FSM.
- **Kết quả nổi bật:** **26/26** bài chạy hồi quy PASS trên cả QuestaSim và Icarus; đạt **100% độ phủ 13 trạng thái & 19 cung chuyển tiếp FSM**; phát hiện thành công **5/5** kịch bản tiêm lỗi (Bug Injection); xuất **18 ảnh chụp sóng GUI QuestaSim** kèm tài liệu giải thích từng sóng; tổng hợp thành công `multicycle_mips_de2_115.sof` (`4,940` LEs, Setup Slack `+16.263 ns`, kiểm chứng phần cứng DE2-115 kèm 11 ảnh chụp thực tế).

---

### 5.7 Lab 7 — 5-Stage Pipelined MIPS Microprocessor
- **Thư mục chính:** [`LESYHUNG_EEEEIU22082_LAB7/`](LESYHUNG_EEEEIU22082_LAB7/)
- **Nội dung thiết kế (Labs 1 – 13):**
  - Chia datapath và bộ điều khiển thành 5 tầng ống dẫn: **Fetch (IF) → Decode (ID) → Execute (EX) → Memory (MEM) → Writeback (WB)** với các thanh ghi tầng `flopr`, `floprc`, `flopenr`, `flopenrc` và tệp thanh ghi ghi cạnh xuống (`negedge clk`).
  - **Khối xử lý xung đột (`hazard.v`):**
    - *Data Forwarding 2 mức:* Chuyển tiếp từ tầng `MEM` (`10`) và `WB` (`01`) về đầu vào ALU ở tầng `EX` (`ForwardAE`, `ForwardBE`) và bộ so sánh nhánh sớm ở tầng `ID` (`ForwardAD`, `ForwardBD`).
    - *Load-Use & Branch Hazard Stall:* Đóng băng `StallF`, `StallD` và chèn bong bóng `FlushE` khi có phụ thuộc `lw` hoặc phụ thuộc toán hạng `beq` chưa sẵn sàng.
    - *Control Hazard Flush:* Xóa lệnh nạp sai bằng `FlushD` (1 chu kỳ) khi nhảy nhánh `beq` thành công hoặc gặp lệnh `j` ở tầng Decode.
- **Kết quả nổi bật:** **13/13** bài mô phỏng theo từng giai đoạn PASS tuyệt đối; bắt được **9/9** lỗi tiêm (Fault Injection `F1–F9`); đính kèm **13 ảnh chụp sóng QuestaSim 2024.3** và **7 ảnh chụp thực nghiệm trên kit DE2-115**; tổng hợp Quartus đạt `3,577` LEs (`3%`) và `Fmax = 237.14 MHz` trên miền `CLOCK_50`.

---

### 5.8 Lab 8 — 5-Stage Pipelined RISC-V (RV32I) Microprocessor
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

### Lab 1
```powershell
cd "LESYHUNG_EEEEIU22082_LAB1/EXPERIMENT4"
# Tổng hợp FPGA Quartus cho bài cộng 4-bit (tương tự cho EXPERIMENT1 .. EXPERIMENT6)
& "C:\altera_lite\24.1std\quartus\bin64\quartus_sh.exe" --flow compile Lab1_Ex4
```

### Lab 2
```powershell
cd LESYHUNG_EEEEIU22082_LAB2/Sequential_Building_Blocks_DE2_115
# Icarus Verilog (11 pure-Verilog testbenches)
python simulation/iverilog/run_iverilog_all.py
# QuestaSim 2024.3 (13 testbenches bao gồm VHDL-2008 & mixed Verilog+VHDL)
cd simulation/questa
& "C:\altera_lite\24.1std\questa_fse\win64\vsim.exe" -c -do "do run_all.do; quit -f"
# Tổng hợp Quartus Prime Lite cho DE2-115
cd ../../quartus
& "C:\altera_lite\24.1std\quartus\bin64\quartus_sh.exe" --flow compile lab2_de2_115
```

### Lab 3
```powershell
cd LESYHUNG_EEEEIU22082_LAB3/FSM_Datapath_Memories_DE2_115
# Icarus Verilog (11 pure-Verilog testbenches)
python simulation/iverilog/run_iverilog_all.py
# QuestaSim 2024.3 (13 testbenches bao gồm VHDL-2008 Moore FSM & M9K RAM)
cd simulation/questa
& "C:\altera_lite\24.1std\questa_fse\win64\vsim.exe" -c -do "do run_all.do; quit -f"
# Tổng hợp Quartus Prime Lite cho DE2-115
cd ../../quartus
& "C:\altera_lite\24.1std\quartus\bin64\quartus_sh.exe" --flow compile lab3_de2_115
```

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
| **Lab 1** | *(Tích hợp trong báo cáo Lab 1)* | [DSD_Lab1_Report.pdf](LESYHUNG_EEEEIU22082_LAB1/DSD%20Lab1_%20Basic%20Combination%20Logic%20Circuits_updated_12_10_2026.pdf) | [DSD_Lab1_Report.docx](LESYHUNG_EEEEIU22082_LAB1/DSD%20Lab1_%20Basic%20Combination%20Logic%20Circuits_updated_12_10_2026%20%282%29.docx) | [6 `.sof` files (`EXPERIMENT1`..`6`)](LESYHUNG_EEEEIU22082_LAB1/) |
| **Lab 2** | [Lab 2 Manual](LESYHUNG_EEEEIU22082_LAB2/DSD_Lab_Manual_Sequential_Building_Blocks_FPGA.docx) | [Sequential_Building_Blocks_Report.pdf](LESYHUNG_EEEEIU22082_LAB2/Sequential_Building_Blocks_DE2_115/report/Sequential_Building_Blocks_Laboratory_Report.pdf) | [Sequential_Building_Blocks_Report.docx](LESYHUNG_EEEEIU22082_LAB2/Sequential_Building_Blocks_DE2_115/report/Sequential_Building_Blocks_Laboratory_Report.docx) | [7 `.sof` files (`Ex1`..`Ex6` + `Bonus`)](LESYHUNG_EEEEIU22082_LAB2/Sequential_Building_Blocks_DE2_115/quartus/bitstreams/) |
| **Lab 3** | [Lab 3 Manual](LESYHUNG_EEEEIU22082_LAB3/DSD_Lab_Manual_FSM_Datapath_Memories_FPGA.docx) | [FSM_Datapath_Memories_Report.pdf](LESYHUNG_EEEEIU22082_LAB3/FSM_Datapath_Memories_DE2_115/report/FSM_Datapath_Memories_Laboratory_Report.pdf) | [FSM_Datapath_Memories_Report.docx](LESYHUNG_EEEEIU22082_LAB3/FSM_Datapath_Memories_DE2_115/report/FSM_Datapath_Memories_Laboratory_Report.docx) | [7 `.sof` files (`Ex1`..`Ex5`, `VHDL`, `Bonus`)](LESYHUNG_EEEEIU22082_LAB3/FSM_Datapath_Memories_DE2_115/quartus/bitstreams/) |
| **Lab 4** | [Lab 4 Manual](LESYHUNG_EEEEIU22082_LAB4/DSD_Lab4_Building_Blocks_of_CPU_Design.docx) | [Lab4_Technical_Report.pdf](LESYHUNG_EEEEIU22082_LAB4/DSD_Lab4_Completed_Code/report/Lab4_Technical_Report.pdf)<br/>[QuestaSim_Waveform_Report.pdf](LESYHUNG_EEEEIU22082_LAB4/DSD_Lab4_Completed_Code/report/QuestaSim_Waveform_Verification_Report.pdf) | [Lab4_Technical_Report.docx](LESYHUNG_EEEEIU22082_LAB4/DSD_Lab4_Completed_Code/report/Lab4_Technical_Report.docx)<br/>[QuestaSim_Waveform_Report.docx](LESYHUNG_EEEEIU22082_LAB4/DSD_Lab4_Completed_Code/report/QuestaSim_Waveform_Verification_Report.docx) | [10 `.sof` files (`Exp 1`–`10`)](LESYHUNG_EEEEIU22082_LAB4/DSD_Lab4_Completed_Code/quartus/output_files_per_exp/) |
| **Lab 5** | [Lab 5 Manual](LESYHUNG_EEEEIU22082_LAB5/DSD%20Lab%205_%20Single_Cycle_Microprocessor%20Design_updated_16_11_2026.docx) | [DSD_Lab5_Report.pdf](LESYHUNG_EEEEIU22082_LAB5/DSD_Lab5/report/DSD_Lab5_Report.pdf) | [DSD_Lab5_Report.docx](LESYHUNG_EEEEIU22082_LAB5/DSD_Lab5/report/DSD_Lab5_Report.docx) | [lab8.sof](LESYHUNG_EEEEIU22082_LAB5/DSD_Lab5/quartus/output_files/lab8.sof)<br/>[lab8_exp6.sof](LESYHUNG_EEEEIU22082_LAB5/DSD_Lab5/quartus/exp6_board/output_files/lab8_exp6.sof) |
| **Lab 6** | [Lab 6 Manual](LESYHUNG_EEEEIU22082_LAB6/DSD_Lab_Manual_MultiCycle_MIPS_FPGA_v6.docx) | [Multicycle_MIPS_Report.pdf](LESYHUNG_EEEEIU22082_LAB6/Multicycle_MIPS_DE2_115/report/Multicycle_MIPS_Laboratory_Report.pdf) | [Multicycle_MIPS_Report.docx](LESYHUNG_EEEEIU22082_LAB6/Multicycle_MIPS_DE2_115/report/Multicycle_MIPS_Laboratory_Report.docx) | [multicycle_mips_de2_115.sof](LESYHUNG_EEEEIU22082_LAB6/Multicycle_MIPS_DE2_115/quartus/output_files/multicycle_mips_de2_115.sof) |
| **Lab 7** | [Lab 7 Manual](LESYHUNG_EEEEIU22082_LAB7/DSD_Lab_7_Manual_Pipelined_MIPS_FPGA_v2.docx) | [DSD_Lab7_Report.pdf](LESYHUNG_EEEEIU22082_LAB7/DSD_Lab7_Pipelined_MIPS_DE2_115_Report.pdf) | [DSD_Lab7_Report.docx](LESYHUNG_EEEEIU22082_LAB7/DSD_Lab7_Pipelined_MIPS_DE2_115_Report.docx) | [de2_115.sof](LESYHUNG_EEEEIU22082_LAB7/DSD_Lab_Pipelined_MIPS_code/fpga/de2_115/output_files/de2_115.sof) |
| **Lab 8** | [Lab 8 Manual](LESYHUNG_EEEEIU22082_LAB8/DSD_Lab_8_Manual_Pipelined_RISCV_FPGA.docx) | [Pipelined_RISCV_Report.pdf](LESYHUNG_EEEEIU22082_LAB8/Pipelined_RISCV_DSD_Project/docs/Pipelined_RISCV_DSD_Lab_Report.pdf) | [Pipelined_RISCV_Report.docx](LESYHUNG_EEEEIU22082_LAB8/Pipelined_RISCV_DSD_Project/docs/Pipelined_RISCV_DSD_Lab_Report.docx) | [de2_115.sof](LESYHUNG_EEEEIU22082_LAB8/Pipelined_RISCV_DSD_Project/fpga/de2_115/output_files/de2_115.sof) |

---

## Tác giả (Author)

- **Họ và tên:** Lê Sỹ Hùng
- **Mã số sinh viên:** `EEEEIU22082`
- **GitHub:** [@lshug180203](https://github.com/lshug180203)
