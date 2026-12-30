#!/usr/bin/env python3
"""Generate clean engineering diagrams for the Multicycle MIPS Laboratory Report
(architecture block diagrams, 13-state FSM diagram, module hierarchy, design flow,
and real measured Quartus 24.1 resource utilization chart).
Note: All simulation waveforms are genuine QuestaSim 2024.3 GUI screenshots, NOT plotted here."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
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


def make_datapath_diagram():
    fig, ax = plt.subplots(figsize=(13.5, 6.8), dpi=220)
    ax.set_xlim(0, 13.5)
    ax.set_ylim(0, 6.8)
    ax.axis("off")
    ax.text(6.75, 6.52, "Multicycle MIPS Microprocessor Datapath & PCEn Extension (Baseline + Lab 12 BNE)",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color="#0F2C59")

    # PC & Fetch
    box(ax, 0.3, 3.6, 0.9, 1.0, "PC\n(flopenr)\nPCEn", fc="#FFF3CD", ec="#B07A00")
    box(ax, 1.55, 3.55, 0.75, 1.1, "IorD\nmux2", fc="#E2F0D9", ec="#2E7D32")
    box(ax, 2.65, 3.3, 1.4, 1.6, "Unified\nMemory\n(mem.v)\n64 x 32", fc="#D9E8FB", ec="#1565C0")
    box(ax, 4.4, 4.35, 1.05, 0.9, "IR\n(flopenr)\nIRWrite", fc="#FFF3CD", ec="#B07A00")
    box(ax, 4.4, 2.85, 1.05, 0.85, "Data\n(flopr)\nMDR", fc="#FFF3CD", ec="#B07A00")

    # RegFile & SignExt
    box(ax, 5.85, 3.85, 0.7, 0.8, "RegDst\nmux2", fc="#E2F0D9", ec="#2E7D32", fs=7.5)
    box(ax, 5.85, 2.75, 0.7, 0.8, "MemtoReg\nmux2", fc="#E2F0D9", ec="#2E7D32", fs=7.0)
    box(ax, 6.9, 3.1, 1.35, 1.65, "Register\nFile\n32 x 32\n($0 = 0)", fc="#D9E8FB", ec="#1565C0")
    box(ax, 6.9, 1.65, 1.35, 0.75, "SignExt\n16 -> 32", fc="#F3E5F5", ec="#6A1B9A")
    box(ax, 8.6, 1.65, 0.8, 0.75, "SL2\n<< 2", fc="#F3E5F5", ec="#6A1B9A")

    # A, B, SrcA, SrcB, ALU, ALUOut
    box(ax, 8.6, 4.1, 0.75, 0.75, "A\n(flopr)", fc="#FFF3CD", ec="#B07A00")
    box(ax, 8.6, 3.0, 0.75, 0.75, "B / WD\n(flopr)", fc="#FFF3CD", ec="#B07A00")
    box(ax, 9.75, 4.15, 0.78, 0.85, "ALUSrcA\nmux2", fc="#E2F0D9", ec="#2E7D32", fs=7.5)
    box(ax, 9.75, 2.55, 0.78, 1.25, "ALUSrcB\nmux4\n(B, 4,\nImm, <<2)", fc="#E2F0D9", ec="#2E7D32", fs=7.0)
    box(ax, 10.9, 3.15, 1.05, 1.55, "32-bit\nALU\n(ovf-safe\nSLT)", fc="#FCE4EC", ec="#AD1457")
    box(ax, 12.25, 3.45, 0.95, 0.95, "ALUOut\n(flopr)", fc="#FFF3CD", ec="#B07A00")

    # PCSrc & Controller + Lab 12 BNE block
    box(ax, 10.9, 5.3, 1.45, 0.85, "PCSrc mux3\n00: ALUResult\n01: ALUOut\n10: PCJump", fc="#E2F0D9", ec="#2E7D32", fs=7.2)
    box(ax, 2.2, 0.35, 4.5, 1.0, "13-State Moore Controller (maindec + aludec)\nS0..S11 Baseline + S12 BNEEX (Lab 12)", fc="#FFE0B2", ec="#E65100", fs=8.5)
    box(ax, 7.2, 0.35, 5.7, 1.0, "Lab 12 PC-Enable Gate (controller.v / mips_dbg.v)\nPCEn = PCWrite | (Branch & Zero) | (BNE & ~Zero)", fc="#FFCDD2", ec="#B71C1C", fs=8.5)

    # Key connections
    arrow(ax, 1.2, 4.1, 1.55, 4.1)
    arrow(ax, 2.3, 4.1, 2.65, 4.1, label="Adr", ly=0.2)
    arrow(ax, 4.05, 4.5, 4.4, 4.75, label="RD", ly=0.18)
    arrow(ax, 4.05, 3.6, 4.4, 3.25)
    arrow(ax, 5.45, 4.8, 6.9, 4.45, label="rs,rt", ly=0.18)
    arrow(ax, 5.45, 4.5, 5.85, 4.25)
    arrow(ax, 6.55, 4.25, 6.9, 4.15)
    arrow(ax, 5.45, 3.2, 5.85, 3.15)
    arrow(ax, 6.55, 3.15, 6.9, 3.45)
    arrow(ax, 5.45, 4.4, 6.9, 2.05, rad=0.28, label="imm[15:0]", lx=-0.22, ly=-0.65)
    arrow(ax, 8.25, 2.02, 8.6, 2.02)
    arrow(ax, 8.25, 4.45, 8.6, 4.45)
    arrow(ax, 8.25, 3.38, 8.6, 3.38)
    arrow(ax, 9.35, 4.48, 9.75, 4.48)
    arrow(ax, 9.35, 3.38, 9.75, 3.38)
    arrow(ax, 9.4, 2.02, 9.75, 2.75)
    arrow(ax, 10.53, 4.45, 10.9, 4.25)
    arrow(ax, 10.53, 3.25, 10.9, 3.55)
    arrow(ax, 11.95, 3.92, 12.25, 3.92)
    arrow(ax, 11.45, 4.7, 11.45, 5.3, label="ALUResult", lx=-0.55)
    arrow(ax, 12.72, 4.4, 12.1, 5.3, rad=-0.15, label="ALUOut", lx=0.35)
    arrow(ax, 10.9, 5.72, 0.75, 4.6, rad=0.14, color="#1565C0", label="PCNext", ly=0.18)
    arrow(ax, 11.42, 3.15, 10.3, 1.35, rad=-0.12, color="#B71C1C", label="Zero", lx=0.25)
    arrow(ax, 6.7, 0.85, 7.2, 0.85, color="#E65100", label="PCWr,Br,BNE", ly=0.22)
    arrow(ax, 7.2, 0.25, 0.75, 3.6, rad=-0.30, color="#B71C1C", label="PCEn", lx=-1.3, ly=-0.2)
    arrow(ax, 4.9, 4.35, 3.9, 1.35, rad=0.22, color="#E65100", label="op, funct", lx=-0.55)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "fig_datapath_block_diagram.png"), dpi=220)
    plt.close()


def make_fsm_diagram():
    fig, ax = plt.subplots(figsize=(13.0, 7.2), dpi=220)
    ax.set_xlim(0, 13.0)
    ax.set_ylim(0, 7.2)
    ax.axis("off")
    ax.text(6.5, 6.9, "Extended 13-State Moore Controller FSM (S0..S11 Baseline + S12 BNEEX Extension)",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color="#0F2C59")

    pos = {
        "S0": (1.0, 5.4, "S0: FETCH\nIR<-Mem[PC]\nPC<-PC+4", "#D9E8FB", "#1565C0"),
        "S1": (4.0, 5.4, "S1: DECODE\nA<-R[rs], B<-R[rt]\nALUOut<-BTA", "#D9E8FB", "#1565C0"),
        "S2": (1.2, 3.1, "S2: MEMADR\nALUOut<-A+Imm", "#E2F0D9", "#2E7D32"),
        "S3": (0.3, 1.4, "S3: MEMRD\nData<-Mem[ALUOut]", "#E2F0D9", "#2E7D32"),
        "S4": (0.3, 0.2, "S4: MEMWB\nR[rt]<-Data", "#E2F0D9", "#2E7D32"),
        "S5": (2.4, 1.4, "S5: MEMWR\nMem[ALUOut]<-B", "#E2F0D9", "#2E7D32"),
        "S6": (4.6, 3.1, "S6: RTYPEEX\nALUOut<-A op B", "#FFF3CD", "#B07A00"),
        "S7": (4.6, 1.4, "S7: RTYPEWB\nR[rd]<-ALUOut", "#FFF3CD", "#B07A00"),
        "S8": (6.7, 3.1, "S8: BEQEX\nif(A==B)\nPC<-ALUOut", "#F3E5F5", "#6A1B9A"),
        "S9": (8.8, 3.1, "S9: ADDIEX\nALUOut<-A+Imm", "#FFE0B2", "#E65100"),
        "S10": (8.8, 1.4, "S10: ADDIWB\nR[rt]<-ALUOut", "#FFE0B2", "#E65100"),
        "S11": (10.9, 3.1, "S11: JEX\nPC<-PCJump", "#E0F7FA", "#00695C"),
        "S12": (10.8, 1.4, "S12: BNEEX (Lab 12)\nif(A!=B) PC<-ALUOut\nbne=1, PCSrc=01", "#FFCDD2", "#B71C1C"),
    }
    w, h = 1.85, 0.92
    for k, (x, y, txt, fc, ec) in pos.items():
        bw = 2.05 if k == "S12" else w
        box(ax, x, y, bw, h, txt, fc=fc, ec=ec, fs=7.6)

    def c(k):
        x, y = pos[k][0], pos[k][1]
        bw = 2.05 if k == "S12" else w
        return x + bw / 2, y + h / 2

    # Reset arrow
    arrow(ax, 0.15, 5.86, 1.0, 5.86, color="#B71C1C", lw=1.6, label="reset", ly=0.22)
    arrow(ax, 2.85, 5.86, 4.0, 5.86)

    # S1 branches
    arrow(ax, 4.2, 5.4, 2.2, 4.02, label="lw, sw", lx=-0.35, ly=0.12)
    arrow(ax, 4.9, 5.4, 5.5, 4.02, label="R-type", lx=-0.15)
    arrow(ax, 5.4, 5.4, 7.6, 4.02, label="beq", lx=0.15, ly=0.12)
    arrow(ax, 5.7, 5.5, 9.7, 4.02, label="addi", lx=0.25, ly=0.12)
    arrow(ax, 5.85, 5.75, 11.7, 4.02, label="j", lx=0.45, ly=0.15)
    arrow(ax, 5.85, 6.05, 11.9, 2.32, rad=-0.26, color="#B71C1C", lw=1.7, label="bne (000101)", lx=1.5, ly=1.05)

    # Subsequent transitions
    arrow(ax, 1.7, 3.1, 1.2, 2.32, label="lw", lx=-0.25)
    arrow(ax, 2.5, 3.1, 3.2, 2.32, label="sw", lx=0.25)
    arrow(ax, 1.2, 1.4, 1.2, 1.12)
    arrow(ax, 5.52, 3.1, 5.52, 2.32)
    arrow(ax, 9.72, 3.1, 9.72, 2.32)

    # Return to S0 banner
    ax.text(6.5, 0.35,
            "All terminal states (S4, S5, S7, S8, S10, S11, and S12 BNEEX) transition unconditionally back to S0 (FETCH).\n"
            "Baseline coverage: 12 states, 17 transitions  |  Extended (Lab 12) coverage: 13 states, 19 transitions (100% verified).",
            ha="center", va="center", fontsize=8.5, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.35", fc="#F5F7FA", ec="#1565C0", lw=1.2))

    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "fig_fsm_diagram.png"), dpi=220)
    plt.close()


def make_hierarchy_diagram():
    fig, ax = plt.subplots(figsize=(12.5, 6.2), dpi=220)
    ax.set_xlim(0, 12.5)
    ax.set_ylim(0, 6.2)
    ax.axis("off")
    ax.text(6.25, 5.9, "Complete System & Terasic DE2-115 FPGA Module Hierarchy",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color="#0F2C59")

    # Left: Simulation Top
    box(ax, 0.4, 4.7, 4.2, 0.75, "Simulation Top: top.v (Lab 10 / 12)\n+ tb_top.v + mips_monitor.v", fc="#D9E8FB", ec="#1565C0")
    box(ax, 0.4, 3.4, 2.2, 0.8, "mips.v\n(CPU Core)", fc="#FFF3CD", ec="#B07A00")
    box(ax, 2.9, 3.4, 1.7, 0.8, "mem.v\n64x32 RAM", fc="#E2F0D9", ec="#2E7D32")
    box(ax, 0.3, 1.9, 1.9, 0.95, "controller.v\n- maindec.v (13 st)\n- aludec.v\n- PCEn (w/ BNE)", fc="#FFE0B2", ec="#E65100", fs=7.5)
    box(ax, 2.4, 1.9, 2.3, 0.95, "datapath.v\n- flopr / flopenr\n- mux2 / mux3 / mux4\n- alu / regfile / signext / sl2", fc="#F3E5F5", ec="#6A1B9A", fs=7.5)
    arrow(ax, 1.5, 4.7, 1.5, 4.2)
    arrow(ax, 3.7, 4.7, 3.7, 4.2)
    arrow(ax, 1.2, 3.4, 1.2, 2.85)
    arrow(ax, 2.1, 3.4, 3.3, 2.85)

    # Right: FPGA DE2-115 Top
    box(ax, 5.6, 4.7, 6.4, 0.75, "FPGA Top: top_de2_115.v (EP4CE115F29C7, CLOCK_50, KEY[1:0], SW[17:0], LEDR, HEX7..0)", fc="#FCE4EC", ec="#AD1457", fs=8.0)
    box(ax, 5.6, 3.4, 3.9, 0.85, "cpu_board.v (DIV=23 -> 2.98 Hz, DB=19 -> 10.5 ms)\n8-way Display Mux, Cycle Counter, Done Latch", fc="#FFF3CD", ec="#B07A00", fs=7.8)
    box(ax, 9.9, 3.4, 2.1, 0.85, "hex7seg.v (x8)\nHEX7..HEX0\nActive-Low", fc="#E0F7FA", ec="#00695C", fs=7.8)
    box(ax, 5.4, 1.85, 1.7, 0.95, "debounce.v (x2)\n2-FF Sync +\n19-bit Counter", fc="#E2F0D9", ec="#2E7D32", fs=7.4)
    box(ax, 7.3, 1.85, 2.5, 0.95, "mips_dbg.v\n- maindec.v + aludec.v\n- datapath_dbg.v\n- regfile_dbg.v (3R1W)", fc="#FFE0B2", ec="#E65100", fs=7.4)
    box(ax, 10.0, 1.85, 2.1, 0.95, "mem_dbg.v\n64x32 Unified\n(2R1W Debug)", fc="#D9E8FB", ec="#1565C0", fs=7.4)

    arrow(ax, 7.5, 4.7, 7.5, 4.25)
    arrow(ax, 10.9, 4.7, 10.9, 4.25)
    arrow(ax, 6.3, 3.4, 6.25, 2.8)
    arrow(ax, 8.0, 3.4, 8.5, 2.8)
    arrow(ax, 9.2, 3.4, 11.0, 2.8)

    box(ax, 0.4, 0.35, 11.6, 0.95,
        "Separate Lab 0-5 & 9 Top Level (Not Mixed): top_de2_115_lab.v -> debounce (x2) + lab_demos #(LAB) + hex7seg (x4)\n"
        "Verified in separate Quartus project quartus_lab0/lab0_de2_115.qpf (17 LEs, 0 errors, 0 latches).",
        fc="#F5F7FA", ec="#455A64", fs=8.3)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "fig_module_hierarchy.png"), dpi=220)
    plt.close()


def make_flow_diagram():
    fig, ax = plt.subplots(figsize=(13.0, 4.4), dpi=220)
    ax.set_xlim(0, 13.0)
    ax.set_ylim(0, 4.4)
    ax.axis("off")
    ax.text(6.5, 4.1, "End-to-End Verification, Simulation & FPGA Implementation Flow",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color="#0F2C59")

    steps = [
        ("1. Golden Model\n& Assembler", "prog/asm.py\nmemfile.dat\ncpu_*.tv\n(11 ISA ops)", "#D9E8FB", "#1565C0"),
        ("2. RTL Design\n& Static Lint", "src/*.v, fpga/*.v\nvlog -lint (0/0)\niverilog -Wall (0/0)", "#E2F0D9", "#2E7D32"),
        ("3. Unit & Stage\nVerification", "Labs 0-9 (19 TBs)\n344,576 mux/ext\n20 ALU vectors", "#FFF3CD", "#B07A00"),
        ("4. Full CPU,\nCov & Bugs", "Labs 10 & 12\n13/13 st, 19/19 tr\n5/5 bugs caught", "#FFE0B2", "#E65100"),
        ("5. QuestaSim\nWaveforms", "vsim 2024.3\n26/26 PASS\n18 GUI PNGs", "#F3E5F5", "#6A1B9A"),
        ("6. Quartus 24.1\nDE2-115 .sof", "EP4CE115F29C7\n4,940 LEs (4%)\n267.6 MHz CLK50", "#FCE4EC", "#AD1457"),
    ]
    x = 0.25
    for idx, (title, detail, fc, ec) in enumerate(steps):
        box(ax, x, 1.55, 1.88, 1.85, f"{title}\n\n{detail}", fc=fc, ec=ec, fs=8.0)
        if idx < len(steps) - 1:
            arrow(ax, x + 1.88, 2.48, x + 2.13, 2.48, color="#333333", lw=1.6)
        x += 2.13

    box(ax, 0.25, 0.3, 12.5, 0.85,
        "Physical DE2-115 Hardware Test Status: JTAG probe (jtagconfig) returned 'No JTAG hardware available' -> NOT PERFORMED.\n"
        "Verified bitstream quartus/output_files/multicycle_mips_de2_115.sof (3.54 MB, 106/106 pins verified) is ready for USB-Blaster download.",
        fc="#FFF8E1", ec="#F57F17", fs=8.3)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "fig_design_flow.png"), dpi=220)
    plt.close()


def make_resource_chart():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.6), dpi=220)

    # Left: Measured resource comparison (Lab 0 vs Lab 11 Baseline vs Lab 12 Extended BNE)
    labels = ["Total LEs", "Comb. Funcs", "Registers", "Memory Bits"]
    lab0 = [17, 17, 0, 0]
    base = [4926, 3765, 3521, 2048]
    ext = [4940, 3765, 3521, 2048]

    import numpy as np
    x = np.arange(len(labels))
    w = 0.26
    b0 = ax1.bar(x - w, lab0, w, label="Lab 0 (top_de2_115_lab)", color="#90CAF9", edgecolor="#1565C0")
    b1 = ax1.bar(x, base, w, label="Lab 11 Baseline (10 instr)", color="#66BB6A", edgecolor="#2E7D32")
    b2 = ax1.bar(x + w, ext, w, label="Lab 12 Extended (+BNE)", color="#EF5350", edgecolor="#B71C1C")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=9)
    ax1.set_ylabel("Measured Count (Quartus Prime 24.1 Post-Fit)", fontsize=9)
    ax1.set_title("DE2-115 (EP4CE115F29C7) Resource Utilization", fontsize=10.5, fontweight="bold")
    ax1.legend(fontsize=8, loc="upper right")
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    ax1.set_ylim(0, 5800)
    for bars in (b0, b1, b2):
        for bar in bars:
            h = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, h + 70, f"{h:,}", ha="center", va="bottom", fontsize=7.5)

    # Right: Timing Fmax & Setup Slack (Slow 85C & 0C)
    models = ["Baseline\nSlow 85C", "Baseline\nSlow 0C", "Extended (+BNE)\nSlow 85C", "Extended (+BNE)\nSlow 0C"]
    fmax = [237.14, 268.10, 267.59, 295.60]
    colors = ["#42A5F5", "#1E88E5", "#AB47BC", "#8E24AA"]
    bars2 = ax2.bar(models, fmax, width=0.52, color=colors, edgecolor="#222222")
    ax2.axhline(50.0, color="#D32F2F", linestyle="--", linewidth=1.4, label="Target CLOCK_50 (50 MHz)")
    ax2.axhline(250.0, color="#F57C00", linestyle=":", linewidth=1.3, label="Cyclone IV E Restricted Fmax (250 MHz)")
    ax2.set_ylabel("Fmax (MHz)", fontsize=9)
    ax2.set_title("TimeQuest STA Measured Fmax (CLOCK_50 Domain)", fontsize=10.5, fontweight="bold")
    ax2.set_ylim(0, 340)
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    ax2.legend(fontsize=8, loc="lower right")
    for bar in bars2:
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width() / 2, h + 5, f"{h:.2f}\nMHz", ha="center", va="bottom", fontsize=8, fontweight="bold")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT, "fig_resource_utilization.png"), dpi=220)
    plt.close()


if __name__ == "__main__":
    make_datapath_diagram()
    make_fsm_diagram()
    make_hierarchy_diagram()
    make_flow_diagram()
    make_resource_chart()
    print("Generated 5 architectural/resource diagrams in", OUT)
