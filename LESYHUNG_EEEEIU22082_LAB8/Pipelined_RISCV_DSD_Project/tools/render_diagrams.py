#!/usr/bin/env python3
"""render_diagrams.py - Generate the 13 technical architecture & timing diagrams
for the DSD Lab 8 Pipelined RISC-V Processor Report under docs/diagrams/.

Every module name, signal name, bit width, and pin number matches the actual RTL and
official Terasic DE2-115 pin assignments.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "diagrams")
os.makedirs(OUT, exist_ok=True)

# Clean academic IEEE palette
C_NAVY   = "#1B365D"
C_BLUE   = "#2B6CB0"
C_LBLUE  = "#EBF4FF"
C_TEAL   = "#0D9488"
C_LTEAL  = "#E6FFFA"
C_ORANGE = "#C05621"
C_LORNG  = "#FFF5EB"
C_PURPLE = "#6B46C1"
C_LPURP  = "#F3E8FF"
C_RED    = "#C53030"
C_LRED   = "#FFF5F5"
C_GREEN  = "#2F855A"
C_LGRN   = "#F0FFF4"
C_GRAY   = "#4A5568"
C_LGRAY  = "#F7FAFC"
C_BORDER = "#CBD5E0"


def new_fig(w, h, title, subtitle=""):
    fig, ax = plt.subplots(figsize=(w, h), dpi=220)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    ax.set_xlim(0, w * 10)
    ax.set_ylim(0, h * 10)
    ax.axis("off")
    ax.text(w * 5, h * 10 - 2.2, title, ha="center", va="top",
            fontsize=13, fontweight="bold", color=C_NAVY, family="DejaVu Sans")
    if subtitle:
        ax.text(w * 5, h * 10 - 5.2, subtitle, ha="center", va="top",
                fontsize=8.8, color=C_GRAY, family="DejaVu Sans")
    return fig, ax


def box(ax, x, y, w, h, title, body="", fc=C_LBLUE, ec=C_BLUE, tc=C_NAVY,
        title_size=9.0, body_size=7.3, lw=1.4, bold_title=True, radius=0.8):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.25,rounding_size={radius}",
                       facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3)
    ax.add_patch(p)
    if body:
        ax.text(x + w / 2, y + h * 0.72, title, ha="center", va="center",
                fontsize=title_size, fontweight="bold" if bold_title else "normal",
                color=tc, zorder=4)
        ax.text(x + w / 2, y + h * 0.32, body, ha="center", va="center",
                fontsize=body_size, color="#2D3748", family="monospace", zorder=4)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=title_size, fontweight="bold" if bold_title else "normal",
                color=tc, zorder=4)


def arrow(ax, x1, y1, x2, y2, label="", color="#2D3748", lw=1.2, ls="-",
          rad=0.0, lpos=0.5, ldx=0, ldy=1.2, fontsize=7.2, ha="center"):
    ax.annotate(
        "", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle="-|>,head_length=0.55,head_width=0.3",
                        color=color, lw=lw, ls=ls,
                        connectionstyle=f"arc3,rad={rad}"),
        zorder=5,
    )
    if label:
        mx = x1 + (x2 - x1) * lpos + ldx
        my = y1 + (y2 - y1) * lpos + ldy
        ax.text(mx, my, label, ha=ha, va="center", fontsize=fontsize,
                color=color, family="monospace",
                bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", alpha=0.88),
                zorder=6)


def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved {name}")


def fig01_overall_architecture():
    fig, ax = new_fig(12, 6.8, "Overall Pipelined RISC-V Processor Architecture (src/top.v)",
                      "Top-level partitioning: riscv (controller + datapath + hazard) interfaced with imem and dmem")
    # Outer top container
    p = FancyBboxPatch((3, 5), 114, 54, boxstyle="round,pad=0.4,rounding_size=1.2",
                       facecolor="#FAFAFC", edgecolor=C_NAVY, linewidth=1.6, linestyle="--", zorder=1)
    ax.add_patch(p)
    ax.text(6, 57, "top (MEMFILE = \"riscvtest.txt\")", fontsize=9.5, fontweight="bold", color=C_NAVY, family="monospace")

    # riscv container
    p2 = FancyBboxPatch((26, 9), 64, 45, boxstyle="round,pad=0.4,rounding_size=1.0",
                        facecolor="#F4F8FF", edgecolor=C_BLUE, linewidth=1.4, zorder=2)
    ax.add_patch(p2)
    ax.text(28.5, 51.8, "riscv (rv)", fontsize=9.2, fontweight="bold", color=C_BLUE, family="monospace")

    # imem & dmem
    box(ax, 5, 22, 16, 20, "imem", "64 x 32-bit ROM\ncomb. read\na[7:2] -> rd\n(unused = nop)",
        fc=C_LTEAL, ec=C_TEAL, tc=C_TEAL)
    box(ax, 96, 22, 18, 20, "dmem", "64 x 32-bit RAM\ncomb. read\nposedge write\nwe = MemWriteM",
        fc=C_LTEAL, ec=C_TEAL, tc=C_TEAL)

    # Inside riscv: controller, datapath, hazard
    box(ax, 30, 38, 52, 11, "controller (c)",
        "maindec + aludec (ID) | controlregE (10b, FlushE)\ncontrolregM (4b) | controlregW (3b)",
        fc=C_LORNG, ec=C_ORANGE, tc=C_ORANGE, body_size=6.8)
    box(ax, 30, 23, 52, 11, "datapath (dp)",
        "IF (pcreg,pcadd,pcmux) -> ID (regD,rf,ext) -> EX (alu)\n-> MEM (regM) -> WB (regW, resultmux)",
        fc=C_LBLUE, ec=C_BLUE, tc=C_NAVY, body_size=6.8)
    box(ax, 30, 11, 52, 9, "hazard (hu)",
        "ForwardAE/BE[1:0] | StallF, StallD | FlushD, FlushE",
        fc=C_LRED, ec=C_RED, tc=C_RED, body_size=6.9)

    # Connections
    arrow(ax, 30, 31, 21, 31, "PCF[31:0]", C_NAVY, ldy=1.6)
    arrow(ax, 21, 26, 30, 26, "InstrF[31:0]", C_TEAL, ldy=-1.6)

    arrow(ax, 82, 32, 96, 32, "ALUResultM", C_NAVY, ldy=1.4, lpos=0.6)
    arrow(ax, 82, 28, 96, 28, "WriteDataM", C_NAVY, ldy=1.2, lpos=0.6)
    arrow(ax, 96, 24, 82, 24, "ReadDataM", C_TEAL, ldy=-1.5, lpos=0.4)
    ax.plot([82, 105], [43.5, 43.5], color=C_ORANGE, lw=1.2)
    arrow(ax, 105, 43.5, 105, 42.2, "", C_ORANGE)
    ax.text(94, 45.0, "MemWriteM", ha="center", fontsize=7.2, color=C_ORANGE, family="monospace")

    # Controller <-> Datapath
    arrow(ax, 42, 34, 42, 38, "opD,f3D,f7b5D,ZeroE", C_BLUE, ldx=-1.2, ldy=0, ha="right", fontsize=6.5)
    arrow(ax, 60, 38, 60, 34, "ImmSrcD,ALUCtlE,PCSrcE\nRegWriteW,ResultSrcW", C_ORANGE, ldx=1.2, ldy=0, ha="left", fontsize=6.2)

    # Datapath <-> Hazard
    arrow(ax, 42, 23, 42, 20, "Rs1D/2D, Rs1E/2E, RdE/M/W", C_BLUE, ldx=-1.2, ldy=0, ha="right", fontsize=6.5)
    arrow(ax, 60, 20, 60, 23, "ForwardAE/BE, StallF/D, FlushD/E", C_RED, ldx=1.2, ldy=0, ha="left", fontsize=6.5)

    # Controller <-> Hazard (clean side bus inside riscv right margin)
    ax.plot([82, 85.5, 85.5, 82], [40, 40, 15.5, 15.5], color=C_PURPLE, lw=1.2)
    arrow(ax, 85.5, 15.5, 82, 15.5, "", C_PURPLE)
    ax.text(85.5, 36.2, "PCSrcE\nRS0,RWM/W\nFlushE", fontsize=5.9, color=C_PURPLE, family="monospace",
            va="center", ha="center", bbox=dict(boxstyle="round,pad=0.12", fc="#F4F8FF", ec="none"))

    # External clk/reset
    arrow(ax, 3, 52, 26, 52, "clk, reset", C_NAVY, ldy=1.5)
    save(fig, "fig01_overall_architecture.png")


def fig02_five_stage_pipeline():
    fig, ax = new_fig(13.2, 6.0, "Five-Stage Pipelined RISC-V Architecture & Stage Execution Flow",
                      "Overlapped execution of 5 instructions across IF, ID, EX, MEM, and WB separated by 4 pipeline registers")
    stages = [
        ("1. Fetch (IF)", "imem[PCF]\nPCNextF -> PCF\nPCPlus4F = PCF+4", C_LBLUE, C_BLUE),
        ("2. Decode (ID)", "regfile read (RD1/2)\nmaindec + aludec\nextend (ImmExtD)", C_LTEAL, C_TEAL),
        ("3. Execute (EX)", "faemux / fbemux\nsrcbmux -> ALU\nbranchadd, PCSrcE", C_LORNG, C_ORANGE),
        ("4. Memory (MEM)", "dmem[ALUResultM]\nReadDataM (lw)\nWriteDataM (sw)", C_LPURP, C_PURPLE),
        ("5. Writeback (WB)", "resultmux (ALU /\nReadData / PC+4)\nrf write (negedge)", C_LGRN, C_GREEN),
    ]
    regs = ["IF/ID\nregD\n96b\nflopenrc", "ID/EX\nregE\n175+10b\nfloprc", "EX/MEM\nregM\n101+4b\nflopr", "MEM/WB\nregW\n101+3b\nflopr"]
    xs = [2.5, 29.0, 55.5, 82.0, 108.5]
    sw = 18.0
    rw = 5.4
    for i, (st, bd, fc, ec) in enumerate(stages):
        box(ax, xs[i], 21, sw, 20, st, bd, fc=fc, ec=ec, tc=ec, title_size=8.6, body_size=6.8)
        if i < 4:
            rx = xs[i] + sw + 1.55
            box(ax, rx, 22, rw, 18, regs[i], "", fc="#FFFBEB", ec="#B7791F", tc="#744210", title_size=6.0, radius=0.4)
            arrow(ax, xs[i] + sw + 0.2, 31, rx - 0.15, 31, "", C_NAVY, lw=1.1)
            arrow(ax, rx + rw + 0.15, 31, xs[i + 1] - 0.2, 31, "", C_NAVY, lw=1.1)

    # Feedback paths
    # Branch/jump feedback EX -> IF (well below subtitle at y=54.8)
    ax.plot([64.5, 64.5, 11.5, 11.5], [41.2, 46.2, 46.2, 41.5], color=C_RED, lw=1.3)
    arrow(ax, 11.5, 43.0, 11.5, 41.3, "", C_RED)
    ax.text(38.0, 48.0, "Branch/Jump Redirect: PCSrcE, PCTargetE (FlushD, FlushE)", ha="center",
            fontsize=7.6, color=C_RED, fontweight="bold", family="monospace")

    # Forwarding paths MEM -> EX and WB -> EX
    ax.plot([91.0, 91.0, 66.5, 66.5], [20.8, 15.0, 15.0, 20.8], color=C_ORANGE, lw=1.3)
    arrow(ax, 66.5, 19.3, 66.5, 20.9, "", C_ORANGE)
    ax.text(78.8, 16.3, "ALUResultM (Fwd=10)", ha="center", fontsize=7.2, color=C_ORANGE, family="monospace")

    ax.plot([118.5, 118.5, 62.0, 62.0], [20.8, 10.6, 10.6, 20.8], color=C_GREEN, lw=1.3)
    arrow(ax, 62.0, 19.3, 62.0, 20.9, "", C_GREEN)
    ax.text(90.0, 11.9, "ResultW (Fwd=01)", ha="center", fontsize=7.2, color=C_GREEN, family="monospace")

    # WB -> ID register writeback
    ax.plot([115.5, 115.5, 38.0, 38.0], [20.8, 6.2, 6.2, 20.8], color=C_TEAL, lw=1.3, ls="--")
    arrow(ax, 38.0, 19.3, 38.0, 20.9, "", C_TEAL)
    ax.text(76.8, 7.5, "Writeback to regfile (RegWriteW, RdW, ResultW at negedge clk)", ha="center",
            fontsize=7.3, color=C_TEAL, family="monospace")
    save(fig, "fig02_five_stage_pipeline.png")


def fig03_pipeline_registers():
    fig, ax = new_fig(13.0, 7.2, "Pipeline Register Organization, Types, and Exact Bit Widths",
                      "Matches Table 1.1 and src/datapath.v + src/controller.v (522 base pipeline register flip-flops)")
    rows = [
        ("PC Register (pcreg)", "flopenr #(32)", "en = ~StallF | clear = none", "PCF [31:0]", 32, C_LBLUE, C_BLUE),
        ("Decode Register (regD)", "flopenrc #(96)", "en = ~StallD\nclear = FlushD (clr > en)", "InstrD [31:0]  |  PCD [31:0]  |  PCPlus4D [31:0]", 96, C_LTEAL, C_TEAL),
        ("Execute Data (regE)", "floprc #(175)", "en = always | clear = FlushE", "RD1E(32) | RD2E(32) | PCE(32) | Rs1E(5)\nRs2E(5) | RdE(5) | ImmExtE(32) | PCPlus4E(32)", 175, C_LORNG, C_ORANGE),
        ("Execute Control (controlregE)", "floprc #(10)", "en = always | clear = FlushE", "RegWriteE(1) | ResultSrcE(2) | MemWriteE(1)\nJumpE(1) | BranchE(1) | ALUControlE(3) | ALUSrcE(1)", 10, C_LRED, C_RED),
        ("Memory Data + Ctrl (regM)", "flopr #(101 + 4)", "en = always | clear = none", "Data: ALUResultM(32) | WriteDataM(32) | RdM(5) | PCPlus4M(32)\nCtrl: RegWriteM(1) | ResultSrcM(2) | MemWriteM(1)", 105, C_LPURP, C_PURPLE),
        ("Writeback Data + Ctrl (regW)", "flopr #(101 + 3)", "en = always | clear = none", "Data: ALUResultW(32) | ReadDataW(32) | RdW(5) | PCPlus4W(32)\nCtrl: RegWriteW(1) | ResultSrcW(2)", 104, C_LGRN, C_GREEN),
    ]
    y = 55.0
    for name, typ, ctrl, fields, bits, fc, ec in rows:
        box(ax, 2.5, y, 27.5, 7.6, name, f"{typ} ({bits} bits)", fc=fc, ec=ec, tc=ec, title_size=8.0, body_size=6.9)
        box(ax, 32.0, y, 26.5, 7.6, "Control Pins", ctrl, fc=C_LGRAY, ec=C_GRAY, tc=C_NAVY, title_size=7.6, body_size=6.5)
        box(ax, 60.5, y, 67.0, 7.6, "Stored Stage Fields", fields, fc="white", ec=ec, tc=ec, title_size=7.6, body_size=6.4)
        y -= 9.3
    ax.text(65, 2.5, "Total base pipeline flip-flops = 32 + 96 + 175 + 10 + 105 + 104 = 522 bits (+ 2 bits in Lab 18 ext: BneE, JalrE -> 524 bits)",
            ha="center", fontsize=8.0, fontweight="bold", color=C_NAVY)
    save(fig, "fig03_pipeline_registers.png")


def fig04_alu_block_diagram():
    fig, ax = new_fig(11.5, 6.2, "32-bit ALU Internal Block Diagram (src/alu.v)",
                      "Shared 32-bit adder for ADD (000), SUB (001), and signed SLT (101) with two's-complement overflow correction")
    # Inputs
    box(ax, 2.5, 42, 13, 6.5, "a[31:0]", "", fc=C_LBLUE, ec=C_BLUE)
    box(ax, 2.5, 23, 13, 6.5, "b[31:0]", "", fc=C_LBLUE, ec=C_BLUE)
    box(ax, 2.5, 6, 18, 7.5, "alucontrol[2:0]", "000:ADD 001:SUB\n010:AND 011:OR 101:SLT", fc=C_LORNG, ec=C_ORANGE, tc=C_ORANGE, body_size=6.4)

    # Condinvb mux
    box(ax, 22.5, 22, 18.5, 8.2, "condinvb", "alucontrol[0] ? ~b : b", fc=C_LTEAL, ec=C_TEAL, tc=C_TEAL, body_size=6.6)
    # 32-bit Adder
    box(ax, 47, 37, 21, 12, "32-bit Adder", "sum = a + condinvb\n      + alucontrol[0]", fc=C_LBLUE, ec=C_BLUE, tc=C_NAVY, body_size=7.0)
    # AND / OR gates
    box(ax, 47, 25, 21, 7, "Bitwise AND", "a & b", fc=C_LPURP, ec=C_PURPLE, tc=C_PURPLE)
    box(ax, 47, 15, 21, 7, "Bitwise OR", "a | b", fc=C_LPURP, ec=C_PURPLE, tc=C_PURPLE)
    # Overflow & SLT (wider box, clean 2-line formula using actual signal alucontrol[0])
    box(ax, 42, 2.8, 32, 9.4, "Signed Overflow & SLT",
        "v = ~(alucontrol[0]^a[31]^b[31])\n    & (a[31]^sum[31]) & isaddsub\nslt = {31'b0, sum[31] ^ v}",
        fc=C_LRED, ec=C_RED, tc=C_RED, body_size=6.0)

    # Output Mux
    box(ax, 80, 19, 14, 24, "Output\nMux", "000: sum\n001: sum\n010: a&b\n011: a|b\n101: slt", fc=C_LGRN, ec=C_GREEN, tc=C_GREEN, body_size=7.0)
    # Zero flag
    box(ax, 98.5, 35, 13.5, 9, "result[31:0]", "", fc=C_LBLUE, ec=C_BLUE)
    box(ax, 98.5, 17, 13.5, 10, "Zero Flag", "result == 0", fc=C_LORNG, ec=C_ORANGE, tc=C_ORANGE)

    arrow(ax, 15.5, 45.2, 47, 45.2, "a", C_BLUE, ldy=1.2)
    arrow(ax, 15.5, 26.2, 22.5, 26.2, "b", C_BLUE, ldy=1.2)
    arrow(ax, 41.0, 26.2, 47, 40.5, "condinvb", C_TEAL, ldy=1.8)
    arrow(ax, 20.5, 9.8, 31.5, 22, "alucontrol[0]", C_ORANGE, ldy=-1.5)
    arrow(ax, 68, 43, 80, 39, "sum", C_NAVY, ldy=1.3)
    arrow(ax, 68, 28.5, 80, 30, "a&b", C_PURPLE, ldy=1.1)
    arrow(ax, 68, 18.5, 80, 25, "a|b", C_PURPLE, ldy=-1.2)
    arrow(ax, 74, 7.8, 80, 21.5, "slt", C_RED, ldy=-1.6)
    arrow(ax, 94, 39, 98.5, 39, "", C_GREEN)
    arrow(ax, 94, 27, 98.5, 22, "", C_ORANGE)
    arrow(ax, 87, 10, 87, 19, "alucontrol[2:0]", C_ORANGE, ldx=1.5, ldy=0, ha="left")
    save(fig, "fig04_alu_block_diagram.png")


def fig05_regfile_architecture():
    fig, ax = new_fig(12, 5.8, "Register File Architecture & Half-Cycle Write/Read Timing (src/regfile.v)",
                      "32 x 32-bit array, hardwired x0 = 0, write on negedge clk (WB), combinational reads (ID)")
    # Left: Block diagram
    box(ax, 4, 12, 48, 37, "", "", fc="#FAFAFC", ec=C_NAVY, lw=1.4)
    ax.text(28, 46.8, "regfile (32 x 32-bit)", ha="center", fontsize=9.5, fontweight="bold", color=C_NAVY, family="monospace")
    box(ax, 14, 28, 28, 14, "regs[31:0]", "32 x 32-bit register array\nalways @(negedge clk)\n  if (we3) regs[a3] <= wd3;",
        fc=C_LBLUE, ec=C_BLUE, tc=C_NAVY, body_size=6.8)
    box(ax, 14, 15, 12, 8.5, "x0 Mux 1", "a1!=0 ?\nregs[a1]:0", fc=C_LGRN, ec=C_GREEN, tc=C_GREEN, body_size=6.5)
    box(ax, 30, 15, 12, 8.5, "x0 Mux 2", "a2!=0 ?\nregs[a2]:0", fc=C_LGRN, ec=C_GREEN, tc=C_GREEN, body_size=6.5)
    arrow(ax, 20, 28, 20, 23.5, "", C_BLUE)
    arrow(ax, 36, 28, 36, 23.5, "", C_BLUE)
    arrow(ax, 1, 38, 14, 38, "we3, a3", C_RED, ldy=1.3, ha="left", ldx=-2)
    arrow(ax, 1, 33, 14, 33, "wd3[31:0]", C_RED, ldy=1.3, ha="left", ldx=-2)
    arrow(ax, 1, 19, 14, 19, "a1, a2", C_NAVY, ldy=1.3, ha="left", ldx=-2)
    arrow(ax, 20, 15, 20, 8, "rd1[31:0]", C_GREEN, ldx=-5, ldy=0)
    arrow(ax, 36, 15, 36, 8, "rd2[31:0]", C_GREEN, ldx=5, ldy=0)

    # Right: Half-cycle timing diagram
    box(ax, 57, 12, 59, 37, "", "", fc="#FAFAFC", ec=C_TEAL, lw=1.4)
    ax.text(86.5, 46.8, "Half-Cycle WB-to-ID Timing (Same Clock Cycle n)", ha="center",
            fontsize=9.2, fontweight="bold", color=C_TEAL)
    # Clock waveform
    cx = [63, 63, 87, 87, 112, 112]
    cy = [37, 42, 42, 37, 37, 42]
    ax.plot(cx, cy, color=C_NAVY, lw=2.0, zorder=4)
    ax.text(61.5, 39.5, "clk", ha="right", va="center", fontsize=8.2, family="monospace", fontweight="bold")
    # Shaded halves
    ax.add_patch(patches.Rectangle((63, 15), 24, 21, facecolor=C_LRED, alpha=0.7, zorder=2))
    ax.add_patch(patches.Rectangle((87, 15), 25, 21, facecolor=C_LGRN, alpha=0.7, zorder=2))
    ax.axvline(87, ymin=0.25, ymax=0.75, color=C_RED, ls="--", lw=1.4, zorder=5)
    ax.text(75.0, 32, "1st Half Cycle (Writeback)", ha="center", fontsize=7.8, fontweight="bold", color=C_RED)
    ax.text(75.0, 25, "ResultW settles;\nregs[RdW] <= ResultW\non FALLING edge", ha="center", fontsize=7.1, color="#2D3748")
    ax.text(99.5, 32, "2nd Half Cycle (Decode)", ha="center", fontsize=7.8, fontweight="bold", color=C_GREEN)
    ax.text(99.5, 25, "RD1D / RD2D read\nNEW value before\nnext rising edge!", ha="center", fontsize=7.1, color="#2D3748")
    ax.text(87, 17.5, "negedge clk\n(write commits)", ha="center", va="center", fontsize=7.0, fontweight="bold", color=C_RED,
            bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=C_RED, lw=1.0), zorder=8)
    save(fig, "fig05_regfile_architecture.png")


def fig06_control_unit():
    fig, ax = new_fig(12.4, 5.6, "Pipelined Control Unit Architecture (src/controller.v)",
                      "Combinational decoding in ID followed by stage-aligned pipeline control registers (10b -> 4b -> 3b)")
    box(ax, 3, 28, 19, 17, "maindec (ID)", "opD[6:0] ->\nRegWriteD, ImmSrcD\nALUSrcD, MemWriteD\nResultSrcD, BranchD\nALUOpD, JumpD",
        fc=C_LORNG, ec=C_ORANGE, tc=C_ORANGE, body_size=6.6)
    box(ax, 3, 9, 19, 14, "aludec (ID)", "opD[5], funct3D,\nfunct7b5D, ALUOpD\n-> ALUControlD[2:0]",
        fc=C_LBLUE, ec=C_BLUE, tc=C_NAVY, body_size=6.7)
    arrow(ax, 12.5, 28, 12.5, 23, "ALUOpD", C_ORANGE, ldx=4.5, ldy=0)

    box(ax, 29, 14, 15, 29, "controlregE\nfloprc #(10)", "clear = FlushE\n\nRegWriteE\nResultSrcE[1:0]\nMemWriteE\nJumpE, BranchE\nALUControlE[2:0]\nALUSrcE",
        fc=C_LRED, ec=C_RED, tc=C_RED, body_size=6.4)
    box(ax, 51, 34, 18, 10, "Branch/Jump Logic", "PCSrcE =\n(BranchE & ZeroE) | JumpE",
        fc=C_LORNG, ec=C_ORANGE, tc=C_ORANGE, body_size=6.7)
    box(ax, 51, 16, 15, 14, "controlregM\nflopr #(4)", "RegWriteM\nResultSrcM[1:0]\nMemWriteM",
        fc=C_LPURP, ec=C_PURPLE, tc=C_PURPLE, body_size=6.8)
    box(ax, 74, 17, 15, 12, "controlregW\nflopr #(3)", "RegWriteW\nResultSrcW[1:0]",
        fc=C_LGRN, ec=C_GREEN, tc=C_GREEN, body_size=6.8)

    # Outputs summary
    box(ax, 99, 12, 22, 34, "Stage Outputs", "ID: ImmSrcD\n\nEX: PCSrcE\n    ALUControlE\n    ALUSrcE\n    ResultSrcE0 (HU)\n\nMEM: MemWriteM\n     RegWriteM (HU)\n\nWB: RegWriteW\n    ResultSrcW",
        fc=C_LGRAY, ec=C_NAVY, tc=C_NAVY, body_size=6.6)

    arrow(ax, 22, 35, 29, 35, "D ctrl", C_ORANGE, ldy=1.4)
    arrow(ax, 22, 17, 29, 17, "ALUCtlD", C_BLUE, ldy=1.4)
    arrow(ax, 44, 39, 51, 39, "BrE, JE", C_RED, ldy=1.4)
    arrow(ax, 44, 23, 51, 23, "4b", C_PURPLE, ldy=1.2)
    arrow(ax, 66, 23, 74, 23, "3b", C_GREEN, ldy=1.2)
    arrow(ax, 69, 39, 99, 39, "PCSrcE", C_RED, ldy=1.2)
    arrow(ax, 89, 23, 99, 23, "WB ctrl", C_GREEN, ldy=1.4)
    arrow(ax, 36.5, 8, 36.5, 14, "FlushE", C_RED, ldx=4.5, ldy=0)
    arrow(ax, 60, 47, 60, 44, "ZeroE", C_NAVY, ldx=4.5, ldy=0)
    save(fig, "fig06_control_unit.png")


def fig07_hazard_unit():
    fig, ax = new_fig(12.6, 5.8, "Hazard Detection Unit Architecture (src/hazard.v)",
                      "Purely combinational detection of RAW data hazards (forwarding), load-use hazards (stall), and control hazards (flush)")
    box(ax, 3, 33, 36, 17, "Forwarding Logic (EX)",
        "if (Rs1E != 0):\n  if (Rs1E == RdM & RegWriteM) -> 10 (MEM)\n  else if (Rs1E == RdW & RegWriteW) -> 01 (WB)\n  else -> 00 (regfile)\n(Identical priority for Rs2E -> ForwardBE)",
        fc=C_LORNG, ec=C_ORANGE, tc=C_ORANGE, body_size=6.5)
    box(ax, 3, 14, 36, 14, "Load-Use Stall Detector (ID/EX)",
        "lwStallD = ResultSrcE0 &\n           ((Rs1D == RdE) | (Rs2D == RdE))\nStallF = lwStallD\nStallD = lwStallD",
        fc=C_LRED, ec=C_RED, tc=C_RED, body_size=6.7)
    box(ax, 49, 14, 31, 14, "Control Hazard Flush (EX)",
        "Branch predicted NOT taken\nFlushD = PCSrcE\nFlushE = lwStallD | PCSrcE",
        fc=C_LPURP, ec=C_PURPLE, tc=C_PURPLE, body_size=6.8)

    box(ax, 92, 34, 31, 15, "Forwarding Selects",
        "ForwardAE[1:0] -> faemux (SrcAE)\nForwardBE[1:0] -> fbemux (WriteDataE)\n(MEM priority > WB; x0 blocked)",
        fc=C_LGRN, ec=C_GREEN, tc=C_GREEN, body_size=6.6)
    box(ax, 92, 12, 31, 18, "Pipeline Stall & Flush",
        "StallF -> pcreg (en = ~StallF)\nStallD -> regD  (en = ~StallD)\nFlushD -> regD  (clear = FlushD)\nFlushE -> regE & controlregE",
        fc=C_LBLUE, ec=C_BLUE, tc=C_NAVY, body_size=6.6)

    arrow(ax, 39, 41.5, 92, 41.5, "ForwardAE, ForwardBE", C_ORANGE, ldy=1.5)
    arrow(ax, 39, 21, 49, 21, "lwStallD", C_RED, ldy=1.6, fontsize=6.8)
    arrow(ax, 80, 21, 92, 21, "FlushD, FlushE", C_PURPLE, ldy=1.6, fontsize=6.7)
    ax.plot([21, 21, 92], [14, 7.5, 7.5], color=C_RED, lw=1.2)
    arrow(ax, 92, 7.5, 92, 12, "", C_RED)
    ax.text(56, 8.8, "StallF, StallD", fontsize=7.2, color=C_RED, family="monospace")
    arrow(ax, 64.5, 34, 64.5, 28, "PCSrcE (from controller)", C_PURPLE, ldx=1.5, ldy=0, ha="left")
    save(fig, "fig07_hazard_unit.png")


def fig08_forwarding_datapath():
    fig, ax = new_fig(12.2, 6.5, "Forwarding Datapath in the Execute Stage (src/datapath.v)",
                      "3-to-1 multiplexers faemux and fbemux bypass ALUResultM (10) or ResultW (01) directly to ALU & store data")
    box(ax, 3.5, 32, 15.5, 12, "regE\n(RD1E, RD2E)", "RD1E [31:0]\nRD2E [31:0]\nImmExtE [31:0]", fc=C_LBLUE, ec=C_BLUE, tc=C_NAVY, body_size=6.8)
    box(ax, 29, 34, 15.5, 12, "faemux\nmux3 #(32)", "00: RD1E\n01: ResultW\n10: ALUResultM", fc=C_LORNG, ec=C_ORANGE, tc=C_ORANGE, body_size=6.8)
    box(ax, 29, 17, 15.5, 12, "fbemux\nmux3 #(32)", "00: RD2E\n01: ResultW\n10: ALUResultM", fc=C_LORNG, ec=C_ORANGE, tc=C_ORANGE, body_size=6.8)
    box(ax, 53.5, 17, 15, 11, "srcbmux\nmux2 #(32)", "0: WriteDataE\n1: ImmExtE", fc=C_LTEAL, ec=C_TEAL, tc=C_TEAL, body_size=6.8)
    box(ax, 76.5, 26, 15, 18, "ALU\n(alu)", "SrcAE op SrcBE\n-> ALUResultE\n-> ZeroE", fc=C_LBLUE, ec=C_BLUE, tc=C_NAVY, body_size=7.0)
    box(ax, 99, 26, 16.5, 18, "regM / regW", "MEM: ALUResultM\n     WriteDataM\nWB:  ResultW", fc=C_LPURP, ec=C_PURPLE, tc=C_PURPLE, body_size=6.8)

    arrow(ax, 19, 40, 29, 40, "RD1E", C_NAVY, ldy=1.3)
    arrow(ax, 19, 35, 29, 25, "RD2E", C_NAVY, ldy=-1.5)
    arrow(ax, 44.5, 40, 76.5, 40, "SrcAE", C_BLUE, ldy=1.3)
    arrow(ax, 44.5, 23, 53.5, 23, "WriteDataE", C_TEAL, ldy=1.5)
    arrow(ax, 68.5, 22.5, 76.5, 31, "SrcBE", C_TEAL, ldy=-1.5)
    arrow(ax, 91.5, 36, 99, 36, "ALUResultE", C_NAVY, ldy=1.5)
    # WriteDataE -> regM
    ax.plot([49, 49, 96, 96], [23, 11.5, 11.5, 30], color=C_GRAY, lw=1.1, ls="--")
    arrow(ax, 96, 30, 99, 30, "", C_GRAY)
    ax.text(72.5, 12.8, "WriteDataE (forwarded store data -> regM)", ha="center", fontsize=6.9, color=C_GRAY, family="monospace")

    # Bypass loops from MEM & WB (well below subtitle at y=59.8)
    ax.plot([107, 107, 24, 24], [44, 52.0, 52.0, 37], color=C_ORANGE, lw=1.4)
    arrow(ax, 24, 37, 29, 37, "", C_ORANGE)
    arrow(ax, 24, 20, 29, 20, "", C_ORANGE)
    ax.plot([24, 24], [37, 20], color=C_ORANGE, lw=1.4)
    ax.text(66, 53.7, "Forward from Memory: ALUResultM (ForwardAE/BE = 10, highest priority)", ha="center",
            fontsize=7.6, fontweight="bold", color=C_ORANGE, family="monospace")

    ax.plot([109, 109, 21, 21], [26, 5.5, 5.5, 43], color=C_GREEN, lw=1.4)
    arrow(ax, 21, 43, 29, 43, "", C_GREEN)
    arrow(ax, 21, 26, 29, 26, "", C_GREEN)
    ax.text(65, 6.9, "Forward from Writeback: ResultW (ForwardAE/BE = 01)", ha="center",
            fontsize=7.6, fontweight="bold", color=C_GREEN, family="monospace")

    arrow(ax, 36.8, 11.5, 36.8, 17, "ForwardBE", C_RED, ldx=5.2, ldy=0)
    arrow(ax, 36.8, 50.0, 36.8, 46.2, "", C_RED)
    ax.text(38.0, 48.8, "ForwardAE", ha="left", va="center", fontsize=7.0, color=C_RED, family="monospace")
    save(fig, "fig08_forwarding_datapath.png")


def draw_pipeline_grid(out_name, title, subtitle, instrs, grid, cycles, arrows_spec=None, note=""):
    fig, ax = new_fig(12.2, 5.4, title, subtitle)
    n_r = len(instrs)
    n_c = len(cycles)
    x0, y0 = 30.0, 10.0
    cw = 86.0 / n_c
    rh = 32.0 / n_r

    # Column headers (cycles)
    for j, c in enumerate(cycles):
        cx = x0 + j * cw + cw / 2
        ax.text(cx, y0 + n_r * rh + 2.2, f"C{c}", ha="center", va="center",
                fontsize=8.5, fontweight="bold", color=C_NAVY, family="monospace")

    stage_colors = {
        "F": (C_LBLUE, C_BLUE),
        "D": (C_LTEAL, C_TEAL),
        "E": (C_LORNG, C_ORANGE),
        "M": (C_LPURP, C_PURPLE),
        "W": (C_LGRN, C_GREEN),
        "F*": ("#FEF3C7", "#B45309"),
        "D*": ("#FEF3C7", "#B45309"),
        "BUB": (C_LRED, C_RED),
        "FL": (C_LRED, C_RED),
    }

    for i, inst in enumerate(instrs):
        ry = y0 + (n_r - 1 - i) * rh
        ax.text(x0 - 1.2, ry + rh / 2, inst, ha="right", va="center",
                fontsize=8.0, fontweight="bold", color=C_NAVY, family="monospace")
        for j in range(n_c):
            cell = grid[i][j]
            rect = patches.Rectangle((x0 + j * cw, ry), cw, rh, facecolor="white", edgecolor="#E2E8F0", lw=0.8)
            ax.add_patch(rect)
            if cell:
                fc, ec = stage_colors.get(cell, (C_LGRAY, C_GRAY))
                p = FancyBboxPatch((x0 + j * cw + 0.7, ry + 0.7), cw - 1.4, rh - 1.4,
                                   boxstyle="round,pad=0.1,rounding_size=0.4",
                                   facecolor=fc, edgecolor=ec, lw=1.2, zorder=3)
                ax.add_patch(p)
                lbl = "BUBBLE" if cell == "BUB" else ("FLUSH" if cell == "FL" else cell)
                ax.text(x0 + j * cw + cw / 2, ry + rh / 2, lbl, ha="center", va="center",
                        fontsize=7.6 if len(lbl) > 2 else 8.8, fontweight="bold", color=ec, family="monospace", zorder=4)

    if arrows_spec:
        for spec in arrows_spec:
            r1, c1, r2, c2, lbl, col = spec[:6]
            ldx = spec[6] if len(spec) > 6 else 2.5
            ldy = spec[7] if len(spec) > 7 else 0.0
            ha = spec[8] if len(spec) > 8 else "left"
            px1 = x0 + c1 * cw + cw / 2
            py1 = y0 + (n_r - 1 - r1) * rh + 0.8
            px2 = x0 + c2 * cw + cw / 2
            py2 = y0 + (n_r - 1 - r2) * rh + rh - 0.8
            arrow(ax, px1, py1, px2, py2, lbl, col, lw=1.6, ldy=ldy, ldx=ldx, ha=ha, fontsize=7.0)

    if note:
        ax.text(61, 4.2, note, ha="center", va="center", fontsize=8.0, color=C_GRAY,
                bbox=dict(boxstyle="round,pad=0.35", fc=C_LGRAY, ec=C_BORDER))
    save(fig, out_name)


def fig09_load_use_stall_timing():
    cycles = [16, 17, 18, 19, 20, 21, 22, 23]
    instrs = [
        "0x38: lw  x2, 96(x0)",
        "0x3C: add x9, x2, x5",
        "0x40: jal x3, end",
        "Inserted EX Bubble",
    ]
    grid = [
        ["F",  "D",  "E",   "M",   "W",  "",   "",  ""],
        ["",   "F",  "D*",  "D",   "E",  "M",  "W", ""],
        ["",   "",   "F*",  "F",   "D",  "E",  "M", "W"],
        ["",   "",   "",    "BUB", "",   "",   "",  ""],
    ]
    draw_pipeline_grid(
        "fig09_load_use_stall_timing.png",
        "Load-Use Stall Timing Diagram (riscvtest.s, Cycles 16-23)",
        "lw x2 in EX (C18) matches Rs1D=2 of add x9 -> StallF=StallD=FlushE=1 inserts EX bubble in C19; WB forwards x2=7 in C20",
        instrs, grid, cycles,
        arrows_spec=[(0, 4, 1, 4, "ForwardAE=01\n(ResultW=7)", C_GREEN, 6.2, 2.2, "left")],
        note="Cycle 18: ResultSrcE0=1 & (Rs1D==RdE=2) => StallF=1, StallD=1, FlushE=1. Cycle 19: bubble in EX. Cycle 20: add executes with forwarded x2=7."
    )


def fig10_branch_flush_timing():
    cycles = [9, 10, 11, 12, 13, 14, 15, 16]
    instrs = [
        "0x20: beq x4,x0,around",
        "0x24: addi x5,x0,0",
        "0x28: slt x4,x7,x2 (spec)",
        "0x28: slt x4,x7,x2 (tgt)",
    ]
    grid = [
        ["F", "D", "E",  "M",  "W", "",  "",  ""],
        ["",  "F", "D",  "FL", "",  "",  "",  ""],
        ["",  "",  "F",  "FL", "",  "",  "",  ""],
        ["",  "",  "",   "F",  "D", "E", "M", "W"],
    ]
    draw_pipeline_grid(
        "fig10_branch_flush_timing.png",
        "Branch Control Hazard & Two-Cycle Flush Timing (riscvtest.s, Cycles 9-16)",
        "Branches predicted not taken; beq resolves taken in EX (C11) -> PCSrcE=FlushD=FlushE=1 flushes 2 speculative instructions",
        instrs, grid, cycles,
        arrows_spec=[(0, 2, 3, 3, "PCSrcE=1\nTarget=0x28", C_RED, -8.5, -5.8, "right")],
        note="Cycle 11: beq in EX has ZeroE=1 => PCSrcE=1, FlushD=1, FlushE=1. Speculative 0x24 and 0x28 become bubbles; target 0x28 is fetched in C12 (2-cycle penalty)."
    )


def fig11_complete_processor_block():
    fig, ax = new_fig(13, 7.2, "Complete 5-Stage Pipelined RISC-V Processor Datapath, Control & Hazard Block Diagram",
                      "Exact RTL implementation of src/riscv.v (controller + datapath + hazard) with imem and dmem")
    # Stage columns shading
    col_x = [(3, 21, "IF", C_LBLUE), (25, 48, "ID", C_LTEAL), (52, 79, "EX", C_LORNG), (83, 103, "MEM", C_LPURP), (107, 127, "WB", C_LGRN)]
    for x1, x2, lbl, fc in col_x:
        ax.add_patch(patches.Rectangle((x1, 16), x2 - x1, 47, facecolor=fc, alpha=0.32, edgecolor=C_BORDER, lw=0.8, zorder=0))
        ax.text((x1 + x2) / 2, 61.5, lbl, ha="center", va="center", fontsize=10, fontweight="bold", color=C_NAVY)

    # Pipeline registers vertical bars
    for rx, rlbl in [(21.3, "regD\n96b"), (48.2, "regE\n175+\n10b"), (79.3, "regM\n101+\n4b"), (103.3, "regW\n101+\n3b")]:
        box(ax, rx, 18, 3.4, 41, rlbl, "", fc="#FFFBEB", ec="#B7791F", tc="#744210", title_size=6.0, radius=0.4)

    # IF blocks
    box(ax, 4.5, 45, 7, 8, "pcmux", "2:1", fc="white", ec=C_BLUE, title_size=7.5, body_size=6.5)
    box(ax, 13, 45, 7, 8, "pcreg", "flopenr", fc="white", ec=C_BLUE, title_size=7.5, body_size=6.2)
    box(ax, 4.5, 31, 15.5, 9, "imem", "64x32 ROM\nPCF->InstrF", fc="white", ec=C_TEAL, tc=C_TEAL, title_size=8, body_size=6.5)
    box(ax, 4.5, 20, 15.5, 7.5, "pcadd", "PCF + 4", fc="white", ec=C_BLUE, title_size=7.5, body_size=6.8)

    # ID blocks
    box(ax, 27, 48, 19, 10, "maindec + aludec", "opD, f3D, f7b5D\n-> CtrlD, ImmSrcD", fc=C_LORNG, ec=C_ORANGE, tc=C_ORANGE, title_size=7.5, body_size=6.4)
    box(ax, 27, 33, 19, 11, "regfile (rf)", "Rs1D,Rs2D -> RD1D,RD2D\nWrite: negedge clk\n(RegWriteW,RdW,ResultW)", fc="white", ec=C_TEAL, tc=C_TEAL, title_size=7.5, body_size=6.1)
    box(ax, 27, 20, 19, 9, "extend (ext)", "InstrD[31:7], ImmSrcD\n-> ImmExtD[31:0]", fc="white", ec=C_TEAL, tc=C_TEAL, title_size=7.5, body_size=6.4)

    # EX blocks
    box(ax, 53.5, 48, 12, 9, "faemux", "3:1 -> SrcAE", fc="white", ec=C_ORANGE, tc=C_ORANGE, title_size=7.4, body_size=6.2)
    box(ax, 53.5, 35, 12, 9, "fbemux", "3:1 -> WD_E", fc="white", ec=C_ORANGE, tc=C_ORANGE, title_size=7.4, body_size=6.2)
    box(ax, 53.5, 22, 12, 9, "srcbmux", "2:1 -> SrcBE", fc="white", ec=C_ORANGE, tc=C_ORANGE, title_size=7.4, body_size=6.2)
    box(ax, 67.5, 36, 10.5, 17, "ALU", "SrcAE op SrcBE\nALUResultE\nZeroE", fc=C_LBLUE, ec=C_BLUE, tc=C_NAVY, title_size=8.2, body_size=6.2)
    box(ax, 67.5, 20, 10.5, 11, "branchadd", "PCE+ImmExtE\n-> PCTargetE", fc="white", ec=C_RED, tc=C_RED, title_size=7.0, body_size=6.1)

    # MEM blocks
    box(ax, 85, 32, 16, 16, "dmem", "64x32 RAM\nALUResultM\nWriteDataM\nMemWriteM\n-> ReadDataM", fc="white", ec=C_PURPLE, tc=C_PURPLE, title_size=8.0, body_size=6.4)

    # WB blocks
    box(ax, 109, 32, 16, 16, "resultmux", "mux3 #(32)\n00: ALUResultW\n01: ReadDataW\n10: PCPlus4W\n-> ResultW", fc="white", ec=C_GREEN, tc=C_GREEN, title_size=8.0, body_size=6.3)

    # Hazard Unit across bottom
    box(ax, 18, 3.5, 92, 9.5, "Hazard Unit (src/hazard.v)",
        "Inputs: Rs1D, Rs2D, Rs1E, Rs2E, RdE, RdM, RdW, PCSrcE, ResultSrcE0, RegWriteM, RegWriteW\nOutputs: ForwardAE[1:0], ForwardBE[1:0], StallF, StallD, FlushD, FlushE",
        fc=C_LRED, ec=C_RED, tc=C_RED, title_size=8.8, body_size=6.9)

    # Key arrows
    arrow(ax, 11.5, 49, 13, 49, "", C_BLUE)
    arrow(ax, 20, 35.5, 21.5, 35.5, "", C_NAVY)
    arrow(ax, 46, 38, 48.5, 38, "", C_NAVY)
    arrow(ax, 65.5, 48, 67.5, 48, "", C_ORANGE)
    arrow(ax, 65.5, 27, 67.5, 40, "", C_ORANGE)
    arrow(ax, 78, 42, 79.5, 42, "", C_NAVY)
    arrow(ax, 101, 40, 103.5, 40, "", C_PURPLE)
    arrow(ax, 106.5, 40, 109, 40, "", C_GREEN)
    # Hazard control arrows upward
    arrow(ax, 23, 13, 23, 18, "StallD/FlushD", C_RED, ldx=1.0, ldy=0, ha="left", fontsize=6.4)
    arrow(ax, 50, 13, 50, 18, "FlushE", C_RED, ldx=1.0, ldy=0, ha="left", fontsize=6.4)
    arrow(ax, 60, 13, 60, 22, "FwdAE/BE", C_ORANGE, ldx=1.0, ldy=-1, ha="left", fontsize=6.4)
    ax.plot([16.5, 16.5], [13, 45], color=C_RED, ls=":", lw=1.2)
    arrow(ax, 16.5, 43.5, 16.5, 45, "", C_RED)
    ax.text(15.5, 15.2, "StallF", fontsize=6.4, color=C_RED, ha="right", family="monospace")
    save(fig, "fig11_complete_processor_block.png")


def fig12_fpga_de2_115_architecture():
    fig, ax = new_fig(12.8, 6.6, "Terasic DE2-115 FPGA System Architecture (top_de2_115 + cpu_board)",
                      "Cyclone IV E EP4CE115F29C7 (50 MHz): Debounced step/auto clock, unmodified RISC-V pipeline + debug ports, 8x HEX & 27 LEDs")
    p = FancyBboxPatch((2.5, 4), 123, 52, boxstyle="round,pad=0.3,rounding_size=1.0",
                       facecolor="#FAFAFC", edgecolor=C_NAVY, lw=1.5, ls="--", zorder=1)
    ax.add_patch(p)
    ax.text(5, 54.2, "top_de2_115 (EP4CE115F29C7 — LAB17 mode)", fontsize=9.2, fontweight="bold", color=C_NAVY, family="monospace")

    # Left: Inputs
    box(ax, 4.5, 36.5, 18.5, 13.5, "Board Inputs", "CLOCK_50 (PIN_Y2)\nKEY[0]: ~Reset\nKEY[1]: ~STEP\nSW[9]: run\nSW[10]: 32b mode", fc=C_LBLUE, ec=C_BLUE, body_size=6.4)
    box(ax, 4.5, 16.5, 18.5, 15.0, "Inspect Controls", "SW[7:5]: sel[2:0]\nSW[4:0]: addr[4:0]\nSW[8]: upper/lower\n       16-bit half", fc=C_LTEAL, ec=C_TEAL, tc=C_TEAL, body_size=6.5)

    # Middle: cpu_board
    p2 = FancyBboxPatch((27, 7.5), 63.5, 43.5, boxstyle="round,pad=0.3,rounding_size=0.9",
                        facecolor="#F4F8FF", edgecolor=C_BLUE, lw=1.3, zorder=2)
    ax.add_patch(p2)
    ax.text(29, 49.2, "cpu_board (DIV=23 -> ~2.98 Hz, DB=19 -> ~10.5 ms)", fontsize=8.5, fontweight="bold", color=C_BLUE, family="monospace")

    box(ax, 29, 36, 24.5, 10.5, "Clock & Reset Gen", "debounce dbr, dbs\n24-bit div counter\ncpu_clk = run ? div[23] : step", fc=C_LORNG, ec=C_ORANGE, tc=C_ORANGE, body_size=6.2)
    box(ax, 57, 36, 31, 10.5, "Cycle & Done Monitor", "cycles <= cycles + 1\ndone <= 1 when\nMemWriteM & Adr==100 & WD==25", fc=C_LGRN, ec=C_GREEN, tc=C_GREEN, body_size=6.2)
    box(ax, 29, 20, 34.5, 12, "riscv_dbg + imem_rom + dmem_dbg", "5-stage pipelined RISC-V core\n+ 3rd rf read port (regval)\n+ 2nd dmem read port (memval)\n+ hazard outputs hz[6:0]", fc="white", ec=C_NAVY, tc=C_NAVY, body_size=6.2)
    box(ax, 67, 20, 21, 12, "8:1 Display Mux", "sel[2:0] selects:\nPCF, InstrD, ALUResultM,\nreg, mem, cycles,\nResultW, WriteDataM", fc=C_LPURP, ec=C_PURPLE, tc=C_PURPLE, body_size=6.1)
    box(ax, 29, 9.5, 59, 7.2, "Hazard Status Bus (hz[6:0])", "{ForwardAE[1:0], ForwardBE[1:0], FlushE, FlushD, StallD}", fc=C_LRED, ec=C_RED, tc=C_RED, title_size=7.4, body_size=6.4)

    # Right: DE2-115 Displays & LEDs
    box(ax, 98.5, 32, 24.5, 18.5, "8 x hex7seg", "SW[10]=0 (Table 17.1):\nHEX3..0: 16b half\nHEX4: FAE/FBE, HEX5: sel\nHEX7..6: addr\nSW[10]=1: full 32b value", fc=C_LGRN, ec=C_GREEN, tc=C_GREEN, body_size=6.2)
    box(ax, 98.5, 9.5, 24.5, 19.0, "LEDR[9:0] & LEDG[8:0]", "LEDR0..2: StD,FlD,FlE\nLEDR6..3: FAE, FBE\nLEDR7..9: clk,MemW,done\nLEDG0..2: done,clk,MemW\nLEDG5..3: FlE,FlD,StD\nLEDG8..6: sel[2:0]", fc=C_LRED, ec=C_RED, tc=C_RED, body_size=6.1)

    arrow(ax, 23.0, 43, 29, 43, "", C_BLUE)
    arrow(ax, 23.0, 24.5, 29, 24.5, "addr", C_TEAL, ldy=1.4)
    arrow(ax, 41, 36, 41, 32, "cpu_clk, reset", C_ORANGE, ldx=7.2, ldy=0)
    arrow(ax, 63.5, 26, 67, 26, "", C_NAVY)
    arrow(ax, 88, 27, 98.5, 40, "value[31:0]", C_PURPLE, ldx=-1.2, ldy=2.4, fontsize=6.6)
    arrow(ax, 88, 13.5, 98.5, 18.5, "hz,mw,done", C_RED, ldx=0.8, ldy=-2.4, fontsize=6.5)
    save(fig, "fig12_fpga_de2_115_architecture.png")


def fig13_fpga_de2_115_io_mapping():
    fig, ax = new_fig(12.5, 6.2, "Terasic DE2-115 Board I/O Mapping (Verified Official Pin Assignments)",
                      "All 106 pin locations & I/O standards sourced from official Terasic DE2_115_pin_assignments.csv (EP4CE115F29C7)")
    # Board outline
    board = FancyBboxPatch((3, 5), 119, 48, boxstyle="round,pad=0.4,rounding_size=1.5",
                           facecolor="#0F2922", edgecolor="#1E4D3B", lw=2.2, zorder=1)
    ax.add_patch(board)
    ax.text(62.5, 50.5, "TERASIC DE2-115  |  Cyclone IV E EP4CE115F29C7  |  CLOCK_50 = PIN_Y2 (3.3-V LVTTL)",
            ha="center", va="center", fontsize=9.2, fontweight="bold", color="#A7F3D0", family="monospace")

    # HEX7..HEX0 across top
    hex_labels = [
        ("HEX7", "addr[4]\n/ val[31:28]", "AA14..AD17"),
        ("HEX6", "addr[3:0]\n/ val[27:24]", "AC17..AA17"),
        ("HEX5", "sel[2:0]\n/ val[23:20]", "AH18..AD18"),
        ("HEX4", "FAE,FBE\n/ val[19:16]", "AE18..AB19"),
        ("HEX3", "half[15:12]\n/ val[15:12]", "Y19..V21"),
        ("HEX2", "half[11:8]\n/ val[11:8]", "W28..AA25"),
        ("HEX1", "half[7:4]\n/ val[7:4]", "U24..M24"),
        ("HEX0", "half[3:0]\n/ val[3:0]", "H22..G18"),
    ]
    for i, (hname, fn, pins) in enumerate(hex_labels):
        hx = 6 + i * 14.3
        box(ax, hx, 35.5, 13.0, 12.0, hname, f"{fn}\n({pins})", fc="#1A202C", ec="#F56565", tc="#FC8181",
            title_size=8.2, body_size=5.8, radius=0.5)
        ax.texts[-1].set_color("#EDF2F7")

    # LEDR[9:0] & LEDG[8:0] middle band
    box(ax, 6, 21.5, 58, 11.5, "Red LEDs: LEDR[9:0] (2.5 V)",
        "LEDR9: done (G17)   LEDR8: MemWrite (J17)   LEDR7: cpu_clk (H19)\nLEDR6..5: ForwardAE (J19,E18)   LEDR4..3: ForwardBE (F18,F21)\nLEDR2: FlushE (E19)   LEDR1: FlushD (F19)   LEDR0: StallD (G19)",
        fc="#2D1518", ec="#FC8181", tc="#FEB2B2", title_size=8.3, body_size=6.3)
    ax.texts[-1].set_color("#FED7D7")

    box(ax, 67, 21.5, 52, 11.5, "Green LEDs: LEDG[8:0] (2.5 V)",
        "LEDG8..6: sel[2:0] (F17, G21, G22)\nLEDG5..3: FlushE, FlushD, StallD (G20, H21, E24)\nLEDG2: MemW (E25)  LEDG1: cpu_clk (E22)  LEDG0: done (E21)",
        fc="#102A1E", ec="#68D391", tc="#9AE6B4", title_size=8.3, body_size=6.3)
    ax.texts[-1].set_color("#C6F6D5")

    # Bottom: Switches SW[10:0] and Push Buttons KEY[1:0]
    box(ax, 6, 7.5, 76, 11.5, "Slide Switches: SW[10:0] (2.5 V)",
        "SW10 (AC24): 32-bit HEX mode    SW9 (AB25): Auto-run (~3 Hz)    SW8 (AC25): Upper/Lower 16b\nSW7..5 (AB26,AD26,AC26): Display sel[2:0]   (000=PCF 001=InstrD 010=ALUResM 011=Reg 100=Mem 101=Cyc)\nSW4..0 (AB27,AD27,AC27,AC28,AB28): Register / Memory Word Address addr[4:0]",
        fc="#1E293B", ec="#63B3ED", tc="#90CDF4", title_size=8.3, body_size=6.2)
    ax.texts[-1].set_color("#E2E8F0")

    box(ax, 85, 7.5, 34, 11.5, "Push Buttons: KEY[3:0] (2.5 V, Active-Low)",
        "KEY[0] (PIN_M23): Reset (~KEY[0])\nKEY[1] (PIN_M21): STEP Clock (~KEY[1])\nKEY[3:2] (R24, N21): Reserved",
        fc="#2D2310", ec="#F6AD55", tc="#FBD38D", title_size=7.2, body_size=6.4)
    ax.texts[-1].set_color("#FEEBC8")
    save(fig, "fig13_fpga_de2_115_io_mapping.png")


if __name__ == "__main__":
    fig01_overall_architecture()
    fig02_five_stage_pipeline()
    fig03_pipeline_registers()
    fig04_alu_block_diagram()
    fig05_regfile_architecture()
    fig06_control_unit()
    fig07_hazard_unit()
    fig08_forwarding_datapath()
    fig09_load_use_stall_timing()
    fig10_branch_flush_timing()
    fig11_complete_processor_block()
    fig12_fpga_de2_115_architecture()
    fig13_fpga_de2_115_io_mapping()
    print("All 13 technical diagrams generated successfully.")
