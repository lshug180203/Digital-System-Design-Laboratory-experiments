#!/usr/bin/env python3
"""Generate clean engineering diagrams for the Lab 2 Laboratory Report:
1. fig_design_flow.png          - End-to-end RTL-to-QuestaSim-to-Quartus-DE2-115 flow
2. fig_module_hierarchy.png     - Complete Lab 2 (Exp 1-6 + Bonus) module hierarchy
3. fig_datapath_block_diagram.png - 4-Bit ALU (Exp 2) & Single-Clock Cascaded MM:SS Stopwatch (Exp 4/6)
4. fig_fsm_diagram.png          - Storage Elements (Exp 3), Knight Rider & Fibonacci LFSR (Exp 5), Bonus Countdown
5. fig_resource_utilization.png - Real measured Quartus Prime 24.1 Post-Fit LEs/Registers & TimeQuest Fmax
Note: All simulation waveforms (WF01-WF10) are genuine QuestaSim 2024.3 GUI screenshots."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.join(os.path.dirname(__file__), "figures")
os.makedirs(OUT, exist_ok=True)


def box(ax, x, y, w, h, text, fc="#E8F0FE", ec="#1A4B8C", tc="#111111", fs=8.5, bold=True, lw=1.4):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                       facecolor=fc, edgecolor=ec, linewidth=lw)
    ax.add_patch(p)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fs, fontweight="bold" if bold else "normal", color=tc)


def arrow(ax, x1, y1, x2, y2, color="#222222", lw=1.2, rad=0.0, label=None, lx=0, ly=0, lfs=7.5):
    a = FancyArrowPatch((x1, y1), (x2, y2),
                        connectionstyle=f"arc3,rad={rad}",
                        arrowstyle="-|>,head_length=5,head_width=3",
                        color=color, linewidth=lw)
    ax.add_patch(a)
    if label:
        ax.text((x1 + x2) / 2 + lx, (y1 + y2) / 2 + ly, label,
                ha="center", va="center", fontsize=lfs, color=color,
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))


def make_flow_diagram():
    fig, ax = plt.subplots(figsize=(13.0, 4.3), dpi=220)
    ax.set_xlim(0, 13.0)
    ax.set_ylim(0, 4.3)
    ax.axis("off")
    ax.text(6.5, 4.0, "Lab 2 End-to-End Verification, Mixed-HDL Simulation & DE2-115 FPGA Flow",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color="#0F2C59")

    steps = [
        ("1. RTL Design\n(Rules R1-R8)", "12 Verilog + 1 VHDL\nSTUDENT_ID=2082\nSingle CLOCK_50", "#D9E8FB", "#1565C0"),
        ("2. Strict Static\nLint Audit", "vcom -2008 (0/0)\nvlog -lint (0/0)\niverilog -Wall (0/0)", "#E2F0D9", "#2E7D32"),
        ("3. Exhaustive &\nUnit Testing", "16/16 hex7seg\n2,048/2,048 ALU4\n255/255 LFSR8", "#FFF3CD", "#B07A00"),
        ("4. Mixed Verilog\n+ VHDL Co-Sim", "QuestaSim 2024.3\n13/13 TBs PASS\n5/5 Bugs Caught", "#FFE0B2", "#E65100"),
        ("5. QuestaSim\nGUI Waveforms", "10 Genuine PNGs\nWF01..WF10\nLabeled Cursors", "#F3E5F5", "#6A1B9A"),
        ("6. Quartus 24.1\nDE2-115 .sof", "EP4CE115F29C7\n7/7 Tops PASS\n153.9-191.1 MHz", "#FCE4EC", "#AD1457"),
    ]
    x = 0.25
    for idx, (title, detail, fc, ec) in enumerate(steps):
        box(ax, x, 1.5, 1.88, 1.85, f"{title}\n\n{detail}", fc=fc, ec=ec, fs=8.0)
        if idx < len(steps) - 1:
            arrow(ax, x + 1.88, 2.42, x + 2.13, 2.42, color="#333333", lw=1.6)
        x += 2.13

    box(ax, 0.25, 0.25, 12.5, 0.85,
        "Physical DE2-115 Hardware Test Status: JTAG probe (jtagconfig) returned 'No JTAG hardware available' -> NOT PERFORMED.\n"
        "All 7 verified bitstreams (quartus/bitstreams/lab2_ex1.sof .. lab2_bonus_countdown.sof, 106/106 CSV pins) are ready for JTAG download.",
        fc="#FFF8E1", ec="#F57F17", fs=8.2)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "fig_design_flow.png"), dpi=220)
    plt.close()


def make_hierarchy_diagram():
    fig, ax = plt.subplots(figsize=(13.2, 6.4), dpi=220)
    ax.set_xlim(0, 13.2)
    ax.set_ylim(0, 6.4)
    ax.axis("off")
    ax.text(6.6, 6.08, "Unified Quartus Project (lab2_de2_115.qpf) & Reusable Module Hierarchy",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color="#0F2C59")

    box(ax, 0.4, 4.9, 12.4, 0.78,
        "Unified DE2-115 Quartus Project: quartus/lab2_de2_115.qpf (EP4CE115F29C7, CLOCK_50 = 50 MHz, 106 Verified CSV Pins)",
        fc="#D9E8FB", ec="#1565C0", fs=9.0)

    tops = [
        (0.3,  "lab2_ex1.v\n8x hex7seg\nID=2082 + Blank", "#E2F0D9", "#2E7D32"),
        (2.1,  "lab2_ex2.v\nalu4 (8 ops)\n+ 4x hex7seg", "#FFF3CD", "#B07A00"),
        (3.9,  "lab2_ex3.v\nd_latch, dff_*\nreg_en #(8)", "#FFE0B2", "#E65100"),
        (5.7,  "lab2_ex4.v\n2x tick_gen\n4x bcd_counter", "#E0F7FA", "#00695C"),
        (7.5,  "lab2_ex5.v\n4x tick_gen\nknight_rider+lfsr8", "#F3E5F5", "#6A1B9A"),
        (9.3,  "lab2_ex6.v\nVerilog Top +\n4x VHDL BCD", "#FCE4EC", "#AD1457"),
        (11.1, "lab2_bonus.v\n4x bcd_down\n+ pwm8 + Alarm", "#FFCDD2", "#B71C1C"),
    ]
    for x, txt, fc, ec in tops:
        box(ax, x, 3.25, 1.72, 1.1, txt, fc=fc, ec=ec, fs=7.5)
        arrow(ax, x + 0.86, 4.9, x + 0.86, 4.35)

    box(ax, 0.3, 1.55, 3.9, 1.05,
        "Shared Display & Clock-Enable Core (src/)\n- hex7seg.v (Active-low 0..F, 0 latches)\n- tick_gen.v #(N) (1-clk pulse on CLOCK_50)",
        fc="#E8F5E9", ec="#1B5E20", fs=8.0)
    box(ax, 4.55, 1.55, 4.1, 1.05,
        "Datapath & Storage Primitives (src/)\n- alu4.v (ADD/SUB/Logic/Shift + N,V,C,Z)\n- d_latch.v, dff_async.v, dff_sync.v, reg_en.v",
        fc="#FFF8E1", ec="#E65100", fs=8.0)
    box(ax, 8.95, 1.55, 3.95, 1.05,
        "Counters, Shift/LFSR, VHDL & Bonus (src/)\n- bcd_counter.v / bcd_counter_vhd.vhd\n- knight_rider.v, lfsr8.v, bcd_down_counter.v, pwm8.v",
        fc="#F3E5F5", ec="#4A148C", fs=7.8)

    box(ax, 0.3, 0.25, 12.6, 0.9,
        "Verification Layer (tb/): 13 Self-Checking Testbenches (tb_hex7seg, tb_alu4 [2,048 vecs], tb_storage, tb_tick_bcd, tb_shift_lfsr,\n"
        "tb_bcd_counter_vhd [VHDL-2008], tb_lab2_ex1..ex6, tb_lab2_bonus) -> 13/13 PASS in QuestaSim 2024.3 & 11/11 PASS in Icarus 12.0.",
        fc="#F5F7FA", ec="#37474F", fs=8.1)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "fig_module_hierarchy.png"), dpi=220)
    plt.close()


def make_datapath_diagram():
    fig, ax = plt.subplots(figsize=(13.4, 6.4), dpi=220)
    ax.set_xlim(0, 13.4)
    ax.set_ylim(0, 6.4)
    ax.axis("off")
    ax.text(6.7, 6.1, "Combinational ALU Datapath (Exp 2) & Single-Clock Cascaded MM:SS Stopwatch (Exp 4 & Exp 6)",
            ha="center", va="center", fontsize=12.0, fontweight="bold", color="#0F2C59")

    # Top half: 4-Bit ALU Datapath
    box(ax, 0.3, 3.55, 12.8, 2.2, "", fc="#F9FBFD", ec="#90A4AE", lw=1.0)
    ax.text(0.5, 5.52, "A. Experiment 2 — 4-Bit 8-Operation ALU with Processor Status Flags (alu4.v -> lab2_ex2.v)",
            ha="left", va="center", fontsize=9.5, fontweight="bold", color="#1565C0")
    box(ax, 0.6, 4.1, 1.7, 1.05, "Inputs (SW)\nA = SW[3:0]\nB = SW[7:4]\nop = SW[10:8]", fc="#D9E8FB", ec="#1565C0", fs=7.8)
    box(ax, 2.8, 3.85, 3.0, 1.45, "5-Bit Arithmetic Core\nADD: {0,A} + {0,B}\nSUB: {0,A} + {0,~B} + 1\nC = t[4] (SUB: 1=no borrow)\nV = Sign Overflow Logic", fc="#FCE4EC", ec="#AD1457", fs=7.6)
    box(ax, 6.2, 3.85, 2.5, 1.45, "Logic & Shift Units\nAND, OR, XOR, NOT ~A\nSHL: {A[2:0],0}, C=A[3]\nSHR: {0,A[3:1]}, C=A[0]", fc="#E2F0D9", ec="#2E7D32", fs=7.6)
    box(ax, 9.1, 4.05, 1.65, 1.1, "8:1 Result Mux\n& Zero/Neg\nZ = (Y==0)\nN = Y[3]", fc="#FFF3CD", ec="#B07A00", fs=7.8)
    box(ax, 11.15, 4.05, 1.7, 1.1, "DE2-115 Outputs\nHEX6,4,2 = A,B,op\nHEX0 = Y[3:0]\nLEDG[3:0]={N,V,C,Z}", fc="#E0F7FA", ec="#00695C", fs=7.5)
    arrow(ax, 2.3, 4.62, 2.8, 4.62)
    arrow(ax, 5.8, 4.62, 6.2, 4.62)
    arrow(ax, 8.7, 4.62, 9.1, 4.62)
    arrow(ax, 10.75, 4.62, 11.15, 4.62)

    # Bottom half: Single-Clock Cascaded Stopwatch (Exp 4 Verilog / Exp 6 VHDL)
    box(ax, 0.3, 0.3, 12.8, 2.95, "", fc="#F9FBFD", ec="#90A4AE", lw=1.0)
    ax.text(0.5, 3.0, "B. Experiments 4 & 6 — Single-Clock Enable (tick_gen) + 4x Cascaded BCD Counters (Verilog & VHDL)",
            ha="left", va="center", fontsize=9.5, fontweight="bold", color="#2E7D32")
    box(ax, 0.55, 1.35, 2.15, 1.3, "tick_gen #(50M / 500k)\nCLOCK_50 (50 MHz)\nSW[17]: 1 Hz / 100 Hz\n1-Clk Pulse: tick", fc="#FFE0B2", ec="#E65100", fs=7.6)
    stages = [
        (3.2,  "sec_ones\nMAX = 9\nen = tick & run\nco0 = en&(q==9)", "s0 -> HEX0"),
        (5.65, "sec_tens\nMAX = 5\nen = co0\nco1 = en&(q==5)", "s1 -> HEX1"),
        (8.1,  "min_ones\nMAX = 9\nen = co1\nco2 = en&(q==9)", "m0 -> HEX2"),
        (10.55,"min_tens\nMAX = 5\nen = co2\nco3 = en&(q==5)", "m1 -> HEX3"),
    ]
    arrow(ax, 2.7, 2.0, 3.2, 2.0, label="tick&run", ly=0.22, color="#B71C1C")
    for idx, (sx, stxt, htxt) in enumerate(stages):
        box(ax, sx, 1.35, 1.95, 1.3, stxt, fc="#D9E8FB", ec="#1565C0", fs=7.5)
        box(ax, sx + 0.2, 0.45, 1.55, 0.55, htxt, fc="#E2F0D9", ec="#2E7D32", fs=7.5)
        arrow(ax, sx + 0.97, 1.35, sx + 0.97, 1.0)
        if idx < 3:
            arrow(ax, sx + 1.95, 2.0, stages[idx + 1][0], 2.0, label=f"co{idx}", ly=0.22, color="#B71C1C")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "fig_datapath_block_diagram.png"), dpi=220)
    plt.close()


def make_fsm_diagram():
    fig, ax = plt.subplots(figsize=(13.2, 6.2), dpi=220)
    ax.set_xlim(0, 13.2)
    ax.set_ylim(0, 6.2)
    ax.axis("off")
    ax.text(6.6, 5.9, "Sequential Storage, Knight Rider Bounce FSM, 8-Bit Fibonacci LFSR & Bonus Countdown",
            ha="center", va="center", fontsize=12.0, fontweight="bold", color="#0F2C59")

    # Left: Knight Rider State/Direction Datapath FSM
    box(ax, 0.3, 3.2, 6.1, 2.35, "", fc="#F9FBFD", ec="#90A4AE", lw=1.0)
    ax.text(0.5, 5.32, "A. Knight Rider 18-LED Bidirectional Bouncing Shift FSM (Exp 5)",
            ha="left", va="center", fontsize=9.2, fontweight="bold", color="#6A1B9A")
    box(ax, 0.6, 3.65, 2.4, 1.3, "dir = 1 (Shift Left)\nq[N-1]==0: q <= {q[N-2:0], 0}\nq[N-1]==1: dir <= 0,\n           q <= {0, q[N-1:1]}", fc="#F3E5F5", ec="#6A1B9A", fs=7.5)
    box(ax, 3.7, 3.65, 2.4, 1.3, "dir = 0 (Shift Right)\nq[0]==0: q <= {0, q[N-1:1]}\nq[0]==1: dir <= 1,\n         q <= {q[N-2:0], 0}", fc="#EDE7F6", ec="#4527A0", fs=7.5)
    arrow(ax, 3.0, 4.55, 3.7, 4.55, rad=0.2, label="q[17]==1", ly=0.22, color="#6A1B9A")
    arrow(ax, 3.7, 4.0, 3.0, 4.0, rad=0.2, label="q[0]==1", ly=-0.25, color="#4527A0")

    # Right: 8-Bit Fibonacci LFSR
    box(ax, 6.7, 3.2, 6.2, 2.35, "", fc="#F9FBFD", ec="#90A4AE", lw=1.0)
    ax.text(6.9, 5.32, "B. 8-Bit Maximal-Length Fibonacci LFSR: x^8 + x^6 + x^5 + x^4 + 1 (255 States)",
            ha="left", va="center", fontsize=9.0, fontweight="bold", color="#AD1457")
    for idx in range(8):
        bit_num = 7 - idx
        tap = bit_num in (7, 5, 4, 3)
        box(ax, 6.95 + idx * 0.72, 4.15, 0.62, 0.72, f"q[{bit_num}]",
            fc="#FCE4EC" if tap else "#E8F0FE", ec="#AD1457" if tap else "#1565C0", fs=8.0)
    box(ax, 7.2, 3.38, 5.3, 0.55,
        "Feedback fb = q[7] ^ q[5] ^ q[4] ^ q[3] -> shifts into q[0]; Zero-seed guard: 0x00 -> 0x01",
        fc="#FFF3CD", ec="#B07A00", fs=7.8)

    # Bottom: Exp 3 Storage + Bonus Countdown Alarm FSM
    box(ax, 0.3, 0.3, 6.1, 2.6, "", fc="#F9FBFD", ec="#90A4AE", lw=1.0)
    ax.text(0.5, 2.68, "C. Storage Elements Comparison (Exp 3: Manual KEY[0] Clock)",
            ha="left", va="center", fontsize=9.2, fontweight="bold", color="#E65100")
    box(ax, 0.55, 0.55, 2.7, 1.85, "d_latch (Level-Sensitive)\nalways @(*) if (g) q = d;\n- Transparent while SW[1]=1\n- Quartus Warning (10240)\n  (Intentional LUT Latch)", fc="#FFE0B2", ec="#E65100", fs=7.6)
    box(ax, 3.45, 0.55, 2.75, 1.85, "Edge-Triggered FFs & Reg\n- dff_async: negedge rst_n\n- dff_sync:  posedge clk only\n- reg_en #(8): native LE\n  clock-enable mux (no gating)", fc="#E2F0D9", ec="#2E7D32", fs=7.6)

    box(ax, 6.7, 0.3, 6.2, 2.6, "", fc="#F9FBFD", ec="#90A4AE", lw=1.0)
    ax.text(6.9, 2.68, "D. Bonus Extension: MM:SS Countdown Alarm & 8-Bit PWM Dimmer",
            ha="left", va="center", fontsize=9.2, fontweight="bold", color="#B71C1C")
    box(ax, 6.95, 0.55, 5.7, 1.85,
        "IDLE (armed=0) --[KEY1 load != 00:00]--> ARMED/COUNTDOWN (bo = en & q==0)\n"
        "ARMED --[00:01 -> 00:00 on step_en]--> ALARM LATCHED (flash 2 Hz x pwm8)\n"
        "8-Bit PWM Dimmer (pwm8.v): 256-step free-running CLOCK_50 counter (195.3 kHz PWM)",
        fc="#FFCDD2", ec="#B71C1C", fs=7.8)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "fig_fsm_diagram.png"), dpi=220)
    plt.close()


def make_resource_chart():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.6), dpi=220)

    tops = ["Ex1\n7-Seg", "Ex2\nALU4", "Ex3\nStorage", "Ex4\nStopw(V)", "Ex5\nKR+LFSR", "Ex6\nStopw(VHD)", "Bonus\nCdn+PWM"]
    les  = [56, 64, 17, 141, 218, 141, 231]
    regs = [0,  0,  10, 62,  108, 61,  80]

    x = np.arange(len(tops))
    w = 0.36
    b1 = ax1.bar(x - w / 2, les,  w, label="Total Logic Elements (LEs)", color="#42A5F5", edgecolor="#1565C0")
    b2 = ax1.bar(x + w / 2, regs, w, label="Dedicated Logic Registers",  color="#66BB6A", edgecolor="#2E7D32")
    ax1.set_xticks(x)
    ax1.set_xticklabels(tops, fontsize=8)
    ax1.set_ylabel("Count (Quartus Prime 24.1 Post-Fit)", fontsize=9)
    ax1.set_title("DE2-115 (EP4CE115F29C7) Resource Utilization", fontsize=10.5, fontweight="bold")
    ax1.set_ylim(0, 270)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    ax1.legend(fontsize=8, loc="upper left")
    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, h + 4, f"{h}", ha="center", va="bottom", fontsize=7.5)

    clk_tops = ["Ex4\nStopwatch(V)", "Ex5\nKR + LFSR", "Ex6\nMixed(VHDL)", "Bonus\nCdn + PWM"]
    f85 = [191.06, 153.89, 168.10, 168.58]
    f0  = [209.91, 167.90, 183.89, 183.96]
    x2 = np.arange(len(clk_tops))
    b3 = ax2.bar(x2 - w / 2, f85, w, label="Slow 1200mV 85C Fmax", color="#AB47BC", edgecolor="#6A1B9A")
    b4 = ax2.bar(x2 + w / 2, f0,  w, label="Slow 1200mV 0C Fmax",  color="#FF7043", edgecolor="#D84315")
    ax2.axhline(50.0, color="#D32F2F", linestyle="--", linewidth=1.4, label="Target CLOCK_50 (50 MHz)")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(clk_tops, fontsize=8.2)
    ax2.set_ylabel("Fmax (MHz)", fontsize=9)
    ax2.set_title("TimeQuest STA Measured Fmax (CLOCK_50 Domain)", fontsize=10.5, fontweight="bold")
    ax2.set_ylim(0, 245)
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    ax2.legend(fontsize=8, loc="lower right")
    for bars in (b3, b4):
        for bar in bars:
            h = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2, h + 3, f"{h:.1f}", ha="center", va="bottom", fontsize=7.5, fontweight="bold")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "fig_resource_utilization.png"), dpi=220)
    plt.close()


if __name__ == "__main__":
    make_flow_diagram()
    make_hierarchy_diagram()
    make_datapath_diagram()
    make_fsm_diagram()
    make_resource_chart()
    print("Generated 5 Lab 2 architectural/resource diagrams in", OUT)
