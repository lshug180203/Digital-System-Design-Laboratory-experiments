#!/usr/bin/env python3
"""Launch genuine QuestaSim 2024.3 GUI for each archived Lab 2 WLF database,
apply its reusable .do configuration, resize/maximize the Wave window before
zooming, capture an authentic Win32 PrintWindow PNG screenshot, and write a
per-waveform explanation file (<name>_explanation.md)."""
import subprocess
import time
import os
import sys
import ctypes
import ctypes.wintypes as wt
from PIL import Image

VSIM = r"C:\altera_lite\24.1std\questa_fse\win64\vsim.exe"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WLFDIR = os.path.join(ROOT, "simulation", "questa", "waveforms")
SHOTDIR = os.path.join(ROOT, "simulation", "questa", "screenshots")
os.makedirs(SHOTDIR, exist_ok=True)

WAVEFORMS = [
    (
        "WF01_hex7seg_truth_table",
        "tb_hex7seg.wlf",
        False,
        "0ns 80ns",
        """
add wave -divider "WF01 - Exp 1: 4-Bit Hex-to-7-Segment Active-Low Decoder (All 16 Digits 0..F)"
add wave -radix hex /tb_hex7seg/hex
add wave -radix binary /tb_hex7seg/seg /tb_hex7seg/exp_seg
add wave -radix unsigned /tb_hex7seg/errors
wave cursor add -time 12ns -name "Digit 2 (0100100)"
wave cursor add -time 37ns -name "Digit 7 (1111000)"
wave cursor add -time 57ns -name "Digit b (0000011)"
wave cursor add -time 72ns -name "Digit E (0000110)"
""",
        """# WF01 — Hex-to-7-Segment Decoder Truth Table (`hex7seg`)
- **Testbench / WLF:** `tb_hex7seg.wlf` (Experiment 1)
- **Screenshot:** `../screenshots/WF01_hex7seg_truth_table.png`
- **Signals Shown:** `hex[3:0]`, `seg[6:0]`, `exp_seg[6:0]`, `errors`.
- **Verification Proof:** Sweeps all 16 hexadecimal digits `0x0..0xF` (`5 ns` per digit), matching `exp_seg` bit-for-bit (`errors = 0`), with cursors highlighting Pre-Lab Question 1 digits `2` (`0100100`), `7` (`1111000`), `b` (`0000011`), and `E` (`0000110`).
""",
    ),
    (
        "WF02_ex1_de2_115_display",
        "tb_lab2_ex1.wlf",
        True,
        "0ns 60ns",
        """
add wave -divider "WF02 - Exp 1 DE2-115 Top-Level: Student ID (2082), Switch Display & SW[17] Blanking"
add wave -radix hex /tb_lab2_ex1/SW /tb_lab2_ex1/LEDR
add wave -radix binary /tb_lab2_ex1/SW(17)
add wave -divider "Student ID Display (HEX7..HEX4 = 2082)"
add wave -radix binary /tb_lab2_ex1/HEX7 /tb_lab2_ex1/HEX6 /tb_lab2_ex1/HEX5 /tb_lab2_ex1/HEX4
add wave -divider "Switch Hex Display (HEX3..HEX0)"
add wave -radix binary /tb_lab2_ex1/HEX3 /tb_lab2_ex1/HEX2 /tb_lab2_ex1/HEX1 /tb_lab2_ex1/HEX0
wave cursor add -time 25ns -name "SW=ABCD -> AbCd"
wave cursor add -time 35ns -name "SW=0F96"
wave cursor add -time 45ns -name "SW17=1 Blank (7F)"
""",
        """# WF02 — Experiment 1 DE2-115 Multi-Digit Display (`lab2_ex1`)
- **Testbench / WLF:** `tb_lab2_ex1.wlf` (Experiment 1 Board Wrapper)
- **Screenshot:** `../screenshots/WF02_ex1_de2_115_display.png`
- **Verification Proof:** `HEX7..HEX4` continuously display `2082` (`EEEEIU22082`), while `HEX3..HEX0` decode `0000`, `1234`, `ABCD` (`25 ns`), `0F96` (`35 ns`), blank cleanly to `1111111` (`0x7F`) when `SW[17]=1` (`45 ns`), and restore `2082` (`55 ns`).
""",
    ),
    (
        "WF03_alu4_operations_flags",
        "tb_alu4.wlf",
        True,
        "0ns 60ns",
        """
add wave -divider "WF03 - Exp 2: 4-Bit ALU Across All 8 Operations & Status Flags {N,V,C,Z}"
add wave -radix binary /tb_alu4/op
add wave -radix hex /tb_alu4/a /tb_alu4/b /tb_alu4/y /tb_alu4/exp_y
add wave -divider "Status Flags (N, V, C, Z)"
add wave -radix binary /tb_alu4/n /tb_alu4/v /tb_alu4/c /tb_alu4/z /tb_alu4/nvcz
wave cursor add -time 7ns -name "7+1=8 (V=1,N=1)"
wave cursor add -time 12ns -name "9+8=1 (V=1,C=1)"
wave cursor add -time 27ns -name "8-1=7 (V=1,C=1)"
wave cursor add -time 52ns -name "SHL 9<<1 (C=1)"
""",
        """# WF03 — 4-Bit ALU Operations & Flags (`alu4`)
- **Testbench / WLF:** `tb_alu4.wlf` (Experiment 2, first 60 ns showing all 12 manual test rows)
- **Screenshot:** `../screenshots/WF03_alu4_operations_flags.png`
- **Verification Proof:** Demonstrates all 8 opcodes (`ADD, SUB, AND, OR, XOR, NOT, SHL, SHR`) and exact `N, V, C, Z` flags, including signed overflow `7 + 1 = 8` (`NVCZ=1100` at `7 ns`), `9 + 8 = 1` (`NVCZ=0110` at `12 ns`), `8 - 1 = 7` (`NVCZ=0110` at `27 ns`), and shift carry-out (`52 ns`).
""",
    ),
    (
        "WF04_storage_latch_vs_ff",
        "tb_storage.wlf",
        True,
        "0ns 72ns",
        """
add wave -divider "WF04 - Exp 3: Gated D Latch vs Async/Sync Reset DFFs & Enabled Register"
add wave -radix binary /tb_storage/clk /tb_storage/rst_n /tb_storage/g /tb_storage/d /tb_storage/en
add wave -divider "1-Bit Storage Outputs"
add wave -radix binary /tb_storage/q_latch /tb_storage/q_async /tb_storage/q_sync
add wave -divider "8-Bit Load-Enabled Register"
add wave -radix hex /tb_storage/d8 /tb_storage/q_reg
wave cursor add -time 20ns -name "Latch Transparent (g=1)"
wave cursor add -time 43ns -name "Posedge Load A5"
wave cursor add -time 51ns -name "Async rst_n=0 (Sync stays 1)"
wave cursor add -time 60ns -name "Sync Clears on Clk"
""",
        """# WF04 — Gated D Latch vs. Async/Sync DFFs & Enabled Register (`tb_storage`)
- **Testbench / WLF:** `tb_storage.wlf` (Experiment 3)
- **Screenshot:** `../screenshots/WF04_storage_latch_vs_ff.png`
- **Verification Proof:** Directly reproduces Manual Figure 4: `q_latch` follows `d` immediately while `g=1` (`20 ns`) and holds when `g=0`; `q_async`, `q_sync`, and `q_reg` (`0xA5`) load only on `posedge clk` (`43 ns`); asserting `rst_n=0` mid-cycle (`51 ns`) clears `q_async` and `q_reg` immediately while `q_sync` remains `1` until `posedge clk` at `60 ns`.
""",
    ),
    (
        "WF05_tick_bcd_carry_pulse",
        "tb_tick_bcd.wlf",
        False,
        "340ns 450ns",
        """
add wave -divider "WF05 - Exp 4: tick_gen #(4) & Single-Clock Carry Pulse co = en && (q == 9)"
add wave -radix binary /tb_tick_bcd/clk /tb_tick_bcd/rst_n /tb_tick_bcd/tick /tb_tick_bcd/co0
add wave -radix unsigned /tb_tick_bcd/u_tick/cnt /tb_tick_bcd/s1 /tb_tick_bcd/s0
wave cursor add -time 385ns -name "s0=9, tick=0 -> co0=0"
wave cursor add -time 405ns -name "s0=9, tick=1 -> co0=1 (1 clk)"
wave cursor add -time 415ns -name "Wrap 09 -> 10 (co0=0)"
""",
        """# WF05 — Clock-Enable Tick & Single-Clock BCD Carry Pulse (`tick_gen`, `bcd_counter`)
- **Testbench / WLF:** `tb_tick_bcd.wlf` (Experiment 4, zoomed `340–450 ns`)
- **Screenshot:** `../screenshots/WF05_tick_bcd_carry_pulse.png`
- **Verification Proof:** Reproduces Manual Figure 5: `tick` pulses high for 1 clock every 4 cycles; while `s0 = 9` (`375–405 ns`), `co0` stays `0` during the 3 clocks where `tick = 0` (`385 ns`) and pulses `1` for **strictly one clock** at `405 ns` when `tick = 1`, advancing `09 -> 10` cleanly at `415 ns`.
""",
    ),
    (
        "WF06_stopwatch_mmss_wrap",
        "tb_lab2_ex4.wlf",
        True,
        "367380ns 367536ns",
        """
add wave -divider "WF06 - Exp 4 DE2-115 MM:SS Stopwatch: Full 59:59 -> 00:00 Wrap-Around"
add wave -radix binary /tb_lab2_ex4/clk /tb_lab2_ex4/dut/rst_n /tb_lab2_ex4/dut/run /tb_lab2_ex4/dut/tick
add wave -radix unsigned /tb_lab2_ex4/dut/m1 /tb_lab2_ex4/dut/m0 /tb_lab2_ex4/dut/s1 /tb_lab2_ex4/dut/s0
add wave -radix binary /tb_lab2_ex4/dut/c0 /tb_lab2_ex4/dut/c1 /tb_lab2_ex4/dut/c2 /tb_lab2_ex4/dut/c3 /tb_lab2_ex4/dut/blink
wave cursor add -time 367435ns -name "59:58 -> 59:59 (s0=9)"
wave cursor add -time 367525ns -name "59:59 + All Carries c0..c3=1"
wave cursor add -time 367535ns -name "Wrap -> 00:00 (blink=0)"
""",
        """# WF06 — MM:SS Stopwatch Full `59:59 -> 00:00` Rollover (`lab2_ex4`)
- **Testbench / WLF:** `tb_lab2_ex4.wlf` (Experiment 4 Board Top-Level, zoomed `367,380–367,536 ns`)
- **Screenshot:** `../screenshots/WF06_stopwatch_mmss_wrap.png`
- **Verification Proof:** Captures the exact rollover of all four cascaded BCD stages (`59:58 -> 59:59 -> 00:00`): `59:59` begins at `367,435 ns`; at `367,525 ns`, `m1=5, m0=9, s1=5, s0=9` and `tick=1` ripple `c0=c1=c2=c3=1` simultaneously for one clock period, wrapping cleanly to `00:00` while toggling `blink` (`1 -> 0`) on the `367,535 ns` rising edge.
""",
    ),
    (
        "WF07_knight_rider_and_lfsr",
        "tb_shift_lfsr.wlf",
        True,
        "0ns 240ns",
        """
add wave -divider "WF07 - Exp 5: 8-Bit Fibonacci LFSR & Bidirectional Knight Rider Shift Register"
add wave -radix binary /tb_shift_lfsr/clk /tb_shift_lfsr/rst_n /tb_shift_lfsr/en /tb_shift_lfsr/load
add wave -radix hex /tb_shift_lfsr/seed /tb_shift_lfsr/lfsr_q
add wave -divider "Knight Rider (6-bit & 18-bit One-Hot Bouncing Bar)"
add wave -radix binary /tb_shift_lfsr/u_kr6/dir /tb_shift_lfsr/kr6_q
add wave -radix hex /tb_shift_lfsr/kr18_q
wave cursor add -time 65ns -name "KR6 MSB Bounce / LFSR=47"
wave cursor add -time 115ns -name "KR6 LSB Bounce / LFSR=E2"
wave cursor add -time 125ns -name "Zero-Seed Guard (00->01)"
wave cursor add -time 135ns -name "Load Seed B8"
""",
        """# WF07 — Knight Rider Bidirectional Shift Register & 8-Bit LFSR (`knight_rider`, `lfsr8`)
- **Testbench / WLF:** `tb_shift_lfsr.wlf` (Experiment 5)
- **Screenshot:** `../screenshots/WF07_knight_rider_and_lfsr.png`
- **Verification Proof:** Reproduces Manual Figure 8: `lfsr_q` steps through `01, 02, 04, 08, 11, 23, 47, 8E, 1C, 38, 71, E2`; `kr6_q` bounces cleanly at MSB (`100000 -> 010000` at `65 ns`, `lfsr_q=47`) and LSB (`000001 -> 000010` at `115 ns`, `lfsr_q=E2`) without ever duplicating or losing the `1` bit; `seed=0x00` is safely replaced with `0x01` (`125 ns`), followed by `seed=0xB8` load (`135 ns`).
""",
    ),
    (
        "WF08_vhdl_bcd_counter_unit",
        "tb_bcd_counter_vhd.wlf",
        False,
        "0ns 148ns",
        """
add wave -divider "WF08 - Exp 6 Pure VHDL Unit Verification: entity bcd_counter_vhd (MAX=9)"
add wave -radix binary /tb_bcd_counter_vhd/clk /tb_bcd_counter_vhd/rst_n /tb_bcd_counter_vhd/clr /tb_bcd_counter_vhd/en
add wave -radix unsigned /tb_bcd_counter_vhd/dut/cnt /tb_bcd_counter_vhd/q
add wave -radix binary /tb_bcd_counter_vhd/co
wave cursor add -time 96ns -name "cnt=9, en=1 -> co=1"
wave cursor add -time 98ns -name "en=0 -> co=0"
wave cursor add -time 106ns -name "Wrap 9 -> 0"
wave cursor add -time 146ns -name "Sync Clear -> 0"
""",
        """# WF08 — Pure VHDL BCD Counter Unit Verification (`bcd_counter_vhd`)
- **Testbench / WLF:** `tb_bcd_counter_vhd.wlf` (Experiment 6 VHDL Unit)
- **Screenshot:** `../screenshots/WF08_vhdl_bcd_counter_unit.png`
- **Verification Proof:** Compiled with QuestaSim `vcom -2008`: verifies `cnt` counting `0..9`, `co='1'` at `96 ns` (`cnt=9, en='1'`), `co` dropping immediately to `'0'` at `98 ns` when `en='0'`, wrap-around to `0000` (`106 ns`), and synchronous `clr='1'` reset (`146 ns`).
""",
    ),
    (
        "WF09_ex6_mixed_verilog_vhdl",
        "tb_lab2_ex6.wlf",
        True,
        "5850ns 6750ns",
        """
add wave -divider "WF09 - Exp 6 Mixed-Language Simulation: Verilog lab2_ex6 + 4x VHDL bcd_counter_vhd"
add wave -radix binary /tb_lab2_ex6/clk /tb_lab2_ex6/dut/rst_n /tb_lab2_ex6/dut/clr /tb_lab2_ex6/dut/run /tb_lab2_ex6/dut/tick
add wave -divider "VHDL Counter Outputs Inside Verilog Top-Level"
add wave -radix unsigned /tb_lab2_ex6/dut/m1 /tb_lab2_ex6/dut/m0 /tb_lab2_ex6/dut/s1 /tb_lab2_ex6/dut/s0
add wave -radix binary /tb_lab2_ex6/dut/c0 /tb_lab2_ex6/dut/c1
wave cursor add -time 6015ns -name "00:59 -> 01:00 (VHDL Cascade)"
wave cursor add -time 6300ns -name "run=0 Hold 01:00"
wave cursor add -time 6525ns -name "clr=1 -> 00:00"
""",
        """# WF09 — Mixed-Language Verilog + VHDL Stopwatch Integration (`lab2_ex6`)
- **Testbench / WLF:** `tb_lab2_ex6.wlf` (Experiment 6 Mixed-Language)
- **Screenshot:** `../screenshots/WF09_ex6_mixed_verilog_vhdl.png`
- **Verification Proof:** Demonstrates native QuestaSim mixed-language co-simulation of Verilog `lab2_ex6` instantiating four VHDL `bcd_counter_vhd` entities: `00:59 -> 01:00` cascade carry (`6015 ns`), `run=0` pause (`6300 ns`), and synchronous clear to `00:00` (`6525 ns`).
""",
    ),
    (
        "WF10_bonus_countdown_pwm",
        "tb_lab2_bonus.wlf",
        True,
        "2450ns 10500ns",
        """
add wave -divider "WF10 - Bonus Extension: Programmable MM:SS Countdown Timer with Alarm & 8-Bit PWM"
add wave -radix binary /tb_lab2_bonus/clk /tb_lab2_bonus/dut/load /tb_lab2_bonus/dut/run /tb_lab2_bonus/dut/step_en
add wave -radix unsigned /tb_lab2_bonus/dut/m1 /tb_lab2_bonus/dut/m0 /tb_lab2_bonus/dut/s1 /tb_lab2_bonus/dut/s0
add wave -radix binary /tb_lab2_bonus/dut/b0 /tb_lab2_bonus/dut/b1 /tb_lab2_bonus/dut/armed /tb_lab2_bonus/dut/alarm /tb_lab2_bonus/dut/flash
add wave -radix hex /tb_lab2_bonus/LEDR
wave cursor add -time 2585ns -name "Load 01:02"
wave cursor add -time 2885ns -name "Borrow 01:00 -> 00:59"
wave cursor add -time 8785ns -name "00:00 Alarm=1 (LEDR=3FFFF)"
wave cursor add -time 10085ns -name "Alarm Flash Toggle (00000)"
""",
        """# WF10 — Bonus Extension: MM:SS Countdown Timer with Alarm & PWM Dimmer (`lab2_bonus_countdown`)
- **Testbench / WLF:** `tb_lab2_bonus.wlf` (Section III Bonus Extension)
- **Screenshot:** `../screenshots/WF10_bonus_countdown_pwm.png`
- **Verification Proof:** Loads preset `01:02` (`2585 ns`), borrows cleanly across minute boundary `01:00 -> 00:59` (`b0=b1=1` at `2875 ns`, wrapping at `2885 ns`), counts down to `00:00` where `alarm=1` latches (`8785 ns`) lighting `LEDR=3FFFF`, and flashes `LEDR` (`3FFFF -> 00000` at `10,085 ns`) until cleared.
""",
    ),
]


def grab_hwnd_printwindow(hwnd):
    user32 = ctypes.windll.user32
    gdi32 = ctypes.windll.gdi32
    rect = wt.RECT()
    user32.GetWindowRect(hwnd, ctypes.byref(rect))
    w = rect.right - rect.left
    h = rect.bottom - rect.top
    hwnd_dc = user32.GetWindowDC(hwnd)
    mfc_dc = gdi32.CreateCompatibleDC(hwnd_dc)
    bmp = gdi32.CreateCompatibleBitmap(hwnd_dc, w, h)
    old = gdi32.SelectObject(mfc_dc, bmp)
    res = user32.PrintWindow(hwnd, mfc_dc, 2)
    if not res:
        user32.PrintWindow(hwnd, mfc_dc, 0)

    class BITMAPINFOHEADER(ctypes.Structure):
        _fields_ = [
            ("biSize", wt.DWORD), ("biWidth", wt.LONG), ("biHeight", wt.LONG),
            ("biPlanes", wt.WORD), ("biBitCount", wt.WORD), ("biCompression", wt.DWORD),
            ("biSizeImage", wt.DWORD), ("biXPelsPerMeter", wt.LONG), ("biYPelsPerMeter", wt.LONG),
            ("biClrUsed", wt.DWORD), ("biClrImportant", wt.DWORD),
        ]

    bmi = BITMAPINFOHEADER()
    bmi.biSize = ctypes.sizeof(BITMAPINFOHEADER)
    bmi.biWidth = w
    bmi.biHeight = -h
    bmi.biPlanes = 1
    bmi.biBitCount = 32
    bmi.biCompression = 0
    buf = ctypes.create_string_buffer(w * h * 4)
    gdi32.GetDIBits(mfc_dc, bmp, 0, h, buf, ctypes.byref(bmi), 0)
    img = Image.frombuffer("RGB", (w, h), buf, "raw", "BGRX", 0, 1)

    gdi32.SelectObject(mfc_dc, old)
    gdi32.DeleteObject(bmp)
    gdi32.DeleteDC(mfc_dc)
    user32.ReleaseDC(hwnd, hwnd_dc)
    if w > 32 and h > 32:
        img = img.crop((8, 1, w - 8, h - 8))
    return img


def capture_one(name, wlf_name, big_win, zoom_rng, do_body, expl_md):
    wlf_path = os.path.join(WLFDIR, wlf_name).replace("\\", "/")
    do_path = os.path.join(WLFDIR, f"{name}.do")
    expl_path = os.path.join(WLFDIR, f"{name}_explanation.md")
    out_png = os.path.join(SHOTDIR, f"{name}.png")

    opened_flag = os.path.join(WLFDIR, "_opened.flag")
    resized_flag = os.path.join(WLFDIR, "_resized.flag")
    ready_flag = os.path.join(WLFDIR, "_ready.flag")
    for fl in (opened_flag, resized_flag, ready_flag):
        if os.path.exists(fl):
            os.remove(fl)

    with open(expl_path, "w", encoding="utf-8") as ef:
        ef.write(expl_md.strip() + "\n")

    reusable_do = (
        "view -undock wave\n"
        + do_body.strip()
        + "\nconfigure wave -rowmargin 4\n"
        "configure wave -namecolwidth 245\n"
        "configure wave -valuecolwidth 115\n"
        "configure wave -signalnamewidth 1\n"
        "configure wave -timelineunits ns\n"
        f"wave zoom range {zoom_rng}\n"
        "wave refresh\n"
    )
    with open(do_path, "w", encoding="ascii") as f:
        f.write(reusable_do)

    opened_tcl = opened_flag.replace("\\", "/")
    resized_tcl = resized_flag.replace("\\", "/")
    ready_tcl = ready_flag.replace("\\", "/")
    run_do_path = os.path.join(WLFDIR, "_run_capture.do")
    handshake_tcl = f"""
view -undock wave
{do_body.strip()}
configure wave -rowmargin 4
configure wave -namecolwidth 245
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
proc _wait_resize {{}} {{
    if {{[file exists "{resized_tcl}"]}} {{
        update
        wave zoom range {zoom_rng}
        wave refresh
        after 900 {{
            update
            set fh [open "{ready_tcl}" w]
            puts $fh ok
            close $fh
        }}
    }} else {{
        after 200 _wait_resize
    }}
}}
after 600 {{
    update
    set fh [open "{opened_tcl}" w]
    puts $fh ok
    close $fh
    _wait_resize
}}
"""
    with open(run_do_path, "w", encoding="ascii") as f:
        f.write(handshake_tcl)

    proc = subprocess.Popen([VSIM, "-gui", "-view", wlf_path, "-do", run_do_path.replace("\\", "/")])

    deadline = time.time() + 25.0
    while not os.path.exists(opened_flag) and time.time() < deadline:
        time.sleep(0.25)

    user32 = ctypes.windll.user32
    user32.SetProcessDPIAware()
    best = None

    @ctypes.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)
    def enum_cb(hwnd, lparam):
        nonlocal best
        if user32.IsWindowVisible(hwnd):
            n = user32.GetWindowTextLengthW(hwnd)
            if n > 0:
                buf = ctypes.create_unicode_buffer(n + 1)
                user32.GetWindowTextW(hwnd, buf, n + 1)
                t = buf.value
                if t == "Wave" or t.startswith("Wave -") or t.strip() == "Wave":
                    best = (hwnd, t)
        return True

    for _ in range(12):
        user32.EnumWindows(enum_cb, 0)
        if best:
            break
        time.sleep(0.4)

    ok = False
    if best:
        hwnd, title = best
        if big_win:
            user32.ShowWindow(hwnd, 3)
        else:
            user32.ShowWindow(hwnd, 1)
            user32.MoveWindow(hwnd, 50, 50, 1660, 740, True)
        time.sleep(0.6)
        with open(resized_flag, "w", encoding="ascii") as rf:
            rf.write("resized\n")

        deadline2 = time.time() + 20.0
        while not os.path.exists(ready_flag) and time.time() < deadline2:
            time.sleep(0.25)
        time.sleep(0.4)

        img = grab_hwnd_printwindow(hwnd)
        img.save(out_png)
        print(f"CAPTURED {name}: {img.size} (title={title!r}) -> {out_png}")
        ok = True
    else:
        print(f"FAILED to find Wave window for {name}")

    subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True)
    for tmp in (opened_flag, resized_flag, ready_flag, run_do_path):
        if os.path.exists(tmp):
            try:
                os.remove(tmp)
            except OSError:
                pass
    time.sleep(0.5)
    return ok


if __name__ == "__main__":
    only = set(sys.argv[1:]) if len(sys.argv) > 1 else None
    passed = 0
    total = 0
    for item in WAVEFORMS:
        if only and item[0] not in only:
            continue
        total += 1
        if capture_one(*item):
            passed += 1
    print(f"Done: {passed}/{total} genuine QuestaSim screenshots + explanations captured.")
    sys.exit(0 if passed == total else 1)
