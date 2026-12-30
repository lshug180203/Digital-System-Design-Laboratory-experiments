# QuestaSim GUI Waveform Screenshot Export Guide (WF01 – WF09)

Per Section 5 & Section 8 engineering integrity rules, waveform PNG images must only come from **real QuestaSim GUI exports** (never hand-drawn or synthetically generated). Real QuestaSim 2024.3 `.wlf` waveform databases (`WF01.wlf` – `WF09.wlf`) and full transcripts (`wave_WF01.log` – `wave_WF09.log`) have already been generated and verified in `../logs/`.

## Step-by-Step GUI Screenshot Export Procedure

1. Open **Questa Intel Starter FPGA Edition 2024.3** GUI:
   ```powershell
   C:\altera_lite\24.1std\questa_fse\win64\vsim.exe
   ```
2. In the QuestaSim **Transcript** pane at the bottom, run each `.do` script below one at a time. Each script compiles the required modules, elaborates with `-voptargs="+acc"`, uses `onfinish stop` so `$finish` does not close QuestaSim, groups signals with hex/binary radices, adds locked named cursors, and sets the zoom window.
3. Click inside the **Wave** pane so it is active, then choose:
   **Menu:** `File` $\rightarrow$ `Export` $\rightarrow$ `Image...`
   - **Format:** PNG (`*.png`)
   - Save into this folder (`c:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa/screenshots/`) using the exact filename in the table below:

| Waveform ID | Command to Run in QuestaSim Transcript | Menu Action & Target Filename | Key Signals & Cursors to Verify Before Saving |
|---|---|---|---|
| **WF01** | `do C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa/wave_WF01.do` | `File -> Export -> Image...` $\rightarrow$ `WF01_mux2_flopenr.png` | `flopenr` `qe` holds `0x00000044` at `35 ns` when `en=0` while `flopr` `q` updates to `0x00000088`; `mux2` `y` selects `d0`/`d1` |
| **WF02** | `do C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa/wave_WF02.do` | `File -> Export -> Image...` $\rightarrow$ `WF02_alu_slt_overflow.png` | Vector `#14` (`14.5 ns`): `a=80000000, b=7FFFFFFF, sum=00000001, ovf=1 -> result=00000001`; Vector `#15` (`15.5 ns`): `result=00000000, zero=1` |
| **WF03** | `do C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa/wave_WF03.do` | `File -> Export -> Image...` $\rightarrow$ `WF03_regfile.png` | Synchronous writes `wa3=0..31` on `posedge clk`, combinational reads on `rd1/rd2/rd3`, `$0` stays `0x00000000`, `we3=0` holds `$5` |
| **WF04** | `do C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa/wave_WF04.do` | `File -> Export -> Image...` $\rightarrow$ `WF04_dmem_imem.png` | `imem` 18 words, `dmem` writes at `25/35/45 ns` (`mem[80]=7`, `mem[84]=CAFEF00D`, `mem[0]=12345678`), dual combinational reads `rd`/`rd2` |
| **WF05** | `do C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa/wave_WF05.do` | `File -> Export -> Image...` $\rightarrow$ `WF05_fetch.png` | `reset=1` holds `pc=0` (`0..22 ns`), then `pc` steps `00, 04, 08, ..., 1c` and `instr` updates combinationally right after `pc` |
| **WF06** | `do C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa/wave_WF06.do` | `File -> Export -> Image...` $\rightarrow$ `WF06_controller.png` | All 11 Table 10 rows (`add, sub, and, or, slt, addi, lw, sw, beq z=0, beq z=1, j`), showing `pcsrc=1` only for `beq` with `zero=1` |
| **WF07** | `do C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa/wave_WF07.do` | `File -> Export -> Image...` $\rightarrow$ `WF07_memfile_cpu.png` | Full 16-cycle `memfile.asm`: `beq` not taken (`85 ns`), `beq` taken (`105 ns`), `sw` to 80 (`145 ns`), `lw` from 80 (`155 ns`), `j` (`165 ns`), final `sw` 7 to 84 (`175 ns`) |
| **WF08** | `do C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa/wave_WF08.do` | `File -> Export -> Image...` $\rightarrow$ `WF08_exp6_bne_ori.png` | `test_ext.asm`: Cycle 0 `ori 0x8001` (`zeroext=1 -> signimm=00008001`), Cycle 6 `bne` taken (`bne=1, zero=0 -> pcsrc=1`), final `sw` 15 to 84 & `0x80F1` to 88 |
| **WF09** | `do C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa/wave_WF09.do` | `File -> Export -> Image...` $\rightarrow$ `WF09_board_lab8_top.png` | `KEY[1]` reset, `KEY[0]` single-step `en` pulses (`PC: 0 -> 4 -> 8 -> c`), fast run (`SW[17:16]=11`), `LEDG[0]` PASS=1, `fib` `LEDG[7]` halted=1, `HEX3..0` |
