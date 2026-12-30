#!/usr/bin/env python3
"""generate_diagrams.py - Generates crisp architectural block diagrams with
highlighted active signal paths for DSD Lab 5 Report (Experiments 1-6 + Bonus).
Note: These are architectural schematic block diagrams (Part IV requirement #1),
NOT synthetic waveform screenshots."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT_DIR = Path(__file__).resolve().parent / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

C_ACTIVE_FILL = "#FFF3CD"
C_ACTIVE_EDGE = "#D9480F"
C_CTRL_FILL   = "#E7F5FF"
C_CTRL_EDGE   = "#1971C2"
C_INACT_FILL  = "#F1F3F5"
C_INACT_EDGE  = "#868E96"
C_NEW_FILL    = "#EBFBEE"
C_NEW_EDGE    = "#2B8A3E"


def box(ax, x, y, w, h, label, state="inactive", fontsize=8.5):
    if state == "active":
        fc, ec, lw, tc, fw = C_ACTIVE_FILL, C_ACTIVE_EDGE, 2.2, "#212529", "bold"
    elif state == "control":
        fc, ec, lw, tc, fw = C_CTRL_FILL, C_CTRL_EDGE, 1.9, "#0B4F6C", "bold"
    elif state == "new":
        fc, ec, lw, tc, fw = C_NEW_FILL, C_NEW_EDGE, 2.2, "#1B4332", "bold"
    else:
        fc, ec, lw, tc, fw = C_INACT_FILL, C_INACT_EDGE, 1.1, "#495057", "normal"
    p = FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3
    )
    ax.add_patch(p)
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
            fontsize=fontsize, color=tc, fontweight=fw, parse_math=False, zorder=4)


def arrow(ax, x1, y1, x2, y2, label="", state="inactive", rad=0.0, lx=0.0, ly=0.12):
    if state == "active":
        col, lw, ls, zo = C_ACTIVE_EDGE, 2.2, "-", 5
    elif state == "control":
        col, lw, ls, zo = C_CTRL_EDGE, 1.7, "--", 4
    elif state == "new":
        col, lw, ls, zo = C_NEW_EDGE, 2.2, "-", 5
    else:
        col, lw, ls, zo = "#ADB5BD", 1.1, "-", 2
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>,head_length=6,head_width=3.5",
        color=col, linewidth=lw, linestyle=ls, zorder=zo
    )
    ax.add_patch(arr)
    if label:
        mx, my = (x1 + x2) / 2 + lx, (y1 + y2) / 2 + ly
        ax.text(mx, my, label, ha="center", va="center", fontsize=7.5,
                color=col if state != "inactive" else "#6C757D",
                fontweight="bold" if state in ("active", "new") else "normal",
                parse_math=False,
                bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", alpha=0.82),
                zorder=6)


def legend_bar(ax, show_new=False):
    items = [
        (C_ACTIVE_FILL, C_ACTIVE_EDGE, "Active Datapath"),
        (C_CTRL_FILL, C_CTRL_EDGE, "Active Control Unit / Signal"),
        (C_INACT_FILL, C_INACT_EDGE, "Inactive / Unused Path"),
    ]
    if show_new:
        items.append((C_NEW_FILL, C_NEW_EDGE, "New ISA Extension Logic"))
    x0 = 0.3
    for fc, ec, txt in items:
        p = FancyBboxPatch((x0, 0.15), 0.35, 0.28, boxstyle="round,pad=0.01,rounding_size=0.04",
                           facecolor=fc, edgecolor=ec, linewidth=1.6)
        ax.add_patch(p)
        ax.text(x0 + 0.45, 0.29, txt, va="center", fontsize=8, color="#212529")
        x0 += 3.5 if not show_new else 3.0


def draw_datapath_mode(filename, title, subtitle, mode):
    """mode in {'stepA_fetch', 'stepB_rtype', 'stepC_lw', 'stepD_beq', 'exp6_bne_ori', 'bonus_all'}"""
    fig, ax = plt.subplots(figsize=(12.5, 6.2), dpi=220)
    ax.set_xlim(0, 13.5)
    ax.set_ylim(0, 6.8)
    ax.axis("off")

    ax.text(6.75, 6.48, title, ha="center", va="center", fontsize=12, fontweight="bold", color="#183153", parse_math=False)
    ax.text(6.75, 6.14, subtitle, ha="center", va="center", fontsize=9, color="#495057", parse_math=False)

    is_a = mode == "stepA_fetch"
    is_b = mode == "stepB_rtype"
    is_c = mode == "stepC_lw"
    is_d = mode == "stepD_beq"
    is_6 = mode == "exp6_bne_ori"
    is_bon = mode == "bonus_all"

    # Blocks
    box(ax, 0.4, 2.5, 1.1, 1.1, "pcreg\n(flopenr)\nPC", "active")
    box(ax, 1.9, 2.4, 1.4, 1.3, "imem\n64x32 ROM\nRD=instr", "active")
    box(ax, 1.9, 4.5, 1.2, 0.85, "pcadd1\nPC + 4", "active")

    ctrl_state = "inactive" if is_a else ("new" if (is_6 or is_bon) else "control")
    ctrl_lbl = "controller\n(maindec+aludec)\n+ pcsrc" if not (is_6 or is_bon) else (
        "exp6 controller\n+ bne, zeroext\npcsrc=(Br&Z)|(Bne&~Z)" if is_6 else
        "bonus controller\n+ andi,slti,jal,jr\n3-bit ALUOp"
    )
    box(ax, 3.8, 4.7, 2.2, 1.05, ctrl_lbl, ctrl_state, fontsize=7.8)

    rf_state = "inactive" if is_a else "active"
    box(ax, 4.1, 2.3, 1.7, 1.55, "regfile (rf)\n32x32\nra1/ra2/wa3\n+ dbg ra3", rf_state)

    wr_state = "active" if (is_b or is_c or is_6 or is_bon) else "inactive"
    box(ax, 3.8, 1.2, 1.1, 0.75, "wrmux\nrt / rd", wr_state)

    se_state = "new" if (is_6 or is_bon) else ("active" if (is_c or is_d) else "inactive")
    se_lbl = "immext (se)\nsign / zeroext" if (is_6 or is_bon) else "signext (se)\n16 -> 32"
    box(ax, 5.3, 1.15, 1.4, 0.8, se_lbl, se_state)

    sb_state = "active" if not is_a else "inactive"
    box(ax, 6.4, 2.35, 1.05, 0.85, "srcbmux\nrd2/imm", sb_state)

    alu_state = "active" if not is_a else "inactive"
    box(ax, 7.85, 2.4, 1.4, 1.35, "alu\nadd/sub/and\nor/slt + ovf\nzero", alu_state)

    dm_state = "active" if is_c else "inactive"
    box(ax, 9.7, 2.35, 1.45, 1.35, "dmem\n64x32 RAM\na[7:2], wd\nrd + dbg a2", dm_state)

    rm_state = "active" if (is_b or is_c or is_6 or is_bon) else "inactive"
    box(ax, 11.55, 2.55, 1.15, 0.9, "resmux\nalu/mem", rm_state)

    sh_state = "active" if (is_d or is_6) else "inactive"
    box(ax, 7.1, 4.35, 1.0, 0.75, "immsh\n(sl2 <<2)", sh_state)
    box(ax, 8.5, 4.35, 1.15, 0.8, "pcadd2\nPC+4+off", sh_state)

    br_state = "active" if not is_a else "inactive"
    box(ax, 10.1, 4.45, 1.15, 0.8, "pcbrmux\nPCSrc", br_state)
    jm_state = "new" if is_bon else ("active" if not is_a else "inactive")
    jm_lbl = "pcmux +\njrmux (jr)" if is_bon else "pcmux\nJump"
    box(ax, 11.65, 4.45, 1.15, 0.8, jm_lbl, jm_state)

    if is_bon:
        box(ax, 11.55, 1.25, 1.3, 0.8, "jal muxes\n$31 / PC+4", "new", fontsize=7.8)

    # Arrows
    arrow(ax, 1.5, 3.05, 1.9, 3.05, "pc", "active")
    arrow(ax, 1.65, 3.05, 1.9, 4.9, "", "active", rad=-0.15)
    arrow(ax, 3.3, 3.05, 4.1, 3.15, "instr", "inactive" if is_a else "active")
    arrow(ax, 3.3, 3.35, 3.8, 5.15, "op,funct", "inactive" if is_a else "control", rad=-0.12, lx=-0.2)

    if is_a:
        arrow(ax, 3.1, 4.95, 0.95, 3.6, "pcplus4 -> d", "active", rad=0.35, ly=0.25)
    else:
        arrow(ax, 3.1, 4.95, 8.5, 4.85, "pcplus4", "active", ly=0.14)
        arrow(ax, 8.5, 4.95, 10.1, 4.95, "", "active")

    arrow(ax, 3.55, 2.8, 3.8, 1.6, "rt/rd", wr_state, rad=0.15)
    arrow(ax, 4.9, 1.6, 4.75, 2.3, "writereg", wr_state)
    arrow(ax, 3.6, 2.5, 5.3, 1.5, "imm[15:0]", se_state, rad=0.18, ly=-0.15)

    arrow(ax, 5.8, 3.35, 7.85, 3.35, "srca", "inactive" if is_a else "active")
    rd2_state = "active" if (is_b or is_d) else "inactive"
    arrow(ax, 5.8, 2.75, 6.4, 2.75, "rd2", rd2_state)
    imm_alu_state = "new" if (is_6 or is_bon) else ("active" if is_c else "inactive")
    arrow(ax, 6.7, 1.55, 6.85, 2.35, "signimm", imm_alu_state)
    arrow(ax, 7.45, 2.75, 7.85, 2.75, "srcb", sb_state)

    arrow(ax, 6.7, 1.65, 7.1, 4.55, "", sh_state, rad=-0.15)
    arrow(ax, 8.1, 4.7, 8.5, 4.7, "imm<<2", sh_state)
    arrow(ax, 9.65, 4.75, 10.1, 4.75, "pcbranch", sh_state)
    arrow(ax, 11.25, 4.85, 11.65, 4.85, "pcnextbr", br_state)
    if not is_a:
        arrow(ax, 12.2, 5.25, 0.95, 3.6, "pcnext", "new" if is_bon else "active", rad=0.25, ly=0.35)

    arrow(ax, 9.25, 3.05, 9.7, 3.05, "aluout", "active" if is_c else "inactive")
    if is_b or is_6 or is_bon:
        arrow(ax, 9.25, 3.45, 11.55, 3.15, "aluout", "active", rad=-0.22, ly=0.18)
    arrow(ax, 11.15, 3.0, 11.55, 3.0, "readdata", "active" if is_c else "inactive")
    if is_b or is_c or is_6 or is_bon:
        arrow(ax, 12.1, 2.55, 4.95, 2.3, "result -> wd3", "new" if is_bon else "active", rad=-0.36, ly=-0.72)

    # Control dashed lines
    if not is_a:
        arrow(ax, 5.3, 4.7, 8.4, 3.75, "alucontrol", "control", rad=0.08)
        arrow(ax, 6.0, 5.2, 10.6, 5.25, "pcsrc", "new" if is_6 else "control", rad=-0.12)
    if is_d or is_6:
        arrow(ax, 9.1, 3.75, 5.8, 4.7, "zero", "control", rad=-0.15)
    if is_6 or is_bon:
        arrow(ax, 5.0, 4.7, 6.0, 1.95, "zeroext", "new", rad=0.1)

    legend_bar(ax, show_new=(is_6 or is_bon))
    fig.tight_layout(pad=0.3)
    out = OUT_DIR / filename
    fig.savefig(out, dpi=220)
    plt.close(fig)
    return out


def draw_board_architecture(filename):
    fig, ax = plt.subplots(figsize=(12.0, 5.4), dpi=220)
    ax.set_xlim(0, 12.5)
    ax.set_ylim(0, 6.0)
    ax.axis("off")
    ax.text(6.25, 5.65, "Figure: Experiment 5 DE2-115 Top-Level Clock-Enable Architecture (lab8_top)",
            ha="center", va="center", fontsize=11.5, fontweight="bold", color="#183153")
    ax.text(6.25, 5.32, "Single 50 MHz Clock Domain (CLOCK_50) - Synchronous Enable (en), Dual Program ROMs & 8-Mode Display Mux",
            ha="center", va="center", fontsize=8.8, color="#495057")

    box(ax, 0.4, 3.8, 1.8, 0.9, "KEY[1] Reset\n2-FF Sync (rsync)\nreset, prog<=SW[12]", "control")
    box(ax, 0.4, 2.3, 1.8, 1.05, "KEY[0] key_pulse\n+ tick_gen (2/50 Hz)\nSW[17:16] -> en", "active")
    box(ax, 3.0, 2.2, 2.3, 2.3, "mips (cpu)\ncontroller + datapath\nCLOCK_50 + en\ndbg_ra = SW[4:0]", "active")
    box(ax, 6.0, 3.6, 2.1, 1.05, "Dual 64x32 ROM\nim0 (memfile.dat)\nim1 (fib/test_ext)", "active")
    box(ax, 6.0, 2.0, 2.1, 1.15, "dmem (64x32 RAM)\nwe = memwrite & en\ndbg a2 = SW[10:5]", "active")
    box(ax, 8.8, 3.55, 3.2, 1.15, "Execution Monitor\ncount, blink (LEDG[8])\nPASS: mem[84]==7 (LEDG[0])\nhalted: j self (LEDG[7])", "new")
    box(ax, 8.8, 1.85, 3.2, 1.25, "8-to-1 Display Mux\nSW[15:13] -> show[31:0]\n8x hex7seg -> HEX7..0\nLEDR[17:0] Control View", "control")

    arrow(ax, 2.2, 4.2, 3.0, 4.0, "reset", "control")
    arrow(ax, 2.2, 2.8, 3.0, 2.8, "en (1-clk pulse)", "active")
    arrow(ax, 5.3, 3.9, 6.0, 4.0, "pc[7:2]", "active")
    arrow(ax, 6.0, 3.75, 5.3, 3.6, "instr", "active", ly=-0.16)
    arrow(ax, 5.3, 2.6, 6.0, 2.6, "aluout, wd, mw&en", "active")
    arrow(ax, 6.0, 2.35, 5.3, 2.35, "readdata", "active", ly=-0.16)
    arrow(ax, 5.3, 3.3, 8.8, 4.1, "pc, instr, mw, en", "new", rad=-0.1)
    arrow(ax, 8.1, 2.5, 8.8, 2.5, "memval, rd", "control")
    arrow(ax, 5.3, 2.1, 8.8, 2.1, "regval, ctrl, alu", "control", rad=0.12, ly=-0.18)

    legend_bar(ax, show_new=True)
    fig.tight_layout(pad=0.3)
    out = OUT_DIR / filename
    fig.savefig(out, dpi=220)
    plt.close(fig)
    return out


if __name__ == "__main__":
    generated = [
        draw_datapath_mode("fig_ex3a_fetch_active.png",
                           "Experiment 3 (Step A): Instruction Fetch Active Datapath",
                           "Active Path: pcreg (PC) -> imem (RD = instr) and pcadd1 (PC + 4 -> pcreg)",
                           "stepA_fetch"),
        draw_datapath_mode("fig_ex3b_rtype_active.png",
                           "Experiment 3 (Step B): R-Type Arithmetic/Logical Active Datapath",
                           "Active Path: Fetch + regfile (rs, rt) -> srcbmux(0) -> ALU -> resmux(0) -> wrmux(1: rd) -> regfile",
                           "stepB_rtype"),
        draw_datapath_mode("fig_ex3c_lw_active.png",
                           "Pre-Lab Q3 & Experiment 3 (Step C): Load Word (lw $2, 80($0)) Active Datapath",
                           "Critical Path: pcreg -> imem -> regfile/signext -> srcbmux(1) -> ALU(+) -> dmem -> resmux(1) -> regfile($2)",
                           "stepC_lw"),
        draw_datapath_mode("fig_ex3d_beq_active.png",
                           "Experiment 3 (Step D) & Experiment 4: Branch Equal (beq Taken) Active Datapath",
                           "Active Path: regfile(rs, rt) -> ALU(-) -> zero=1 -> controller(pcsrc=1); signext -> sl2 -> pcadd2 -> pcbrmux(1)",
                           "stepD_beq"),
        draw_board_architecture("fig_ex5_board_architecture.png"),
        draw_datapath_mode("fig_ex6_bne_ori_active.png",
                           "Experiment 6: Extended Datapath & Control for bne and ori",
                           "Highlighted Additions: immext (zeroext=1 for ori), maindec/aludec (ALUOp=11 -> OR), pcsrc=(Branch&Zero)|(Bne&~Zero)",
                           "exp6_bne_ori"),
        draw_datapath_mode("fig_bonus_isa_active.png",
                           "Bonus Exercises 1 & 3: Extended Datapath & Control for andi, slti, jal, and jr",
                           "Highlighted Additions: 3-bit ALUOp (andi/slti), jal link muxes ($31 <- PC+4), and jr register-target PC mux",
                           "bonus_all"),
    ]
    for g in generated:
        print(f"Generated: {g} ({g.stat().st_size} bytes)")
