#!/usr/bin/env python3
"""Launch genuine QuestaSim 2024.3 GUI for each archived Lab 3 WLF database,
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
        "WF01_key_pulse_synchronizer",
        "tb_key_pulse.wlf",
        False,
        "0ns 510ns",
        """
add wave -divider "WF01 - Exp 1: 2-FF Metastability Synchronizer (s1, s2), s3 & 1-Clock Falling-Edge Pulse"
add wave -radix binary /tb_key_pulse/clk /tb_key_pulse/rst_n /tb_key_pulse/key_n
add wave -divider "Synchronizer Chain & Outputs"
add wave -radix binary /tb_key_pulse/dut/s1 /tb_key_pulse/dut/s2 /tb_key_pulse/dut/s3 /tb_key_pulse/pressed /tb_key_pulse/pulse
add wave -radix unsigned /tb_key_pulse/pulse_cnt
wave cursor add -time 38ns -name "Async key_n=0"
wave cursor add -time 75ns -name "1-Clk Pulse #1 (s3=1,s2=0)"
wave cursor add -time 395ns -name "1-Clk Pulse #2"
""",
        """# WF01 — 2-FF Synchronizer & Falling-Edge Detector (`key_pulse`)
- **Testbench / WLF:** `tb_key_pulse.wlf` (Experiment 1)
- **Screenshot:** `../screenshots/WF01_key_pulse_synchronizer.png`
- **Verification Proof:** Reproduces Manual Figure 3: an asynchronous mid-cycle press (`key_n=0` at `38 ns`) propagates through `s1` (`50 ns`) and `s2` (`70 ns`), generating a **strictly 1-clock-wide** `pulse = s3 & ~s2` (`70–90 ns`) regardless of how many cycles the button remains held (`pressed=1`), followed by a second clean 1-clock pulse at `395 ns`.
""",
    ),
    (
        "WF02_ex1_press_vs_level_counter",
        "tb_lab3_ex1.wlf",
        True,
        "100ns 1650ns",
        """
add wave -divider "WF02 - Exp 1 DE2-115 Top-Level: One-Pulse Press Counter vs Multi-Clock Level Counter"
add wave -radix binary /tb_lab3_ex1/CLOCK_50 /tb_lab3_ex1/dut/rst_n /tb_lab3_ex1/KEY(1) /tb_lab3_ex1/KEY(0)
add wave -radix binary /tb_lab3_ex1/dut/p_count /tb_lab3_ex1/dut/held /tb_lab3_ex1/dut/p_clear
add wave -radix unsigned /tb_lab3_ex1/dut/presses /tb_lab3_ex1/dut/level_cnt
wave cursor add -time 235ns -name "Press #1 (presses=1)"
wave cursor add -time 1295ns -name "After 5 Presses (presses=5, level=31)"
wave cursor add -time 1455ns -name "KEY0 Clear -> 0"
""",
        """# WF02 — Experiment 1 DE2-115 Press Counter vs. Level Counter (`lab3_ex1`)
- **Testbench / WLF:** `tb_lab3_ex1.wlf` (Experiment 1 Board Top-Level)
- **Screenshot:** `../screenshots/WF02_ex1_press_vs_level_counter.png`
- **Verification Proof:** Across 5 presses of varying hold lengths (`4, 8, 3, 10, 6` clocks), `presses` increments cleanly `0 -> 1 -> 2 -> 3 -> 4 -> 5` on `p_count` while `level_cnt` counts every clock `held=1` up to `31` (`1295 ns`), then both reset synchronously to `0` on `p_clear` (`1455 ns`).
""",
    ),
    (
        "WF03_seq1011_moore_vs_mealy",
        "tb_seq1011.wlf",
        True,
        "0ns 240ns",
        """
add wave -divider "WF03 - Exp 2: Overlapping '1011' Moore (5-State) vs Mealy (4-State) Timing"
add wave -radix binary /tb_seq1011/clk /tb_seq1011/rst_n /tb_seq1011/en /tb_seq1011/x
add wave -divider "Moore FSM (Post-Edge Output z_moore in S4)"
add wave -radix unsigned /tb_seq1011/st_moore
add wave -radix binary /tb_seq1011/z_moore
add wave -divider "Mealy FSM (Pre-Edge Output z_mealy = S3 & x)"
add wave -radix unsigned /tb_seq1011/st_mealy
add wave -radix binary /tb_seq1011/z_mealy
wave cursor add -time 74ns -name "Bit 4 Pre-Edge: Mealy z=1"
wave cursor add -time 78ns -name "Bit 4 Post-Edge: Moore S4 z=1"
wave cursor add -time 138ns -name "Bit 7 Overlap #2: Moore S4"
wave cursor add -time 218ns -name "Bit 11 Detect #3: Moore S4"
""",
        """# WF03 — Overlapping `"1011"` Moore vs. Mealy FSM Timing (`seq1011_moore`, `seq1011_mealy`)
- **Testbench / WLF:** `tb_seq1011.wlf` (Experiment 2, first 240 ns showing the 11-bit manual stream)
- **Screenshot:** `../screenshots/WF03_seq1011_moore_vs_mealy.png`
- **Verification Proof:** Directly reproduces Manual Figure 6 across `1-0-1-1-0-1-1-1-0-1-1`: at `74 ns` (before the 4th bit's enabling edge), `st_mealy=3` and `x=1` assert `z_mealy=1` immediately, whereas `z_moore=1` asserts *after* the rising edge enters `st_moore=4` (`78 ns`), repeating identically on overlapping bit 7 (`138 ns`) and bit 11 (`218 ns`).
""",
    ),
    (
        "WF04_vhdl_moore_and_mixed_ex2",
        "tb_lab3_ex2_vhd.wlf",
        True,
        "120ns 2150ns",
        """
add wave -divider "WF04 - Exp 2 Mixed-Language DE2-115: VHDL seq1011_moore_vhd + Verilog seq1011_mealy"
add wave -radix binary /tb_lab3_ex2_vhd/CLOCK_50 /tb_lab3_ex2_vhd/dut/rst_n /tb_lab3_ex2_vhd/SW(0) /tb_lab3_ex2_vhd/dut/step
add wave -radix unsigned /tb_lab3_ex2_vhd/dut/st_moore /tb_lab3_ex2_vhd/dut/st_mealy /tb_lab3_ex2_vhd/dut/hits
add wave -radix binary /tb_lab3_ex2_vhd/LEDG(0) /tb_lab3_ex2_vhd/LEDG(1) /tb_lab3_ex2_vhd/dut/history
wave cursor add -time 795ns -name "Hit #1 (VHDL S4, hits=1)"
wave cursor add -time 1335ns -name "Hit #2 Overlap (hits=2)"
wave cursor add -time 2055ns -name "Hit #3 (hits=3, hist=10111011)"
""",
        """# WF04 — Mixed-Language Verilog + VHDL `"1011"` Sequence Detector (`lab3_ex2_vhd_top`)
- **Testbench / WLF:** `tb_lab3_ex2_vhd.wlf` (Experiment 2 Mixed-Language)
- **Screenshot:** `../screenshots/WF04_vhdl_moore_and_mixed_ex2.png`
- **Verification Proof:** Co-simulates Verilog `lab3_ex2_vhd_top` instantiating VHDL enumerated-state `seq1011_moore_vhd` alongside Verilog `seq1011_mealy`: produces all 3 overlapping detections (`795, 1335, 2055 ns`) and final `history = 10111011`.
""",
    ),
    (
        "WF05_traffic_light_full_cycle",
        "tb_tl_unit.wlf",
        True,
        "0ns 920ns",
        """
add wave -divider "WF05 - Exp 3 Traffic-Light Controller + Timer Datapath: Full 22-Tick 6-State Cycle"
add wave -radix binary /tb_tl_unit/clk /tb_tl_unit/rst_n /tb_tl_unit/tick /tb_tl_unit/load /tb_tl_unit/dec /tb_tl_unit/last
add wave -radix unsigned /tb_tl_unit/state /tb_tl_unit/load_val /tb_tl_unit/t
add wave -divider "Moore Road Lamp Outputs {R,Y,G}"
add wave -radix binary /tb_tl_unit/ns /tb_tl_unit/ew
wave cursor add -time 25ns -name "S0 NS_G (t=8, ns=001)"
wave cursor add -time 345ns -name "S1 NS_Y (t=2, ns=010)"
wave cursor add -time 425ns -name "S2 ALL_R1 (t=1, 100/100)"
wave cursor add -time 465ns -name "S3 EW_G (t=8, ew=001)"
wave cursor add -time 785ns -name "S4 EW_Y (t=2, ew=010)"
wave cursor add -time 865ns -name "S5 ALL_R2 -> Wrap S0"
""",
        """# WF05 — Traffic-Light Controller + Timer Datapath Full 22-Tick Cycle (`tl_fsm`, `tl_timer`)
- **Testbench / WLF:** `tb_tl_unit.wlf` (Experiment 3, `0–920 ns`)
- **Screenshot:** `../screenshots/WF05_traffic_light_full_cycle.png`
- **Verification Proof:** Reproduces Manual Figure 9: `state` steps through all 6 phases `NS_G (8 ticks) -> NS_Y (2) -> ALL_R1 (1) -> EW_G (8) -> EW_Y (2) -> ALL_R2 (1) -> NS_G` (`22` ticks total), loading `dur(nx)` whenever `tick & last` asserts and maintaining strict mutual exclusion between `ns` and `ew`.
""",
    ),
    (
        "WF06_traffic_light_pedestrian",
        "tb_tl_unit.wlf",
        True,
        "900ns 1360ns",
        """
add wave -divider "WF06 - Exp 3 Pedestrian Request Shortening (t=7 -> 2) & t<=2 No-Shorten Guard"
add wave -radix binary /tb_tl_unit/clk /tb_tl_unit/tick /tb_tl_unit/ped /tb_tl_unit/req /tb_tl_unit/load /tb_tl_unit/last
add wave -radix unsigned /tb_tl_unit/state /tb_tl_unit/load_val /tb_tl_unit/t
add wave -radix binary /tb_tl_unit/ns /tb_tl_unit/ew
wave cursor add -time 945ns -name "ped=1 at NS_G t=7 -> req=1"
wave cursor add -time 985ns -name "Shortened: load T_SHORT=2"
wave cursor add -time 1065ns -name "Enter NS_Y -> req Cleared"
""",
        """# WF06 — Traffic-Light Pedestrian Request Shortening (`tl_fsm`)
- **Testbench / WLF:** `tb_tl_unit.wlf` (Experiment 3, zoomed `900–1360 ns`)
- **Screenshot:** `../screenshots/WF06_traffic_light_pedestrian.png`
- **Verification Proof:** Pressing `ped=1` during `NS_G` while `t=7 > 2` (`945 ns`) sets `req=1`; on the next `tick`, `load=1` reloads `t <= 2` (`T_SHORT`, `985 ns`), and `req` clears automatically to `0` upon transitioning into `NS_Y` (`1065 ns`).
""",
    ),
    (
        "WF07_rom_scroller_hello_id",
        "tb_lab3_ex4.wlf",
        True,
        "50ns 5090ns",
        """
add wave -divider "WF07 - Exp 4 Synchronous 32x7 ROM Scroller: 'HELLO dSd LAb3 - 00022082   '"
add wave -radix binary /tb_lab3_ex4/CLOCK_50 /tb_lab3_ex4/dut/rst_n /tb_lab3_ex4/dut/tick /tb_lab3_ex4/SW(2)
add wave -radix unsigned /tb_lab3_ex4/dut/a
add wave -radix hex /tb_lab3_ex4/dut/u_scroller/ch
add wave -divider "8-Character Scrolling Display (HEX7..HEX0)"
add wave -radix hex /tb_lab3_ex4/HEX7 /tb_lab3_ex4/HEX6 /tb_lab3_ex4/HEX5 /tb_lab3_ex4/HEX4 /tb_lab3_ex4/HEX3 /tb_lab3_ex4/HEX2 /tb_lab3_ex4/HEX1 /tb_lab3_ex4/HEX0
wave cursor add -time 950ns -name "a=5: HEX4..0 = HELLO"
wave cursor add -time 1200ns -name "SW[2]=1 Pause (a=5)"
wave cursor add -time 4630ns -name "a=25: HEX7..0 = 00022082"
wave cursor add -time 5050ns -name "Wrap a=27 -> 0"
""",
        """# WF07 — Synchronous `32 x 7` ROM 8-Display Message Scroller (`lab3_ex4`)
- **Testbench / WLF:** `tb_lab3_ex4.wlf` (Experiment 4 Board Top-Level, `50–5090 ns`)
- **Screenshot:** `../screenshots/WF07_rom_scroller_hello_id.png`
- **Verification Proof:** Verifies 1-clock synchronous ROM read feeding the 56-bit shift register: after 5 steps (`890 ns`, cursor `950 ns`), `HEX4..HEX0` show `H E L L O`; `SW[2]=1` freezes `a=5` (`1200 ns`); resuming scrolls through the entire message to `a=25` (`4570 ns`, cursor `4630 ns`), where `HEX7..HEX0` display Student ID `00022082` (`EEEEIU22082`), before wrapping `27 -> 0` at `5050 ns`.
""",
    ),
    (
        "WF08_ram16x8_read_first",
        "tb_ram_recorder.wlf",
        False,
        "0ns 36ns",
        """
add wave -divider "WF08 - Exp 5 Memory Unit: 16x8 Synchronous M9K RAM Read-First (Old-Data) Proof"
add wave -radix binary /tb_ram_recorder/clk /tb_ram_recorder/we
add wave -radix unsigned /tb_ram_recorder/r_addr
add wave -radix hex /tb_ram_recorder/din /tb_ram_recorder/dout
wave cursor add -time 6ns -name "Write 3C to addr 0"
wave cursor add -time 16ns -name "Readback dout=3C"
wave cursor add -time 26ns -name "Write A5 -> Read-First dout=3C!"
wave cursor add -time 36ns -name "Next Read dout=A5"
""",
        """# WF08 — `16 x 8` M9K Synchronous RAM Read-First Semantics (`ram16x8`)
- **Testbench / WLF:** `tb_ram_recorder.wlf` (Experiment 5 RAM Unit)
- **Screenshot:** `../screenshots/WF08_ram16x8_read_first.png`
- **Verification Proof:** Proves Cyclone IV E M9K read-during-write *old-data* behavior: `0x3C` is written at `5 ns` and read at `15 ns`; when `0xA5` overwrites `addr=0` at `25 ns` (`we=1`), `dout` outputs the **old data `0x3C`** (`26 ns`), and outputs the **new data `0xA5`** on the next clock (`36 ns`).
""",
    ),
    (
        "WF09_ex5_recorder_play_loop",
        "tb_lab3_ex5.wlf",
        True,
        "50ns 2450ns",
        """
add wave -divider "WF09 - Exp 5 DE2-115 RAM Pattern Recorder: Record (3C, A5, 81) & Looping Playback"
add wave -radix binary /tb_lab3_ex5/CLOCK_50 /tb_lab3_ex5/dut/rst_n /tb_lab3_ex5/SW(17) /tb_lab3_ex5/dut/store /tb_lab3_ex5/dut/we /tb_lab3_ex5/dut/tick
add wave -radix unsigned /tb_lab3_ex5/dut/st /tb_lab3_ex5/dut/addr /tb_lab3_ex5/dut/len
add wave -radix hex /tb_lab3_ex5/SW(7:0) /tb_lab3_ex5/dut/q /tb_lab3_ex5/LEDR(7:0)
add wave -radix binary /tb_lab3_ex5/LEDG(2:0)
wave cursor add -time 160ns -name "WRITE #1: 3C (st=1, we=1)"
wave cursor add -time 730ns -name "3 Words Stored (len=3)"
wave cursor add -time 1150ns -name "PLAY addr=1 -> q=A5"
wave cursor add -time 1470ns -name "PLAY addr=2 -> q=81"
wave cursor add -time 1720ns -name "PLAY Wrap addr=0 -> q=3C"
""",
        """# WF09 — RAM Pattern Recorder & Player System (`lab3_ex5`)
- **Testbench / WLF:** `tb_lab3_ex5.wlf` (Experiment 5 Board Top-Level, `50–2450 ns`)
- **Screenshot:** `../screenshots/WF09_ex5_recorder_play_loop.png`
- **Verification Proof:** Reproduces Manual Figure 13: three `store` pulses enter 1-clock `WRITE` (`st=1, we=1`, first at `150–170 ns`, cursor `160 ns`) to record `3C, A5, 81` (`len=3` at `730 ns`); flipping `SW[17]=1` enters `PLAY` (`st=2`), cycling `addr = 0 -> 1 -> 2 -> 0` on `tick` and driving `3C -> A5 (1150 ns) -> 81 (1470 ns) -> 3C (wrap at 1720 ns)` onto `q` and `LEDR[7:0]`.
""",
    ),
    (
        "WF10_bonus_debounce_combo_lock",
        "tb_lab3_bonus.wlf",
        True,
        "100ns 7360ns",
        """
add wave -divider "WF10 - Bonus Extension: Switch Debouncer Bounce Rejection & 4-Digit Combination Lock"
add wave -radix binary /tb_lab3_bonus/CLOCK_50 /tb_lab3_bonus/SW(16) /tb_lab3_bonus/dut/sw_clean /tb_lab3_bonus/dut/sw_enter /tb_lab3_bonus/dut/key_enter /tb_lab3_bonus/SW(17)
add wave -radix hex /tb_lab3_bonus/SW(3:0)
add wave -radix unsigned /tb_lab3_bonus/dut/st /tb_lab3_bonus/dut/idx /tb_lab3_bonus/dut/tries
add wave -radix binary /tb_lab3_bonus/LEDG(8) /tb_lab3_bonus/LEDR(17)
wave cursor add -time 320ns -name "SW16 Bounce Ignored!"
wave cursor add -time 610ns -name "Stable SW16 -> sw_enter=1"
wave cursor add -time 1980ns -name "Code 2082 -> Unlocked=1"
wave cursor add -time 4460ns -name "New Code 5A3C -> Unlocked=1"
wave cursor add -time 7100ns -name "3 Wrong Codes -> Alarm=1"
""",
        """# WF10 — Bonus Extension: Switch Debouncer & Programmable 4-Digit Combination Lock (`lab3_bonus_lock`)
- **Testbench / WLF:** `tb_lab3_bonus.wlf` (Section III Bonus Extension, `100–7360 ns`)
- **Screenshot:** `../screenshots/WF10_bonus_debounce_combo_lock.png`
- **Verification Proof:** Rapid `SW[16]` contact chatter (`320 ns`) is completely filtered out by `sw_debounce`, whereas a stable assertion generates a single `sw_enter` pulse (`610 ns`); entering `2-0-8-2` unlocks `LEDG[8]=1` (`1950 ns`, cursor `1980 ns`); `SW[17]=1` reprograms the code RAM to `5-A-3-C` (`2070–2770 ns`, verified by unlocking at `4430 ns`, cursor `4460 ns`); and three wrong attempts lock the FSM in `ST_ALARM` with `LEDR[17]=1` (`7030 ns`, cursor `7100 ns`).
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
