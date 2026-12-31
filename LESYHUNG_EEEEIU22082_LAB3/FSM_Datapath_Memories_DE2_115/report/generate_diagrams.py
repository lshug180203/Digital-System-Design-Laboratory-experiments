#!/usr/bin/env python3
"""Generate clean engineering diagrams for the Lab 3 Laboratory Report:
1. fig_design_flow.png            - End-to-end RTL-to-QuestaSim-to-Quartus-DE2-115 flow
2. fig_module_hierarchy.png       - Complete Lab 3 (Exp 1-5 + Mixed VHDL + Bonus) module hierarchy
3. fig_datapath_block_diagram.png - Exp 1 key_pulse, Exp 3 Controller-Datapath, Exp 4 ROM Scroller & Exp 5 M9K RAM Recorder
4. fig_fsm_diagram.png            - Exp 2 Moore/Mealy 1011, Exp 3 6-State Traffic Light, Exp 5 Recorder & Bonus Combo Lock FSMs
5. fig_resource_utilization.png   - Real measured Quartus Prime 24.1 Post-Fit LEs/Registers/M9K & TimeQuest Fmax
Note: All simulation waveforms (WF01-WF10) are genuine QuestaSim 2024.3 GUI screenshots."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.join(os.path.dirname(__file__), "figures")
os.makedirs(OUT, exist_ok=True)


def box(ax, x, y, w, h, text, fc="#E8F0FE", ec="#1A4B8C", tc="#111111", fs=8.3, bold=True, lw=1.4):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                       facecolor=fc, edgecolor=ec, linewidth=lw)
    ax.add_patch(p)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fs, fontweight="bold" if bold else "normal", color=tc)


def arrow(ax, x1, y1, x2, y2, color="#222222", lw=1.2, rad=0.0, label=None, lx=0, ly=0, lfs=7.2):
    a = FancyArrowPatch((x1, y1), (x2, y2),
                        connectionstyle=f"arc3,rad={rad}",
                        arrowstyle="-|>,head_length=5,head_width=3",
                        color=color, linewidth=lw)
    ax.add_patch(a)
    if label:
        ax.text((x1 + x2) / 2 + lx, (y1 + y2) / 2 + ly, label,
                ha="center", va="center", fontsize=lfs, color=color,
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.88))


def make_flow_diagram():
    fig, ax = plt.subplots(figsize=(13.0, 4.3), dpi=220)
    ax.set_xlim(0, 13.0)
    ax.set_ylim(0, 4.3)
    ax.axis("off")
    ax.text(6.5, 4.0, "Lab 3 End-to-End Verification, Mixed-HDL Simulation & DE2-115 FPGA Flow",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color="#0F2C59")

    steps = [
        ("1. FSM & Memory\nRTL (R1-R8)", "13 Verilog + 1 VHDL\nID=00022082 / 2082\nSingle CLOCK_50", "#D9E8FB", "#1565C0"),
        ("2. Strict Static\nLint Audit", "vcom -2008 (0/0)\nvlog -lint (0/0)\niverilog -Wall (0/0)", "#E2F0D9", "#2E7D32"),
        ("3. Unit & Random\nVerification", "256-bit 1011 stream\n22-tick TL safety\nM9K read-first proof", "#FFF3CD", "#B07A00"),
        ("4. Mixed Verilog\n+ VHDL Co-Sim", "QuestaSim 2024.3\n13/13 TBs PASS\n5/5 Bugs Caught", "#FFE0B2", "#E65100"),
        ("5. QuestaSim\nGUI Waveforms", "10 Genuine PNGs\nWF01..WF10\nLabeled Cursors", "#F3E5F5", "#6A1B9A"),
        ("6. Quartus 24.1\nDE2-115 .sof", "EP4CE115F29C7\n7/7 Tops PASS\n112.7-214.4 MHz", "#FCE4EC", "#AD1457"),
    ]
    x = 0.25
    for idx, (title, detail, fc, ec) in enumerate(steps):
        box(ax, x, 1.5, 1.88, 1.85, f"{title}\n\n{detail}", fc=fc, ec=ec, fs=8.0)
        if idx < len(steps) - 1:
            arrow(ax, x + 1.88, 2.42, x + 2.13, 2.42, color="#333333", lw=1.6)
        x += 2.13

    box(ax, 0.25, 0.25, 12.5, 0.85,
        "Physical DE2-115 Hardware Test Status: JTAG probe (jtagconfig) returned 'No JTAG hardware available' -> NOT PERFORMED.\n"
        "All 7 verified bitstreams (quartus/bitstreams/lab3_ex1.sof .. lab3_bonus_lock.sof, 106/106 CSV pins, 128-bit M9K RAM) are ready for JTAG download.",
        fc="#FFF8E1", ec="#F57F17", fs=8.1)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "fig_design_flow.png"), dpi=220)
    plt.close()


def make_hierarchy_diagram():
    fig, ax = plt.subplots(figsize=(13.2, 6.4), dpi=220)
    ax.set_xlim(0, 13.2)
    ax.set_ylim(0, 6.4)
    ax.axis("off")
    ax.text(6.6, 6.08, "Unified Quartus Project (lab3_de2_115.qpf) & Reusable Module Hierarchy",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color="#0F2C59")

    box(ax, 0.4, 4.9, 12.4, 0.78,
        "Unified DE2-115 Quartus Project: quartus/lab3_de2_115.qpf (EP4CE115F29C7, CLOCK_50 = 50 MHz, 106 Verified CSV Pins)",
        fc="#D9E8FB", ec="#1565C0", fs=9.0)

    tops = [
        (0.3,  "lab3_ex1.v\n2x key_pulse\nPress vs Level", "#E2F0D9", "#2E7D32"),
        (2.1,  "lab3_ex2.v\nseq1011_moore\n+ seq1011_mealy", "#FFF3CD", "#B07A00"),
        (3.9,  "lab3_ex2_vhd\nVerilog Top +\nVHDL Moore FSM", "#FFE0B2", "#E65100"),
        (5.7,  "lab3_ex3.v\ntl_fsm + tl_timer\n+ 2x tick_gen", "#E0F7FA", "#00695C"),
        (7.5,  "lab3_ex4.v\nmsg_rom (32x7)\n+ scroller (56b)", "#F3E5F5", "#6A1B9A"),
        (9.3,  "lab3_ex5.v\nrecorder FSM +\nram16x8 (M9K)", "#FCE4EC", "#AD1457"),
        (11.1, "lab3_bonus.v\nsw_debounce +\ncombo_lock 2082", "#FFCDD2", "#B71C1C"),
    ]
    for x, txt, fc, ec in tops:
        box(ax, x, 3.25, 1.72, 1.1, txt, fc=fc, ec=ec, fs=7.5)
        arrow(ax, x + 0.86, 4.9, x + 0.86, 4.35)

    box(ax, 0.3, 1.55, 3.9, 1.05,
        "Shared Input & Timing Core (src/)\n- hex7seg.v, tick_gen.v #(N)\n- key_pulse.v (2-FF sync + edge), sw_debounce.v",
        fc="#E8F5E9", ec="#1B5E20", fs=7.8)
    box(ax, 4.55, 1.55, 4.1, 1.05,
        "FSM Controllers & Mixed VHDL (src/)\n- seq1011_moore.v, seq1011_mealy.v, _vhd.vhd\n- tl_fsm.v + tl_timer.v, combo_lock.v",
        fc="#FFF8E1", ec="#E65100", fs=7.8)
    box(ax, 8.95, 1.55, 3.95, 1.05,
        "Synchronous Memories & Datapaths (src/)\n- msg_rom.v (ID=00022082), scroller.v (LEN=28)\n- ram16x8.v (M9K 128b), recorder.v (REC/WR/PLAY)",
        fc="#F3E5F5", ec="#4A148C", fs=7.7)

    box(ax, 0.3, 0.25, 12.6, 0.9,
        "Verification Layer (tb/): 13 Self-Checking Testbenches (tb_key_pulse, tb_seq1011 [256-bit], tb_seq1011_moore_vhd [VHDL-2008],\n"
        "tb_tl_unit, tb_rom_scroller, tb_ram_recorder, tb_lab3_ex1..ex5, tb_lab3_ex2_vhd, tb_lab3_bonus) -> 13/13 QuestaSim & 11/11 Icarus PASS.",
        fc="#F5F7FA", ec="#37474F", fs=8.0)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "fig_module_hierarchy.png"), dpi=220)
    plt.close()


def make_datapath_diagram():
    fig, ax = plt.subplots(figsize=(13.4, 6.8), dpi=220)
    ax.set_xlim(0, 13.4)
    ax.set_ylim(0, 6.8)
    ax.axis("off")
    ax.text(6.7, 6.5, "Lab 3 Core Architectures: Input Synchronizer, Controller-Datapath & Synchronous Memories",
            ha="center", va="center", fontsize=12.0, fontweight="bold", color="#0F2C59")

    # Top-Left: Exp 1 key_pulse
    box(ax, 0.3, 3.85, 6.2, 2.3, "", fc="#F9FBFD", ec="#90A4AE", lw=1.0)
    ax.text(0.5, 5.93, "A. Exp 1 — 2-FF Synchronizer & Falling-Edge Detector (key_pulse.v)",
            ha="left", va="center", fontsize=9.0, fontweight="bold", color="#1565C0")
    box(ax, 0.5, 4.45, 0.95, 0.9, "Async\nKEY[n]\n(Act-Low)", fc="#FFCDD2", ec="#B71C1C", fs=7.4)
    box(ax, 1.75, 4.45, 0.85, 0.9, "FF s1\n(Meta\nSync 1)", fc="#D9E8FB", ec="#1565C0", fs=7.4)
    box(ax, 2.9, 4.45, 0.85, 0.9, "FF s2\n(Clean\nSync 2)", fc="#D9E8FB", ec="#1565C0", fs=7.4)
    box(ax, 4.05, 4.45, 0.85, 0.9, "FF s3\n(Prev\nState)", fc="#E0F7FA", ec="#00695C", fs=7.4)
    box(ax, 5.2, 4.45, 1.12, 0.9, "Edge Gate\npulse=\ns3 & ~s2", fc="#E2F0D9", ec="#2E7D32", fs=7.4)
    arrow(ax, 1.45, 4.9, 1.75, 4.9)
    arrow(ax, 2.6, 4.9, 2.9, 4.9)
    arrow(ax, 3.75, 4.9, 4.05, 4.9)
    arrow(ax, 4.9, 4.9, 5.2, 4.9)
    ax.text(3.4, 4.08, "All 3 FFs clocked by CLOCK_50, async rst_n -> 1; pressed = ~s2 (never ~s1)",
            ha="center", va="center", fontsize=7.5, color="#37474F")

    # Top-Right: Exp 3 Controller + Datapath
    box(ax, 6.8, 3.85, 6.3, 2.3, "", fc="#F9FBFD", ec="#90A4AE", lw=1.0)
    ax.text(7.0, 5.93, "B. Exp 3 — Traffic-Light Controller FSM + Timer Datapath (lab3_ex3.v)",
            ha="left", va="center", fontsize=9.0, fontweight="bold", color="#E65100")
    box(ax, 7.05, 4.35, 2.25, 1.25, "Controller: tl_fsm\n6-State Moore FSM\nreq latch (KEY1 ped)\nOutputs: ns, ew, state", fc="#FFE0B2", ec="#E65100", fs=7.4)
    box(ax, 10.65, 4.35, 2.2, 1.25, "Datapath: tl_timer\n4-Bit Down Counter\nload > dec priority\nlast = (t == 4'd1)", fc="#FFF3CD", ec="#B07A00", fs=7.4)
    arrow(ax, 9.3, 5.22, 10.65, 5.22, label="load, load_val, dec", ly=0.22, color="#B71C1C", lfs=7.1)
    arrow(ax, 10.65, 4.65, 9.3, 4.65, label="t[3:0], last", ly=-0.22, color="#1565C0", lfs=7.1)
    ax.text(9.95, 4.05, "tick_gen (1 Hz / 10 Hz via SW[17]) advances both FSM and timer on CLOCK_50",
            ha="center", va="center", fontsize=7.4, color="#37474F")

    # Bottom-Left: Exp 4 ROM Scroller
    box(ax, 0.3, 0.35, 6.2, 3.15, "", fc="#F9FBFD", ec="#90A4AE", lw=1.0)
    ax.text(0.5, 3.25, "C. Exp 4 — Synchronous 32x7 ROM & 8-HEX Scroller (lab3_ex4.v)",
            ha="left", va="center", fontsize=9.0, fontweight="bold", color="#6A1B9A")
    box(ax, 0.55, 1.4, 1.45, 1.25, "Addr Counter\n0..27 (LEN=28)\nstep = tick&\n~SW[2]", fc="#D9E8FB", ec="#1565C0", fs=7.4)
    box(ax, 2.4, 1.4, 1.65, 1.25, "msg_rom (32x7)\nSync Read (1 clk)\nHELLO dSd LAb3 -\n00022082   ", fc="#F3E5F5", ec="#6A1B9A", fs=7.3)
    box(ax, 4.45, 1.4, 1.85, 1.25, "56-Bit Shift Reg\n8 x 7-bit active-low\n{sh[48:0], ch}\n-> HEX7..HEX0", fc="#E2F0D9", ec="#2E7D32", fs=7.4)
    arrow(ax, 2.0, 2.02, 2.4, 2.02, label="addr", ly=0.22)
    arrow(ax, 4.05, 2.02, 4.45, 2.02, label="ch[6:0]", ly=0.22)
    box(ax, 0.55, 0.55, 5.75, 0.58,
        "SW[1:0] selects 1 / 2 / 4 / 8 chars/s (4x tick_gen); LEDR[4:0] = addr; LEDG[0] = pause (SW[2])",
        fc="#FFF8E1", ec="#F57F17", fs=7.4)

    # Bottom-Right: Exp 5 M9K RAM Recorder & Player
    box(ax, 6.8, 0.35, 6.3, 3.15, "", fc="#F9FBFD", ec="#90A4AE", lw=1.0)
    ax.text(7.0, 3.25, "D. Exp 5 — 16x8 M9K Synchronous RAM Pattern Recorder (lab3_ex5.v)",
            ha="left", va="center", fontsize=9.0, fontweight="bold", color="#AD1457")
    box(ax, 7.05, 1.4, 2.05, 1.25, "recorder FSM\nREC / WRITE / PLAY\naddr[3:0], len[4:0]\nPriority clear (KEY0)", fc="#FCE4EC", ec="#AD1457", fs=7.3)
    box(ax, 9.65, 1.4, 1.6, 1.25, "ram16x8\n16 x 8 Single-Port\nM9K (128 bits)\nRead-First (Old)", fc="#E8EAF6", ec="#283593", fs=7.3)
    box(ax, 11.6, 1.4, 1.3, 1.25, "DE2-115 Out\nHEX1..0=q\nHEX4=addr\nHEX7..6=len", fc="#E0F7FA", ec="#00695C", fs=7.2)
    arrow(ax, 9.1, 2.02, 9.65, 2.02, label="we,addr", ly=0.22, color="#AD1457")
    arrow(ax, 11.25, 2.02, 11.6, 2.02, label="q", ly=0.22)
    box(ax, 7.05, 0.55, 5.85, 0.58,
        "SW[7:0] = din, SW[17] = mode (0=REC, 1=PLAY), KEY[1] = store; LEDR[7:0] = PLAY ? q : SW[7:0]",
        fc="#FFF8E1", ec="#F57F17", fs=7.3)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "fig_datapath_block_diagram.png"), dpi=220)
    plt.close()


def make_fsm_diagram():
    fig, ax = plt.subplots(figsize=(13.4, 6.8), dpi=220)
    ax.set_xlim(0, 13.4)
    ax.set_ylim(0, 6.8)
    ax.axis("off")
    ax.text(6.7, 6.5, "Finite State Machine Diagrams: Exp 2 (1011), Exp 3 (Traffic Light), Exp 5 (Recorder) & Bonus Lock",
            ha="center", va="center", fontsize=11.8, fontweight="bold", color="#0F2C59")

    # Top-Left: Exp 2 Moore & Mealy 1011
    box(ax, 0.3, 3.6, 6.25, 2.6, "", fc="#F9FBFD", ec="#90A4AE", lw=1.0)
    ax.text(0.5, 5.98, "A. Exp 2 — Overlapping '1011' Moore (5-State) vs. Mealy (4-State)",
            ha="left", va="center", fontsize=8.9, fontweight="bold", color="#1565C0")
    # Moore chain
    m_states = [("S0\nz=0", 0.55), ("S1\nz=0", 1.7), ("S2\nz=0", 2.85), ("S3\nz=0", 4.0), ("S4\nz=1", 5.15)]
    for idx, (lbl, sx) in enumerate(m_states):
        fc = "#C8E6C9" if idx == 4 else "#D9E8FB"
        ec = "#1B5E20" if idx == 4 else "#1565C0"
        box(ax, sx, 4.95, 0.85, 0.72, lbl, fc=fc, ec=ec, fs=7.6)
        if idx < 4:
            tr = ["1", "0", "1", "1"][idx]
            arrow(ax, sx + 0.85, 5.31, m_states[idx + 1][1], 5.31, label=tr, ly=0.18, color="#1565C0")
    arrow(ax, 5.57, 4.95, 2.12, 4.95, rad=-0.22, label="x=1 -> S1 (overlap)", ly=-0.12, color="#2E7D32", lfs=6.8)
    # Mealy summary box below
    box(ax, 0.5, 3.76, 5.85, 0.78,
        "Mealy (4 States: S0..S3): S0-1->S1-0->S2-1->S3; from S3 on x=1 -> S1 with z=1 (pre-edge!)\n"
        "Overlap arcs: Moore S4 (1->S1, 0->S2), S3 (0->S2) | Mealy S3 (1->S1/1, 0->S2/0)",
        fc="#FFF3CD", ec="#B07A00", fs=6.9)

    # Top-Right: Exp 3 Traffic-Light 6-State Moore FSM
    box(ax, 6.85, 3.6, 6.25, 2.6, "", fc="#F9FBFD", ec="#90A4AE", lw=1.0)
    ax.text(7.05, 5.98, "B. Exp 3 — 6-State Traffic-Light Moore FSM (22-Tick Cycle)",
            ha="left", va="center", fontsize=8.9, fontweight="bold", color="#E65100")
    tl_top = [("NS_G (0)\n8s | G/R", 7.1, "#C8E6C9", "#2E7D32"),
              ("NS_Y (1)\n2s | Y/R", 9.15, "#FFF9C4", "#F57F17"),
              ("ALL_R1 (2)\n1s | R/R", 11.2, "#FFCDD2", "#B71C1C")]
    tl_bot = [("ALL_R2 (5)\n1s | R/R", 7.1, "#FFCDD2", "#B71C1C"),
              ("EW_Y (4)\n2s | R/Y", 9.15, "#FFF9C4", "#F57F17"),
              ("EW_G (3)\n8s | R/G", 11.2, "#C8E6C9", "#2E7D32")]
    for lbl, sx, fc, ec in tl_top:
        box(ax, sx, 4.95, 1.55, 0.72, lbl, fc=fc, ec=ec, fs=7.3)
    for lbl, sx, fc, ec in tl_bot:
        box(ax, sx, 3.82, 1.55, 0.72, lbl, fc=fc, ec=ec, fs=7.3)
    arrow(ax, 8.65, 5.31, 9.15, 5.31, label="last", ly=0.18)
    arrow(ax, 10.7, 5.31, 11.2, 5.31, label="last", ly=0.18)
    arrow(ax, 11.97, 4.95, 11.97, 4.54, label="last", lx=0.28)
    arrow(ax, 11.2, 4.18, 10.7, 4.18, label="last", ly=-0.18)
    arrow(ax, 9.15, 4.18, 8.65, 4.18, label="last", ly=-0.18)
    arrow(ax, 7.87, 4.54, 7.87, 4.95, label="last", lx=-0.28)
    ax.text(9.95, 4.74, "ped & green & t>2: reload t<=2 (req=1, clr on Y)",
            ha="center", va="center", fontsize=7.0, color="#B71C1C", fontweight="bold")

    # Bottom-Left: Exp 5 Recorder 3-State FSM
    box(ax, 0.3, 0.35, 6.25, 2.95, "", fc="#F9FBFD", ec="#90A4AE", lw=1.0)
    ax.text(0.5, 3.05, "C. Exp 5 — RAM Recorder 3-State One-Hot FSM (recorder.v)",
            ha="left", va="center", fontsize=8.9, fontweight="bold", color="#AD1457")
    box(ax, 0.55, 1.25, 1.55, 0.95, "REC (0)\nwe=0\nWait store\nor mode=1", fc="#FCE4EC", ec="#AD1457", fs=7.3)
    box(ax, 2.65, 2.12, 1.55, 0.72, "WRITE (1)\nwe=1 (1 clk)\naddr++, len++", fc="#FFE0B2", ec="#E65100", fs=7.2)
    box(ax, 4.75, 1.25, 1.55, 0.95, "PLAY (2)\nwe=0\nLoop 0..len-1\non tick", fc="#E2F0D9", ec="#2E7D32", fs=7.3)
    arrow(ax, 2.1, 2.08, 2.65, 2.52, label="store & len<16", lx=-0.15, ly=0.22, color="#E65100", lfs=6.7)
    arrow(ax, 2.65, 2.25, 2.1, 1.88, label="1 clk", lx=0.12, ly=-0.16, color="#AD1457", lfs=6.7)
    arrow(ax, 2.1, 1.48, 4.75, 1.48, rad=-0.12, label="mode & len>0 (addr<=0)", ly=-0.20, color="#2E7D32", lfs=6.8)
    arrow(ax, 4.75, 1.78, 2.1, 1.78, rad=0.0, label="!mode (addr<=len)", ly=0.14, color="#1565C0", lfs=6.8)
    box(ax, 0.5, 0.48, 5.85, 0.54,
        "Priority Rule: clear (KEY[0]) from ANY state -> REC (addr=0, len=0, we=0; blocks empty PLAY)",
        fc="#FFF3CD", ec="#B07A00", fs=6.9)

    # Bottom-Right: Bonus 5-State Combination Lock FSM
    box(ax, 6.85, 0.35, 6.25, 2.95, "", fc="#F9FBFD", ec="#90A4AE", lw=1.0)
    ax.text(7.05, 3.05, "D. Bonus — 5-State Combination Lock FSM (combo_lock.v)",
            ha="left", va="center", fontsize=8.9, fontweight="bold", color="#B71C1C")
    box(ax, 7.0, 1.85, 1.25, 0.85, "ST_ENTRY\nWait enter\n(KEY1/SW16)", fc="#D9E8FB", ec="#1565C0", fs=7.0)
    box(ax, 8.65, 1.85, 1.25, 0.85, "ST_CHECK\nCmp vs\nstored_q", fc="#FFF3CD", ec="#B07A00", fs=7.0)
    box(ax, 10.35, 1.9, 1.1, 0.8, "ST_OPEN\nLEDG[8]=1", fc="#C8E6C9", ec="#2E7D32", fs=7.0)
    box(ax, 11.9, 1.9, 1.05, 0.8, "ST_PROG\nWrite RAM", fc="#F3E5F5", ec="#6A1B9A", fs=7.0)
    box(ax, 9.4, 0.55, 2.3, 0.78, "ST_ALARM (3 Strikes)\nLEDR[17]=1; rst_n only!", fc="#FFCDD2", ec="#B71C1C", fs=7.1)
    arrow(ax, 8.25, 2.40, 8.65, 2.40, label="enter", ly=0.18, lfs=6.6)
    arrow(ax, 8.65, 2.02, 8.25, 2.02, label="next/retry", ly=-0.18, lfs=6.4)
    arrow(ax, 9.9, 2.32, 10.35, 2.32, label="match", ly=0.18, color="#2E7D32", lfs=6.6)
    arrow(ax, 11.45, 2.32, 11.9, 2.32, label="SW17", ly=0.18, color="#6A1B9A", lfs=6.5)
    arrow(ax, 9.35, 1.85, 10.15, 1.33, label="tries==2 & bad", lx=-0.58, ly=-0.02, color="#B71C1C", lfs=6.6)
    ax.text(7.95, 0.92, "Default INIT_CODE\n= 16'h2082\n(EEEEIU22082)", ha="center", va="center",
            fontsize=7.2, fontweight="bold", color="#0F2C59")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "fig_fsm_diagram.png"), dpi=220)
    plt.close()


def make_resource_chart():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.8, 4.7), dpi=220)

    tops = ["Ex1\nSync/Edge", "Ex2\n1011(V)", "Ex2\n1011(VHD)", "Ex3\nTraffic", "Ex4\nROM Scr", "Ex5\nRAM Rec*", "Bonus\nLock+DB"]
    les  = [89, 53, 53, 135, 260, 121, 111]
    regs = [46, 28, 28, 61,  155, 44,  63]

    x = np.arange(len(tops))
    w = 0.36
    b1 = ax1.bar(x - w / 2, les,  w, label="Total Logic Elements (LEs)", color="#42A5F5", edgecolor="#1565C0")
    b2 = ax1.bar(x + w / 2, regs, w, label="Dedicated Logic Registers",  color="#66BB6A", edgecolor="#2E7D32")
    ax1.set_xticks(x)
    ax1.set_xticklabels(tops, fontsize=7.8)
    ax1.set_ylabel("Count (Quartus Prime 24.1 Post-Fit)", fontsize=9)
    ax1.set_title("DE2-115 (EP4CE115F29C7) Resource Utilization", fontsize=10.3, fontweight="bold")
    ax1.set_ylim(0, 305)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    ax1.legend(fontsize=8, loc="upper left")
    ax1.text(5.0, 162, "*+128b M9K", ha="center", va="bottom", fontsize=7.2, fontweight="bold", color="#AD1457")
    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, h + 4, f"{h}", ha="center", va="bottom", fontsize=7.4)

    f85 = [161.13, 112.68, 112.68, 169.75, 141.20, 126.36, 214.36]
    f0  = [176.62, 120.74, 120.74, 186.08, 151.15, 135.24, 236.02]
    b3 = ax2.bar(x - w / 2, f85, w, label="Slow 1200mV 85C Fmax", color="#AB47BC", edgecolor="#6A1B9A")
    b4 = ax2.bar(x + w / 2, f0,  w, label="Slow 1200mV 0C Fmax",  color="#FF7043", edgecolor="#D84315")
    ax2.axhline(50.0, color="#D32F2F", linestyle="--", linewidth=1.4, label="Target CLOCK_50 (50 MHz)")
    ax2.set_xticks(x)
    ax2.set_xticklabels(tops, fontsize=7.8)
    ax2.set_ylabel("Fmax (MHz)", fontsize=9)
    ax2.set_title("TimeQuest STA Measured Fmax (All 7 CLOCK_50 Tops)", fontsize=10.3, fontweight="bold")
    ax2.set_ylim(0, 275)
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    ax2.legend(fontsize=7.8, loc="upper left")
    for bars in (b3, b4):
        for bar in bars:
            h = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2, h + 3, f"{h:.0f}", ha="center", va="bottom", fontsize=7.1, fontweight="bold")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "fig_resource_utilization.png"), dpi=220)
    plt.close()


if __name__ == "__main__":
    make_flow_diagram()
    make_hierarchy_diagram()
    make_datapath_diagram()
    make_fsm_diagram()
    make_resource_chart()
    print("Generated 5 Lab 3 architectural/resource diagrams in", OUT)
