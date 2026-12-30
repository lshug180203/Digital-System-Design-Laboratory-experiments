# Questa Intel Starter FPGA Edition 2024.3 — Hướng dẫn chạy & Waveform (Lab 7)

## 1. Trạng thái môi trường & License (Đã xác nhận)
| Tool | Đường dẫn | `vlog.exe` | `vsim.exe` / License |
|---|---|---|---|
| **Questa Intel Starter FPGA Edition-64 2024.3** | `C:\altera_lite\24.1std\questa_fse\win64\` | **PASS** (13/13 script, `0` lỗi, `0` cảnh báo) | **Hợp lệ** (`C:/Users/ADMIN/LR-223164_License.dat`, `HOSTID=d8bbc1b3c671`, hết hạn `27-dec-2027`). **Lưu ý:** License 1 seat — chỉ chạy **1 phiên Questa tại một thời điểm** (không mở đồng thời GUI và CLI `vsim -c`). |
| **ModelSim SE 6.5 (cũ)** | `C:\modeltech_6.5\win32\` | PASS | Không có license (đã chuyển plugin + extension sang Questa 2024.3). |

## 2. Cách chạy nhanh trong Questa 2024.3 GUI
1. Trong cửa sổ **Transcript** của Questa, chuyển vào thư mục gốc dự án:
   ```tcl
   cd c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code
   ```
2. Chạy từng script `.do` (trước khi chạy script tiếp theo, gõ `quit -sim`):
   ```tcl
   do results/modelsim/waveforms/lab01_pipeline_regs/sim_lab01_flops.do
   ```
   ```tcl
   quit -sim
   do results/modelsim/waveforms/lab11_complete_mips/sim_lab11_mipstest.do
   ```
   ```tcl
   quit -sim
   do results/modelsim/waveforms/lab13_de2_115_board/sim_lab13_de2_115.do
   ```
3. Khi testbench kết thúc (`$finish`) và Questa hiện hộp thoại **"Are you sure you want to finish?"** → bấm **`No`** để giữ nguyên cửa sổ Wave!
4. Phóng to vùng cần xem: nhấn **`F`** (`wave zoom full`), hoặc `wave zoom range 70ns 170ns`.
5. Xuất ảnh Wave: **File → Export → Image...** (PNG) lưu vào đúng thư mục trong `results/modelsim/waveforms/`.

## 3. Chạy tự động toàn bộ 13 bài qua CLI (lưu `.wlf` + log)
**Đóng cửa sổ Questa GUI trước** (vì license nodelocked chỉ cho 1 phiên), sau đó chạy:
```powershell
python "C:\Users\ADMIN\.gemini\antigravity\brain\b0cbde7e-827d-42f0-98f5-ea106f58dd44\scratch\run_all_questa.py"
```
Sau khi chạy xong, mở nhanh bất kỳ waveform `.wlf` nào trong GUI bằng:
```tcl
vsim -view results/modelsim/wlf/sim_lab11_mipstest.wlf
```

## 4. Danh sách 13 script `.do` (11 nhóm waveform)
| # | Nhóm | File `.do` | Top Module |
|---|---|---|---|
| 1 | Pipeline Registers | `waveforms/lab01_pipeline_regs/sim_lab01_flops.do` | `tb_flops` |
| 2a | 32-Bit ALU | `waveforms/lab03_alu_regfile/sim_lab03_alu.do` | `tb_alu` |
| 2b | Register File | `waveforms/lab03_alu_regfile/sim_lab03_regfile.do` | `tb_regfile` |
| 3 | Instruction Fetch | `waveforms/lab05_fetch/sim_lab05_fetch.do` | `tb_lab05_fetch` |
| 4 | Instruction Decode | `waveforms/lab06_decode/sim_lab06_decode.do` | `tb_lab06_decode` |
| 5 | Execute Stage | `waveforms/lab07_execute/sim_lab07_execute.do` | `tb_lab07_execute` |
| 6 | Memory & Writeback | `waveforms/lab08_memwb/sim_lab08_nohazard.do` | `tb_lab` (`+dir=sim/nohazard`) |
| 7 | Data Forwarding | `waveforms/lab09_forwarding/sim_lab09_forward.do` | `tb_lab` (`+dir=sim/forward`) |
| 8 | Load-Use Stall | `waveforms/lab10_loaduse_stall/sim_lab10_loaduse.do` | `tb_lab` (`+dir=sim/loaduse`) |
| 9a | Branch & Jump | `waveforms/lab11_branch_jump/sim_lab11_branch.do` | `tb_lab` (`+dir=sim/t3_branch`) |
| 9b | Hazard Unit | `waveforms/lab11_branch_jump/sim_lab11_hazard.do` | `tb_hazard` |
| 10 | Complete MIPS | `waveforms/lab11_complete_mips/sim_lab11_mipstest.do` | `tb_lab` (`+dir=sim/mipstest`) |
| 11 | DE2-115 Wrapper | `waveforms/lab13_de2_115_board/sim_lab13_de2_115.do` | `tb_top_de2_115` |
