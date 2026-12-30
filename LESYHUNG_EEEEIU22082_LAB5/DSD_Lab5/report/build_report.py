#!/usr/bin/env python3
"""build_report.py - Builds the complete editable Lab 5 report
(report/DSD_Lab5_Report.docx) and exports report/DSD_Lab5_Report.pdf.
Reads all Verilog/Assembly listings directly from lab8/ so code, simulation logs,
Quartus reports, and narrative text are 100% consistent."""

import json
from pathlib import Path
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

REPORT_DIR = Path(__file__).resolve().parent
ROOT_DIR   = REPORT_DIR.parent
LAB8_DIR   = ROOT_DIR / "lab8"
FIG_DIR    = REPORT_DIR / "figures"
WF_DIR     = ROOT_DIR / "simulation" / "questa" / "screenshots"
HW_DIR     = ROOT_DIR / "hardware_evidence"
DOCX_PATH  = REPORT_DIR / "DSD_Lab5_Report.docx"
PDF_PATH   = REPORT_DIR / "DSD_Lab5_Report.pdf"

NAVY      = RGBColor(0x18, 0x31, 0x53)
DARK_GRAY = RGBColor(0x21, 0x25, 0x29)
MUTED     = RGBColor(0x49, 0x50, 0x57)
CRIMSON   = RGBColor(0xB0, 0x2A, 0x37)


def set_cell_bg(cell, hex_color):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=55, bottom=55, left=85, right=85):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def add_page_number_footer(doc):
    for section in doc.sections:
        footer = section.footer
        p = footer.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r0 = p.add_run("Digital System Design — Lab 5: Single-Cycle MIPS Microprocessor on DE2-115    |    Page ")
        r0.font.size = Pt(8.5)
        r0.font.color.rgb = MUTED
        fldSimple = OxmlElement("w:fldSimple")
        fldSimple.set(qn("w:instr"), "PAGE")
        p._p.append(fldSimple)


def configure_styles(doc):
    for section in doc.sections:
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.78)
        section.right_margin = Inches(0.78)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = DARK_GRAY
    normal.paragraph_format.space_after = Pt(5)
    normal.paragraph_format.line_spacing = 1.14

    for lvl, sz in [(1, 15), (2, 12.5), (3, 11)]:
        h = doc.styles[f"Heading {lvl}"]
        h.font.name = "Calibri"
        h.font.size = Pt(sz)
        h.font.bold = True
        h.font.color.rgb = NAVY
        h.paragraph_format.space_before = Pt(11 if lvl == 1 else 8)
        h.paragraph_format.space_after = Pt(4)


def add_p(doc, text="", bold_prefix="", italic=False, color=None, space_after=5):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        if color:
            rb.font.color.rgb = color
    if text:
        r = p.add_run(text)
        r.italic = italic
        if color:
            r.font.color.rgb = color
    return p


def add_bullet(doc, bold_prefix, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
    p.add_run(text)
    return p


def add_code_block(doc, title, code_text):
    p_cap = doc.add_paragraph()
    p_cap.paragraph_format.space_before = Pt(5)
    p_cap.paragraph_format.space_after = Pt(2)
    rc = p_cap.add_run(title)
    rc.bold = True
    rc.font.size = Pt(9.5)
    rc.font.color.rgb = NAVY

    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_bg(cell, "F8F9FA")
    set_cell_margins(cell, top=70, bottom=70, left=110, right=110)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.05
    r = p.add_run(code_text.rstrip())
    r.font.name = "Consolas"
    r.font.size = Pt(8.3)
    r.font.color.rgb = DARK_GRAY
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_styled_table(doc, caption, headers, rows, col_widths=None, mono_cols=None):
    mono_cols = set(mono_cols or [])
    p_cap = doc.add_paragraph()
    p_cap.paragraph_format.space_before = Pt(6)
    p_cap.paragraph_format.space_after = Pt(3)
    rc = p_cap.add_run(caption)
    rc.bold = True
    rc.font.size = Pt(9.8)
    rc.font.color.rgb = NAVY

    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.style = "Table Grid"
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER

    hdr_cells = tbl.rows[0].cells
    for j, htxt in enumerate(headers):
        set_cell_bg(hdr_cells[j], "183153")
        set_cell_margins(hdr_cells[j], top=55, bottom=55, left=65, right=65)
        p = hdr_cells[j].paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(htxt)
        r.bold = True
        r.font.size = Pt(8.7)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for i, row in enumerate(rows):
        cells = tbl.rows[i + 1].cells
        bg = "FFFFFF" if i % 2 == 0 else "F4F6F9"
        for j, val in enumerate(row):
            set_cell_bg(cells[j], bg)
            set_cell_margins(cells[j], top=42, bottom=42, left=65, right=65)
            p = cells[j].paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.06
            sval = str(val)
            r = p.add_run(sval)
            if j in mono_cols:
                r.font.name = "Consolas"
                r.font.size = Pt(8.1)
            else:
                r.font.size = Pt(8.6)
            if "PENDING" in sval or "NOT PERFORMED" in sval:
                r.font.color.rgb = CRIMSON
                r.bold = True

    if col_widths:
        for row in tbl.rows:
            for j, w in enumerate(col_widths):
                row.cells[j].width = Inches(w)

    doc.add_paragraph().paragraph_format.space_after = Pt(3)
    return tbl


def add_figure(doc, img_path, caption, width_in=6.5):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.add_run().add_picture(str(img_path), width=Inches(width_in))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_after = Pt(7)
    rc = p_cap.add_run(caption)
    rc.italic = True
    rc.bold = True
    rc.font.size = Pt(9.2)
    rc.font.color.rgb = NAVY


def add_photo_grid(doc, items, caption, width_in=3.15):
    """Insert a borderless 2-column grid of hardware photos with sub-captions and a main caption."""
    nrows = (len(items) + 1) // 2
    tbl = doc.add_table(rows=nrows, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Clear all borders on table level
    tblPr = tbl._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '<w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '<w:bottom w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '<w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '<w:insideH w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '<w:insideV w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '</w:tblBorders>'
    )
    tblPr.append(borders)
    for r_idx in range(nrows):
        row = tbl.rows[r_idx]
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
        for c_idx in range(2):
            idx = r_idx * 2 + c_idx
            cell = row.cells[c_idx]
            cell.width = Inches(3.38)
            set_cell_margins(cell, top=35, bottom=45, left=45, right=45)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            if idx < len(items):
                img_path, sub_cap = items[idx]
                p.add_run().add_picture(str(img_path), width=Inches(width_in))
                p_sub = cell.add_paragraph()
                p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_sub.paragraph_format.space_before = Pt(1)
                p_sub.paragraph_format.space_after = Pt(3)
                p_sub.paragraph_format.keep_with_next = (r_idx == nrows - 1)
                rs = p_sub.add_run(sub_cap)
                rs.italic = True
                rs.font.size = Pt(8.2)
                rs.font.color.rgb = MUTED
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(3)
    p_cap.paragraph_format.space_after = Pt(7)
    rc = p_cap.add_run(caption)
    rc.italic = True
    rc.bold = True
    rc.font.size = Pt(9.2)
    rc.font.color.rgb = NAVY


def add_pending_box(doc, fig_label, details):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.style = "Table Grid"
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = tbl.cell(0, 0)
    set_cell_bg(c, "FFF8F6")
    set_cell_margins(c, top=70, bottom=70, left=100, right=100)
    p = c.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    r1 = p.add_run(f"[PENDING — {fig_label}]\n")
    r1.bold = True
    r1.font.size = Pt(9.2)
    r1.font.color.rgb = CRIMSON
    r2 = p.add_run(details)
    r2.font.size = Pt(8.8)
    r2.font.color.rgb = DARK_GRAY
    doc.add_paragraph().paragraph_format.space_after = Pt(3)


def read_rel(rel_path):
    return (LAB8_DIR / rel_path).read_text(encoding="utf-8")


def build_docx():
    doc = Document()
    configure_styles(doc)
    add_page_number_footer(doc)

    # ==================== COVER PAGE ====================
    p_uni = doc.add_paragraph()
    p_uni.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_uni.paragraph_format.space_before = Pt(24)
    ru = p_uni.add_run("DIGITAL SYSTEM DESIGN LABORATORY\n")
    ru.bold = True
    ru.font.size = Pt(14)
    ru.font.color.rgb = NAVY

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(10)
    p_title.paragraph_format.space_after = Pt(8)
    rt = p_title.add_run("LAB 5 REPORT\nSINGLE-CYCLE MIPS MICROPROCESSOR DESIGN\nUSING VERILOG ON THE DE2-115 FPGA KIT")
    rt.bold = True
    rt.font.size = Pt(19)
    rt.font.color.rgb = NAVY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rs = p_sub.add_run(
        "Building Blocks • Two-Level Controller • Step-by-Step Datapath • Golden-Model Self-Checking Verification\n"
        "Quartus Prime Cyclone IV E Implementation • ISA Extensions (bne, ori) • Bonus Extensions (andi, slti, jal, jr)"
    )
    rs.italic = True
    rs.font.size = Pt(10)
    rs.font.color.rgb = MUTED

    add_styled_table(
        doc,
        "Table 0.1. Student & Administrative Identification (Confirm Lab 5 vs. Starter 'Lab 8' Label with TA).",
        ["Field", "Value / Entry"],
        [
            ["Course / Assignment", "Digital System Design Laboratory — Lab 5 (Starter HDL Namespace: lab8)"],
            ["Target FPGA Board", "Terasic DE2-115 (Intel/Altera Cyclone IV E EP4CE115F29C7, CLOCK_50 = 50 MHz)"],
            ["Student Name", "[PENDING — Enter student full name]"],
            ["Student ID", "[PENDING — Enter student ID]"],
            ["Group / Bench", "[PENDING — Enter lab section / bench number]"],
            ["Submission Date", "[PENDING — Enter submission date]"],
            ["Naming Confirmation Note", "Manual is titled Lab 5 (Page 1) while starter files use lab8/ and lab8_top. Confirm cover label with TA."],
        ],
        col_widths=[2.3, 4.5],
    )

    add_styled_table(
        doc,
        "Table 0.2. Laboratory Checkpoint Sign-Off Record (TA Signatures Left Blank per Lab Rules).",
        ["Checkpoint", "Experiment & Required Demonstration", "Automated Verification Status", "TA Signature / Time"],
        [
            ["CP1", "Ex1: All 9 unit testbenches PASS; explain signed slt overflow (80000000 < 1)", "9/9 PASS (Questa 2024.3 & Icarus 12.0)", ""],
            ["CP2", "Ex2: tb_controller PASS (11 rows); explain lw = 101001000 bits", "11/11 PASS (0 errors)", ""],
            ["CP3", "Ex3: Step A tb_fetch + Steps B, C, D programs PASS; trace lw wires", "4/4 PASS (10, 11, 11, 46 cycles)", ""],
            ["CP4", "Ex4: tb_top_manual writes 7 to addr 84; memfile (16) & fib (119) PASS", "3/3 PASS ($s0 = 0x3DB)", ""],
            ["CP5", "Ex5: Quartus Fmax > 50 MHz; tb_lab8_top PASS; DE2-115 step & Fibonacci", "Sim, Quartus (50.28 MHz) & DE2-115 Board PASS (Reset, Step PC=4, PASS LEDG[0], fib $s0=0x3DB)", ""],
            ["CP6", "Ex6: bne & ori tests + memfile regression PASS; ori zero-ext explained", "Sim, Quartus (50.89 MHz) & DE2-115 Board PASS (Mem[84]=0x0F, Mem[88]=0x80F1)", ""],
        ],
        col_widths=[0.9, 2.7, 1.9, 1.3],
    )
    doc.add_page_break()

    # ==================== SECTION 1: OBJECTIVES, TOOLS, ARCHITECTURE ====================
    doc.add_heading("1. Objectives, Verified Environment, and Processor Architecture", level=1)
    add_p(
        doc,
        "The objective of Lab 5 is to design, verify, synthesize, and extend the complete 32-bit Harris & Harris "
        "single-cycle MIPS microprocessor in Verilog HDL targeting the Terasic DE2-115 FPGA platform. Rather than "
        "constructing an opaque monolithic CPU, the design is built and verified bottom-up across six structured "
        "experiments—from leaf combinational/sequential building blocks (Experiment 1) and the two-level combinational "
        "controller (Experiment 2), through four incremental datapath stages (Experiment 3) and golden-model cycle-accurate "
        "processor verification (Experiment 4), to synchronous clock-enabled FPGA synthesis and timing closure at 50 MHz "
        "(Experiment 5), backward-compatible ISA extension with bne and ori (Experiment 6), and two additional bonus ISA "
        "extensions (andi/slti and jal/jr). Table 1.1 summarizes the complete instruction set implemented across all tiers."
    )

    add_styled_table(
        doc,
        "Table 1.1. Complete Instruction Set Summary Across Base (Ex1–Ex5), Extended (Ex6), and Bonus Tiers.",
        ["Tier", "Category", "Instructions", "Architectural Semantics (RTL Operation)"],
        [
            ["Base (Ex1–Ex5)", "R-type ALU", "add, sub, and, or, slt", "R[rd] <- R[rs] op R[rt] (slt signed with overflow correction N ^ V)"],
            ["Base (Ex1–Ex5)", "I-type Arithmetic", "addi", "R[rt] <- R[rs] + SignExt(imm16)"],
            ["Base (Ex1–Ex5)", "Data Memory", "lw, sw", "Addr = R[rs] + SignExt(imm16); lw: R[rt] <- Mem[Addr]; sw: Mem[Addr] <- R[rt]"],
            ["Base (Ex1–Ex5)", "Conditional Branch", "beq", "if (R[rs] == R[rt]) PC <- (PC + 4) + (SignExt(imm16) << 2)"],
            ["Base (Ex1–Ex5)", "Unconditional Jump", "j", "PC <- {(PC + 4)[31:28], instr[25:0], 2'b00}"],
            ["Experiment 6", "Branch / Logical Imm", "bne, ori", "bne: branch if R[rs] != R[rt]; ori: R[rt] <- R[rs] | ZeroExt(imm16)"],
            ["Bonus 1", "Immediate ALU", "andi, slti", "andi: R[rt] <- R[rs] & ZeroExt(imm16); slti: R[rt] <- (R[rs] <s SignExt(imm16))"],
            ["Bonus 3", "Subroutine Call/Ret", "jal, jr", "jal: R[31] <- PC + 4, PC <- JumpAddr; jr: PC <- R[rs] (funct = 0x08)"],
        ],
        col_widths=[1.15, 1.25, 1.35, 3.15],
        mono_cols=[2],
    )

    add_p(
        doc,
        "Every software and hardware tool reported in Table 1.2 was directly probed on the laboratory workstation "
        "prior to simulation and synthesis. No unverified tool execution or synthetic waveform image is claimed anywhere in this report."
    )

    add_styled_table(
        doc,
        "Table 1.2. Directly Probed Workstation Hardware & Software Toolchain.",
        ["Tool / Platform", "Verified Version & Build", "Executable Path / Hardware Status"],
        [
            ["Host Operating System", "Windows 11 (10.0.26300-SP0)", "64-bit x86_64 workstation"],
            ["Quartus Prime Lite", "Version 24.1std.0 Build 1077 (03/04/2025 SC Lite)", "C:/altera_lite/24.1std/quartus/bin64 (Cyclone IV E DB: 158 parts)"],
            ["QuestaSim FPGA Edition", "Questa Intel Starter FPGA Edition-64 2024.3 (2024.09)", "C:/altera_lite/24.1std/questa_fse/win64 (License verified active)"],
            ["Icarus Verilog & GTKWave", "Icarus Verilog 12.0 (devel) / GTKWave v3.3.100", "C:/Users/ADMIN/iverilog12/bin/iverilog.exe (-g2005 -Wall, 0 warnings)"],
            ["Python Golden Assembler/ISS", "Python 3.14.7 (prog/mipsasm.py)", "C:/Users/ADMIN/AppData/Local/Programs/Python/Python314/python.exe"],
            ["DE2-115 Pin Table & JTAG", "EP4CE115F29C7 (106/106 lab8_top scalar pins matched)", "DE2_115_pin_assignments.csv verified; programmed & tested via USB-Blaster on physical DE2-115"],
        ],
        col_widths=[1.6, 2.3, 3.0],
        mono_cols=[2],
    )

    doc.add_heading("1.1 Microarchitecture & Coding Rules (R1–R8) Compliance", level=2)
    add_p(
        doc,
        "The design preserves the exact module hierarchy of the starter pack: top.v (simulation harness with en = 1'b1) "
        "and lab8_top.v (DE2-115 wrapper with single-clock enable en) instantiate mips.v (controller + datapath), "
        "64x32 combinational instruction ROM(s) (imem.v), and a 64x32 dual-read-port data RAM (dmem.v). All modules obey "
        "strict synthesizable Verilog rules: (1) every module instantiation uses explicit named port connections; "
        "(2) every combinational always @(*) block assigns all outputs across complete branches and default clauses (0 inferred latches "
        "verified by Quartus Warning 10240 audit); (3) all sequential state runs on a single un-gated 50 MHz clock (CLOCK_50) "
        "qualified by synchronous clock enable en; and (4) padded 64-word .dat and 512-line _trace.tv files are always sourced "
        "from lab8/prog/ rather than the legacy unpadded files in lab8/sim/."
    )

    # ==================== SECTION 2: PRE-LAB QUESTIONS ====================
    doc.add_heading("2. Pre-Lab Questions — Solutions and Explanations", level=1)

    add_p(doc, " Translate addi $7, $3, -9, or $4, $7, $2, sw $7, 68($3), and beq $4, $0, around (where around is two instructions after the beq) into hexadecimal machine code and check against Table 17.", bold_prefix="Pre-Lab Q1.")
    add_styled_table(
        doc,
        "Table 2.1. Bit-Field Machine Code Translation for Pre-Lab Question 1 (Verified Against Table 17).",
        ["Assembly Instruction", "Fmt", "Binary Field Breakdown (31..0)", "Hex Code", "Table 17 Match"],
        [
            ["addi $7, $3, -9", "I", "op=001000 | rs=00011($3) | rt=00111($7) | imm=1111_1111_1111_0111 (-9)", "0x2067FFF7", "Addr 0x08: 2067fff7"],
            ["or $4, $7, $2", "R", "op=000000 | rs=00111($7) | rt=00010($2) | rd=00100($4) | sh=00000 | fn=100101", "0x00E22025", "Addr 0x0c: 00e22025"],
            ["sw $7, 68($3)", "I", "op=101011 | rs=00011($3) | rt=00111($7) | imm=0000_0000_0100_0100 (+68)", "0xAC670044", "Addr 0x34: ac670044"],
            ["beq $4, $0, around", "I", "op=000100 | rs=00100($4) | rt=00000($0) | imm=0000_0000_0000_0001 (+1)", "0x10800001", "Addr 0x20: 10800001"],
        ],
        col_widths=[1.45, 0.4, 2.85, 0.95, 1.25],
        mono_cols=[0, 2, 3, 4],
    )

    add_p(doc, " Complete the main-decoder truth table (Table 8).", bold_prefix="Pre-Lab Q2.")
    add_p(doc, "The complete 6-instruction truth table is given in Table 4.1 (Experiment 2), mapping R-type (000000 -> 110000010), lw (100011 -> 101001000), sw (101011 -> 0X101X000 -> 001010000), beq (000100 -> 0X010X001 -> 000100001), addi (001000 -> 101000000), and j (000010 -> 0XXX0X1XX -> 000000100).")

    add_p(doc, " List every control signal for lw $2, 80($0) and trace its active datapath.", bold_prefix="Pre-Lab Q3.")
    add_p(
        doc,
        "For lw $2, 80($0) (machine word 0x8C020050 at PC = 0x38): RegWrite = 1, RegDst = 0 (selects rt = $2), "
        "ALUSrc = 1 (selects SignImm = 0x00000050), Branch = 0, MemWrite = 0, MemtoReg = 1 (selects ReadData), "
        "Jump = 0, ALUOp = 00 -> ALUControl = 010 (add), and PCSrc = Branch & Zero = 0. As illustrated in Figure 5.3 "
        "(Section 5), the active path flows through pcreg -> imem -> regfile(ra1=$0 -> srca=0) & signext(0x0050 -> signimm) "
        "-> srcbmux(1) -> alu(0 + 80 = 80) -> dmem(a[7:2]=20 -> readdata=7) -> resmux(1 -> result=7) -> regfile(wa3=$2, wd3=7), "
        "while pcadd1 computes PC + 4 = 0x3C through pcbrmux(0) and pcmux(0) back into pcreg."
    )

    add_p(doc, " Why does beq subtract, and what is the target address for a beq at 0x20 with immediate 1?", bold_prefix="Pre-Lab Q4.")
    add_p(
        doc,
        "Two 32-bit values R[rs] and R[rt] are bit-for-bit equal if and only if their difference R[rs] - R[rt] == 0. "
        "By driving ALUSrc = 0 and ALUControl = 110 (subtract), the ALU asserts zero = (result == 32'b0) exactly when "
        "R[rs] == R[rt], enabling pcsrc = branch & zero. Because MIPS branch offsets count 32-bit words relative to PC + 4, "
        "a beq at PC = 0x20 with immediate +1 computes: PC + 4 = 0x24, SignImm << 2 = 1 * 4 = 0x04, and Target = 0x24 + 0x04 = 0x28."
    )

    add_p(doc, " Which byte-address bits select a word in the 64-word data memory, and what happens with address 0x57?", bold_prefix="Pre-Lab Q5.")
    add_p(
        doc,
        "With 64 = 2^6 words of 4 = 2^2 bytes each, bits a[7:2] select the word index (0..63, byte addresses 0x00..0xFC). "
        "In dmem.v (RAM[a[7:2]]), bits a[1:0] (byte offset within a word) and a[31:8] are ignored with no alignment exception trap. "
        "For unaligned address 0x57 = 8'b0101_0111 (87 decimal), a[7:2] = 6'b010101 = 21 (21 * 4 = 84 = 0x54) and a[1:0] = 2'b11 "
        "is discarded; thus 0x57 silently reads or writes the aligned 32-bit word 21 at byte address 0x54 (mem[84])."
    )

    add_p(doc, " Predict the first eight executed instructions of memfile.asm.", bold_prefix="Pre-Lab Q6.")
    add_styled_table(
        doc,
        "Table 2.2. Predicted First Eight Cycles of memfile.asm (Verified Against Table 18 and ex4_tb_top_manual.log).",
        ["Cycle", "PC (hex)", "Machine Word", "Assembly Instruction", "Register Write", "Memory Write"],
        [
            ["0", "0x00", "20020005", "addi $2, $0, 5", "$2 = 5 (0x00000005)", "None"],
            ["1", "0x04", "2003000c", "addi $3, $0, 12", "$3 = 12 (0x0000000c)", "None"],
            ["2", "0x08", "2067fff7", "addi $7, $3, -9", "$7 = 12 - 9 = 3 (0x00000003)", "None"],
            ["3", "0x0c", "00e22025", "or $4, $7, $2", "$4 = 3 | 5 = 7 (0x00000007)", "None"],
            ["4", "0x10", "00642824", "and $5, $3, $4", "$5 = 12 & 7 = 4 (0x00000004)", "None"],
            ["5", "0x14", "00a42820", "add $5, $5, $4", "$5 = 4 + 7 = 11 (0x0000000b)", "None"],
            ["6", "0x18", "10a7000a", "beq $5, $7, end", "None (11 != 3 -> not taken)", "None"],
            ["7", "0x1c", "0064202a", "slt $4, $3, $4", "$4 = (12 < 7) = 0 (0x00000000)", "None"],
        ],
        col_widths=[0.6, 0.75, 1.0, 1.65, 1.85, 1.05],
        mono_cols=[1, 2, 3],
    )

    # ==================== SECTION 3: EXPERIMENT 1 ====================
    doc.add_heading("3. Experiment 1: Building Blocks and Unit Testbenches (CP1)", level=1)
    add_p(
        doc,
        "In Experiment 1, all leaf datapath, memory, and decoder modules were inspected and completed. Starter modules "
        "mux2.v, adder.v, sl2.v, signext.v, flopr.v, flopenr.v, imem.v, and dmem.v were verified complete, while regfile.v "
        "and alu.v (along with maindec.v and aludec.v, detailed in Section 4) were implemented from their specifications."
    )
    add_code_block(doc, "Listing 3.1 — Completed 3-Read-Port, 1-Write-Port Register File (lab8/rtl/regfile.v)", read_rel("rtl/regfile.v"))
    add_code_block(doc, "Listing 3.2 — Completed 32-Bit ALU with Signed Overflow Correction for slt (lab8/rtl/alu.v)", read_rel("rtl/alu.v"))

    doc.add_heading("3.1 Signed slt Overflow Correction Analysis (0x80000000 < 0x00000001 and Vectors #14–#15)", level=2)
    add_p(
        doc,
        "When alucontrol = 3'b111 (slt), the ALU computes sum = a + ~b + 1 = a - b. Without overflow correction, "
        "taking sum[31] fails whenever a - b overflows 32-bit signed two's-complement range [-2^31, 2^31 - 1]. "
        "Consider a = 0x80000000 (-2,147,483,648, a[31]=1) and b = 0x00000001 (+1, b[31]=0): mathematically -2^31 < +1 is TRUE (1), "
        "yet 0x80000000 + 0xFFFFFFFE + 1 = 0x7FFFFFFF (+2,147,483,647) wraps around to a positive result (sum[31] = 0). "
        "Signed subtraction overflow occurs iff a and b have opposite signs (a[31] ^ b[31] == 1) and the difference sum has "
        "the opposite sign from a (a[31] ^ sum[31] == 1): ovf = (a[31] ^ b[31]) & (a[31] ^ sum[31]) = 1 & 1 = 1. "
        "XORing the sign with overflow yields sum[31] ^ ovf = 0 ^ 1 = 1 (result = 0x00000001, zero = 0). "
        "(Note: Manual Page 10's illustrative comment '7_80000000_00000001_00000001_1' has a minor typographic '_1' in the "
        "zero column, whereas result = 1 requires zero = 0; actual tb/alu.tv tests overflow properly in Vector #14: "
        "7_80000000_7FFFFFFF_00000001_0 and Vector #15: 7_7FFFFFFF_80000000_00000000_1.)"
    )

    add_styled_table(
        doc,
        "Table 3.1. Experiment 1 Unit Testbench Results (Matches Manual Table 6; Verified in QuestaSim 2024.3 & Icarus 12.0).",
        ["Testbench", "DUT Module(s)", "Verification Technique", "Expected Summary", "Observed Transcript Output"],
        [
            ["tb_mux2", "mux2 #(4)", "Exhaustive (2^9 = 512 cases)", "512 tests, 0 errors -> PASS", "mux2: 512 tests, 0 errors -> PASS"],
            ["tb_adder", "adder", "4 corner + 1000 random sums", "1004 tests, 0 errors -> PASS", "adder: 1004 tests, 0 errors -> PASS"],
            ["tb_signext", "signext, sl2", "5 directed 16-bit vectors", "0 errors -> PASS", "signext/sl2: 0 errors -> PASS"],
            ["tb_flopenr", "flopr, flopenr", "Async reset + en=0 hold @ 35ns", "0 errors -> PASS", "flopr/flopenr: 0 errors -> PASS"],
            ["tb_regfile", "regfile", "Write/read all 32 x 3 ports, $0, we3=0", "0 errors -> PASS", "regfile: 0 errors -> PASS"],
            ["tb_alu", "alu", "16 vectors from alu.tv (incl. ovf)", "16 vectors, 0 errors -> PASS", "alu: 16 vectors, 0 errors -> PASS"],
            ["tb_aludec", "aludec", "All 7 Table 9 truth-table rows", "0 errors -> PASS", "aludec: 0 errors -> PASS"],
            ["tb_maindec", "maindec", "All 6 Table 8 opcodes (x-masked)", "0 errors -> PASS", "maindec: 0 errors -> PASS"],
            ["tb_mem", "imem, dmem", "18 ROM words + dual-port RAM R/W", "0 errors -> PASS", "dmem: 0 errors -> PASS (18 words match)"],
        ],
        col_widths=[1.0, 1.05, 1.65, 1.55, 1.65],
        mono_cols=[0, 1, 4],
    )

    add_figure(doc, WF_DIR / "WF01_multiplexers.png", "Figure 3.1. QuestaSim GUI Waveform: Parameterized Multiplexers (mux3 / mux4, 4-bit and 32-bit Selection Verification).", width_in=6.5)
    add_figure(doc, WF_DIR / "WF02_signext_sl2.png", "Figure 3.2. QuestaSim GUI Waveform: 16-to-32-Bit Sign Extension (signext) and Shift-Left-2 (sl2).", width_in=6.5)
    add_figure(doc, WF_DIR / "WF02b_adder.png", "Figure 3.3. QuestaSim GUI Waveform: 32-Bit Adder Corner and Carry Cases (tb_adder, 0 errors).", width_in=6.5)
    add_figure(doc, WF_DIR / "WF03_alu.png", "Figure 3.4. QuestaSim GUI Waveform: 32-Bit ALU 16-Vector Verification (alu.tv, Including Signed SLT Overflow Vectors #14 and #15).", width_in=6.5)
    add_figure(doc, WF_DIR / "WF04_regfile.png", "Figure 3.5. QuestaSim GUI Waveform: 32x32 Register File Synchronous Writes, 3-Port Async Reads, and WE3=0 Hold (tb_regfile).", width_in=6.5)
    add_figure(doc, WF_DIR / "WF05_memory.png", "Figure 3.6. QuestaSim GUI Waveform: Instruction ROM (imem) and 64-Word Data RAM (dmem) (tb_mem).", width_in=6.5)

    doc.add_heading("3.2 Answers to Experiment 1 Report Questions", level=2)
    add_bullet(
        doc,
        "Ex1 Q1 (Isolated Bug Experiment — Lecture 9 slt without ovf): ",
        "An isolated copy of alu.v with result = {31'b0, sum[31]}; was compiled and run (log: simulation/questa/logs/bug_exp1_alu_slt_no_ovf.log). "
        "In tb_alu, 2 of 16 vectors failed: Vector #14 (ctl=111, a=80000000, b=7fffffff -> got 00000000 z=1, expected 00000001 z=0) and "
        "Vector #15 (ctl=111, a=7fffffff, b=80000000 -> got 00000001 z=0, expected 00000000 z=1). However, running the full processor on "
        "memfile.asm STILL PASSED ('memfile: 16 instructions checked, 0 errors -> PASS') because memfile.asm only executes slt on small "
        "positive integers (12 < 7 and 3 < 5) that never overflow subtraction. This proves that full-system integration programs can miss "
        "arithmetic corner-case bugs that targeted unit testbenches immediately expose."
    )
    add_bullet(
        doc,
        "Ex1 Q2 (Clocked write vs. combinational read in regfile): ",
        "In a single-cycle CPU, an instruction must be fetched, read its source registers, pass through the ALU (and data memory for lw), "
        "and present its result back to the register file within a single clock period. Combinational reads allow source operands srca and rd2 "
        "to emerge immediately after imem outputs instr, whereas clocking the write at the rising edge at the end of the cycle prevents race "
        "conditions/combinational feedback loops (e.g., add $5, $5, $4 reading and overwriting $5 in the same cycle). If reads were clocked, "
        "operands would not appear until the next clock edge, requiring a multi-cycle or pipelined microarchitecture."
    )
    add_bullet(
        doc,
        "Ex1 Q3 (Storage bit counts vs. Quartus synthesis report): ",
        "Architecturally: regfile holds 32 x 32 = 1,024 bits (992 physical storage bits since $0 is hardwired to 0), imem holds 64 x 32 = 2,048 "
        "ROM bits (two ROM instances im0 and im1 on lab8_top = 4,096 ROM bits), and dmem holds 64 x 32 = 2,048 RAM bits. In Experiment 5's Quartus "
        "Fitter report, Total memory bits = 0 / 3,981,312 (0 M9K blocks) and Dedicated logic registers = 3,187 because Cyclone IV E M9K SRAM blocks "
        "require synchronous (clocked) read ports, forcing Quartus to implement the asynchronous-read regfile (992 FFs) and dmem (2,048 FFs) out of "
        "3,040 flip-flops plus LUT read/write multiplexers (and 147 FFs for PC, counters, synchronizers, and fanout replication)."
    )
    add_bullet(
        doc,
        "Ex1 Q4 (Computing zero from result vs. sum): ",
        "Computing zero = (result == 32'b0) reflects the true ALU output across all operations (AND, OR, ADD, SUB, SLT), which tb_alu verifies on "
        "every vector. If zero were computed from (sum == 32'b0), beq (and bne) would STILL work because branches force alucontrol = 3'b110 (subtract), "
        "for which result == sum. However, the zero flag would become incorrect for logical AND, logical OR, and overflowed SLT operations."
    )

    # ==================== SECTION 4: EXPERIMENT 2 ====================
    doc.add_heading("4. Experiment 2: The Two-Level Combinational Controller (CP2)", level=1)
    add_p(
        doc,
        "The single-cycle controller partitions instruction decoding into maindec.v (mapping 6-bit op to 7 datapath control signals "
        "plus 2-bit aluop) and aludec.v (mapping aluop and 6-bit funct to 3-bit alucontrol), combined with a single AND gate "
        "pcsrc = branch & zero in controller.v."
    )

    add_styled_table(
        doc,
        "Table 4.1. Main Decoder Truth Table (Manual Table 8; Don't-Cares X Assigned 0 in Verilog).",
        ["Instruction", "op[5:0]", "RegWrite", "RegDst", "ALUSrc", "Branch", "MemWrite", "MemtoReg", "Jump", "ALUOp", "9-Bit controls"],
        [
            ["R-type", "000000", "1", "1", "0", "0", "0", "0", "0", "10", "9'b110000010"],
            ["lw", "100011", "1", "0", "1", "0", "0", "1", "0", "00", "9'b101001000"],
            ["sw", "101011", "0", "X (0)", "1", "0", "1", "X (0)", "0", "00", "9'b001010000"],
            ["beq", "000100", "0", "X (0)", "0", "1", "0", "X (0)", "0", "01", "9'b000100001"],
            ["addi", "001000", "1", "0", "1", "0", "0", "0", "0", "00", "9'b101000000"],
            ["j", "000010", "0", "X (0)", "X (0)", "X (0)", "0", "X (0)", "1", "XX (00)", "9'b000000100"],
            ["default", "other", "x", "x", "x", "x", "x", "x", "x", "xx", "9'bxxxxxxxxx"],
        ],
        col_widths=[0.85, 0.65, 0.6, 0.55, 0.55, 0.55, 0.6, 0.6, 0.5, 0.55, 0.9],
        mono_cols=[1, 9, 10],
    )

    add_styled_table(
        doc,
        "Table 4.2. ALU Decoder Truth Table (Manual Table 9).",
        ["ALUOp[1:0]", "funct[5:0]", "Instruction(s)", "ALUControl[2:0]", "ALU Operation"],
        [
            ["00", "XXXXXX", "lw, sw, addi", "010", "Add (base + offset / immediate)"],
            ["01", "XXXXXX", "beq", "110", "Subtract (equality test a - b == 0)"],
            ["10", "100000 (0x20)", "add (R-type)", "010", "Add (a + b)"],
            ["10", "100010 (0x22)", "sub (R-type)", "110", "Subtract (a - b)"],
            ["10", "100100 (0x24)", "and (R-type)", "000", "Bitwise AND (a & b)"],
            ["10", "100101 (0x25)", "or  (R-type)", "001", "Bitwise OR (a | b)"],
            ["10", "101010 (0x2A)", "slt (R-type)", "111", "Signed Set Less Than ((a < b) ? 1 : 0)"],
        ],
        col_widths=[0.9, 1.2, 1.35, 1.1, 2.35],
        mono_cols=[0, 1, 3],
    )

    add_code_block(doc, "Listing 4.1 — Main Decoder, ALU Decoder, and Top Controller (rtl/maindec.v, rtl/aludec.v, rtl/controller.v)",
                   read_rel("rtl/maindec.v") + "\n\n" + read_rel("rtl/aludec.v") + "\n\n" + read_rel("rtl/controller.v"))

    add_styled_table(
        doc,
        "Table 4.3. Observed Output of tb_controller (Matches Manual Table 10; Log: ex2_tb_controller.log).",
        ["Instr", "Zero", "RegW", "RegDst", "ALUSrc", "MemW", "M2R", "Jump", "PCSrc", "ALUCtl", "Status"],
        [
            ["add", "0", "1", "1", "0", "0", "0", "0", "0", "010", "ok"],
            ["sub", "0", "1", "1", "0", "0", "0", "0", "0", "110", "ok"],
            ["and", "0", "1", "1", "0", "0", "0", "0", "0", "000", "ok"],
            ["or",  "0", "1", "1", "0", "0", "0", "0", "0", "001", "ok"],
            ["slt", "0", "1", "1", "0", "0", "0", "0", "0", "111", "ok"],
            ["addi","0", "1", "0", "1", "0", "0", "0", "0", "010", "ok"],
            ["lw",  "0", "1", "0", "1", "0", "1", "0", "0", "010", "ok"],
            ["sw",  "0", "0", "0", "1", "1", "0", "0", "0", "010", "ok"],
            ["beq", "0", "0", "0", "0", "0", "0", "0", "0", "110", "ok"],
            ["beq", "1", "0", "0", "0", "0", "0", "0", "1", "110", "ok"],
            ["j",   "0", "0", "0", "0", "0", "0", "1", "0", "010", "ok (11/11 PASS)"],
        ],
        col_widths=[0.65, 0.5, 0.55, 0.6, 0.6, 0.55, 0.5, 0.55, 0.55, 0.65, 1.2],
        mono_cols=[0, 9],
    )

    add_figure(doc, WF_DIR / "WF06_controller.png", "Figure 4.1. QuestaSim GUI Waveform: Single-Cycle Controller Truth-Table Verification (tb_controller, 11 Rows, PCSrc=1 at 9.5 ns on beq Taken).", width_in=6.5)

    doc.add_heading("4.1 Answers to Experiment 2 Report Questions", level=2)
    add_bullet(
        doc,
        "Ex2 Q1 (Don't-cares on RegDst/MemtoReg vs. RegWrite/MemWrite): ",
        "RegDst and MemtoReg only control multiplexer select lines feeding the register file's write address (wa3) and write data (wd3). "
        "During sw and beq, RegWrite = 0 disables register writes completely, so whatever wa3 or wd3 value those multiplexers select is "
        "discarded—making RegDst and MemtoReg safe don't-cares (X). By contrast, RegWrite and MemWrite are architectural state-write enables: "
        "setting either to X (or 1) during beq or sw would corrupt a register or overwrite data memory."
    )
    add_bullet(
        doc,
        "Ex2 Q2 (Why maindec cannot generate ALUControl from op alone): ",
        "All R-type instructions (add, sub, and, or, slt) share the exact same 6-bit opcode op = 6'b000000 and distinguish their operation "
        "solely in bits instr[5:0] (funct). Thus op alone lacks the information to choose among 010, 110, 000, 001, and 111; folding funct "
        "directly into a single flat decoder would require a 12-bit input table (2^12 = 4,096 minterms) instead of two tiny 6-row and 7-row decoders."
    )
    add_bullet(
        doc,
        "Ex2 Q3 (Full 64-opcode table size and unknown-opcode behavior): ",
        "Supporting all 6-bit opcodes would require up to 2^6 = 64 rows in maindec (with opcode 000000 further dispatching up to 64 funct codes). "
        "Today, an unknown opcode hits default: controls = 9'bxxxxxxxxx;: in simulation, red x values immediately propagate onto regwrite, memwrite, "
        "and pcnext (causing tb_top to halt with an explicit error on that exact cycle, as seen on Cycle 7 of lab6_prog1 on the base CPU); in FPGA "
        "hardware synthesis, Quartus treats x assignments as don't-care logic minimization freedom, so executing an illegal opcode produces "
        "unpredictable synthesized control bits."
    )

    # ==================== SECTION 5: EXPERIMENT 3 ====================
    doc.add_heading("5. Experiment 3: The Datapath, Built Step by Step (CP3)", level=1)
    add_p(
        doc,
        "Experiment 3 assembles the single-cycle datapath in four progressive stages—Step A (Instruction Fetch), Step B "
        "(Register File, Sign Extension, and ALU), Step C (Data Memory Writeback Mux), and Step D (Branch and Jump Next-PC Logic)—"
        "verifying each stage with a dedicated test program that exercises only the instructions supported up to that stage."
    )

    add_figure(doc, FIG_DIR / "fig_ex3a_fetch_active.png", "Figure 5.1. Experiment 3 (Step A) Block Diagram: Active Signal Path for Sequential Instruction Fetch.")
    add_figure(doc, FIG_DIR / "fig_ex3b_rtype_active.png", "Figure 5.2. Experiment 3 (Step B) Block Diagram: Active Signal Path for R-Type ALU Execution.")
    add_figure(doc, FIG_DIR / "fig_ex3c_lw_active.png", "Figure 5.3. Pre-Lab Q3 & Experiment 3 (Step C) Block Diagram: Active Critical Path for lw $2, 80($0).")
    add_figure(doc, FIG_DIR / "fig_ex3d_beq_active.png", "Figure 5.4. Experiment 3 (Step D) Block Diagram: Active Signal Path for Taken Branch (beq).")

    add_code_block(doc, "Listing 5.1 — Complete Single-Cycle Datapath with Clock Enable and Debug Read Port (lab8/rtl/datapath.v)", read_rel("rtl/datapath.v"))

    add_styled_table(
        doc,
        "Table 5.1. Observed Output of Step A Fetch Testbench tb_fetch (Matches Manual Table 12; Log: ex3a_tb_fetch.log).",
        ["Cycle", "reset", "pc (hex)", "instr (hex)", "Decoded Assembly (memfile.lst)", "Verification"],
        [
            ["0", "1", "00000000", "20020005", "(reset active: PC held at 0)", "Matches Table 12"],
            ["1", "1", "00000000", "20020005", "(reset active: PC held at 0)", "Matches Table 12"],
            ["2", "0", "00000000", "20020005", "addi $2, $0, 5", "Matches Table 12"],
            ["3", "0", "00000004", "2003000c", "addi $3, $0, 12", "Matches Table 12"],
            ["4", "0", "00000008", "2067fff7", "addi $7, $3, -9", "Matches Table 12"],
            ["5", "0", "0000000c", "00e22025", "or $4, $7, $2", "Matches Table 12"],
            ["6", "0", "00000010", "00642824", "and $5, $3, $4", "Matches Table 12"],
            ["7", "0", "00000014", "00a42820", "add $5, $5, $4", "Matches Table 12"],
            ["8", "0", "00000018", "10a7000a", "beq $5, $7, end", "Matches Table 12"],
            ["9", "0", "0000001c", "0064202a", "slt $4, $3, $4", "Matches Table 12"],
        ],
        col_widths=[0.55, 0.55, 1.0, 1.05, 2.25, 1.5],
        mono_cols=[2, 3, 4],
    )

    add_figure(doc, WF_DIR / "WF07_datapath.png", "Figure 5.5. QuestaSim GUI Waveform: Complete Single-Cycle Datapath Signal Flow (PC, PCPlus4, PCBranch, PCNext, Instr, SrcA/SrcB, ALUResult, WriteReg, Result on memfile.asm).", width_in=6.5)

    add_styled_table(
        doc,
        "Table 5.2. Experiment 3 Step-by-Step Verification Summary (Matches Manual Table 16).",
        ["Step", "Testbench & Program", "Expected Result", "Observed QuestaSim / Icarus Output", "Status"],
        [
            ["A", "tb_fetch (memfile.dat)", "10 cycles matching Table 12", "PC: 0, 0, 0, 4, 8, c, 10, 14, 18, 1c (exact match)", "PASS"],
            ["B", "tb_top (PROG=prog_b_alu)", "11 instructions checked, 0 errors", "prog_b_alu: 11 instructions checked, 0 errors -> PASS ($s2=0x57, $s3=0xffffffe9, $s4=1)", "PASS"],
            ["C", "tb_top (PROG=prog_c_mem)", "11 instructions checked, 0 errors", "prog_c_mem: 11 instructions checked, 0 errors -> PASS ($s5=mem[108]=0x84=132)", "PASS"],
            ["D", "tb_top (PROG=prog_d_branch)", "46 instructions checked, 0 errors", "prog_d_branch: 46 instructions checked, 0 errors -> PASS ($t0=mem[0]=0x37=55)", "PASS"],
        ],
        col_widths=[0.45, 1.65, 1.65, 2.45, 0.7],
        mono_cols=[1],
    )

    doc.add_heading("5.1 Answers to Experiment 3 Report Questions", level=2)
    add_bullet(
        doc,
        "Ex3 Q1 (Instructions using SignImm & essential negative immediates): ",
        "In the base ISA, addi (signed constant operand), lw and sw (signed byte displacement from base R[rs]), and beq (signed word offset "
        "from PC + 4) all use signimm (as do bne and slti in Ex6/Bonus). Negative immediates are essential for backward loop branches (e.g., "
        "bne $t2, $zero, loop in test_ext.asm with offset -3 = 0xFFFD), decrementing counters (addi $t2, $t2, -1 = 0xFFFF), and negative stack/frame "
        "offsets (sw $s5, -4($t0) at address 0x28 of prog_c_mem.asm)."
    )
    add_bullet(
        doc,
        "Ex3 Q2 (Why branch offsets shift left by 2 while lw/sw offsets do not): ",
        "All MIPS instructions are 4-byte aligned, so shifting a 16-bit branch offset left by 2 (multiplying by 4 via sl2) expands branch reach "
        "by 4x without wasting two constant zero bits in the encoding. Conversely, data memory offsets in lw/sw specify byte addresses directly "
        "so the general MIPS ISA (lb/lbu/lh/sb/sh alongside lw/sw) can address individual bytes and halfwords uniformly."
    )
    add_bullet(
        doc,
        "Ex3 Q3 (Addressable range of j vs. beq): ",
        "Jump (j) supplies a 26-bit word index shifted left by 2 ({(PC+4)[31:28], addr26, 2'b00}), spanning 2^28 bytes = 256 MB within the current "
        "256 MB aligned region of PC + 4. Conditional branch (beq) supplies a signed 16-bit word offset [-32,768, +32,767] words = "
        "[-131,072, +131,068] bytes (approx. +/-128 KB, a 256 KB window) relative to PC + 4."
    )
    add_bullet(
        doc,
        "Ex3 Q4 (Critical-path instances of lw in datapath.v): ",
        "In strict signal-propagation order (DDCA 7.3.4): (1) pcreg (flopenr PC clock-to-Q) -> (2) external imem (ROM read -> instr) -> "
        "(3) parallel decode/operand read through rf (regfile combinational read -> srca) and se + srcbmux (signext -> mux2 -> srcb; controller "
        "decoding runs in parallel) -> (4) alu (32-bit addition -> aluout) -> (5) external dmem (combinational RAM read -> readdata) -> "
        "(6) resmux (mux2 selecting readdata -> result) -> (7) rf setup time prior to the next rising clock edge."
    )

    # ==================== SECTION 6: EXPERIMENT 4 ====================
    doc.add_heading("6. Experiment 4: The Complete Single-Cycle Processor (CP4)", level=1)
    add_p(
        doc,
        "Experiment 4 integrates controller and datapath inside mips.v and connects imem and dmem in top.v. The processor "
        "was verified first by manual cycle-by-cycle inspection (tb_top_manual on memfile.asm, Table 6.1) and second by "
        "automatic self-checking comparison against the Python golden ISS (tb_top on memfile.asm and fib.asm, Table 6.2)."
    )

    add_styled_table(
        doc,
        "Table 6.1. Complete Manual Trace of memfile.asm from QuestaSim 2024.3 (Matches Manual Table 18; Log: ex4_tb_top_manual.log).",
        ["Cyc", "t (ns)", "PC", "Instr", "Assembly", "RegWrite / Reg / Value", "MemWrite / Addr / Data"],
        [
            ["0", "25", "00", "20020005", "addi $2, $0, 5", "1  |  $2  = 0x00000005 (5)", "0  |  5   |  00000005"],
            ["1", "35", "04", "2003000c", "addi $3, $0, 12", "1  |  $3  = 0x0000000c (12)", "0  |  12  |  xxxxxxxx"],
            ["2", "45", "08", "2067fff7", "addi $7, $3, -9", "1  |  $7  = 0x00000003 (3)", "0  |  3   |  xxxxxxxx"],
            ["3", "55", "0c", "00e22025", "or   $4, $7, $2", "1  |  $4  = 0x00000007 (7)", "0  |  7   |  00000005"],
            ["4", "65", "10", "00642824", "and  $5, $3, $4", "1  |  $5  = 0x00000004 (4)", "0  |  4   |  00000007"],
            ["5", "75", "14", "00a42820", "add  $5, $5, $4", "1  |  $5  = 0x0000000b (11)", "0  |  11  |  00000007"],
            ["6", "85", "18", "10a7000a", "beq  $5, $7, end", "0  |  (not taken: 11 != 3)", "0  |  8   |  00000003"],
            ["7", "95", "1c", "0064202a", "slt  $4, $3, $4", "1  |  $4  = 0x00000000 (0)", "0  |  0   |  00000007"],
            ["8", "105", "20", "10800001", "beq  $4, $0, around", "0  |  (TAKEN -> PC = 0x28)", "0  |  0   |  00000000"],
            ["9", "115", "28", "00e2202a", "slt  $4, $7, $2", "1  |  $4  = 0x00000001 (1)", "0  |  1   |  00000005"],
            ["10", "125", "2c", "00853820", "add  $7, $4, $5", "1  |  $7  = 0x0000000c (12)", "0  |  12  |  0000000b"],
            ["11", "135", "30", "00e23822", "sub  $7, $7, $2", "1  |  $7  = 0x00000007 (7)", "0  |  7   |  00000005"],
            ["12", "145", "34", "ac670044", "sw   $7, 68($3)", "0  |  -", "1  |  80  |  0x00000007"],
            ["13", "155", "38", "8c020050", "lw   $2, 80($0)", "1  |  $2  = 0x00000007 (7)", "0  |  80  |  00000005"],
            ["14", "165", "3c", "08000011", "j    end", "0  |  (JUMP -> PC = 0x44)", "0  |  0   |  00000000"],
            ["15", "175", "44", "ac020054", "sw   $2, 84($0)", "0  |  -", "1  |  84  |  0x00000007 (PASS)"],
        ],
        col_widths=[0.4, 0.45, 0.4, 0.85, 1.35, 1.75, 1.7],
        mono_cols=[2, 3, 4],
    )

    add_styled_table(
        doc,
        "Table 6.2. Experiment 4 Processor Verification Results (Matches Manual Table 20).",
        ["Test", "Expected Outcome", "Observed QuestaSim 2024.3 & Icarus 12.0 Output", "Status"],
        [
            ["tb_top_manual", "Table 18; Wrote 7 to address 84", "Wrote 7 to address 84 - compare with the expected value 7", "PASS"],
            ["tb_top (PROG=memfile)", "16 instructions checked, 0 errors", "memfile: 16 instructions checked, 0 errors -> PASS ($2=7,$3=c,$4=1,$5=b,$7=7)", "PASS"],
            ["tb_top (PROG=fib)", "119 instructions, 0 errors; $s0=0x3db", "fib: 119 instructions checked, 0 errors -> PASS ($16/$s0 = 0x000003db = 987)", "PASS"],
        ],
        col_widths=[1.45, 1.85, 2.95, 0.65],
        mono_cols=[0],
    )

    doc.add_heading("6.1 Detailed Waveform Walkthrough (WF07): Explaining lw and beq Cycle by Cycle", level=2)
    add_p(
        doc,
        "Table 6.3 extracts the exact internal datapath and control bus values sampled from our simulation of memfile.asm "
        "(log: simulation/questa/logs/waveform_values_memfile_and_exp6.log; QuestaSim database: WF07.wlf) across the six milestone cycles:"
    )

    add_styled_table(
        doc,
        "Table 6.3. Sampled Internal Datapath & Control Signal Values in WF07 (memfile.asm).",
        ["Signal", "Cyc 6 (85ns) beq NT", "Cyc 8 (105ns) beq T", "Cyc 12 (145ns) sw", "Cyc 13 (155ns) lw", "Cyc 14 (165ns) j", "Cyc 15 (175ns) sw"],
        [
            ["pc / instr", "18 / 10a7000a", "20 / 10800001", "34 / ac670044", "38 / 8c020050", "3c / 08000011", "44 / ac020054"],
            ["regwrite/regdst/alusrc", "0 / 0 / 0", "0 / 0 / 0", "0 / 0 / 1", "1 / 0 / 1", "0 / 0 / 0", "0 / 0 / 1"],
            ["branch/jump/pcsrc", "1 / 0 / 0", "1 / 0 / 1", "0 / 0 / 0", "0 / 0 / 0", "0 / 1 / 0", "0 / 0 / 0"],
            ["memwrite / memtoreg", "0 / 0", "0 / 0", "1 / 0", "0 / 1", "0 / 0", "1 / 0"],
            ["alucontrol / zero", "110 / 0", "110 / 1", "010 / 0", "010 / 0", "010 / 1", "010 / 0"],
            ["srca / srcb (hex)", "0000000b / 00000003", "00000000 / 00000000", "0000000c / 00000044", "00000000 / 00000050", "00000000 / 00000000", "00000000 / 00000054"],
            ["aluout (hex)", "00000008", "00000000", "00000050 (80)", "00000050 (80)", "00000000", "00000054 (84)"],
            ["writedata / readdata", "00000003 / 00000000", "00000000 / 00000000", "00000007 / 00000000", "00000005 / 00000007", "00000000 / 00000000", "00000007 / 00000000"],
            ["writereg / result", "7 (ignored) / 8", "0 (ignored) / 0", "7 (ignored) / 50", "$2 / 00000007", "0 (ignored) / 0", "2 (ignored) / 54"],
        ],
        col_widths=[1.25, 0.95, 0.95, 0.95, 0.95, 0.9, 0.95],
        mono_cols=[1, 2, 3, 4, 5, 6],
    )

    add_bullet(
        doc,
        "Detailed Waveform Walkthrough 1 — Load Word lw $2, 80($0) (Cycle 13, t = 150..160 ns, sampled at 155 ns): ",
        "At posedge clk (150 ns), pc transitions to 0x00000038 and imem outputs instr = 0x8C020050. The controller decodes op = 100011 to "
        "regwrite = 1, regdst = 0, alusrc = 1, memtoreg = 1, memwrite = 0, branch = 0, jump = 0, alucontrol = 010. Register $0 outputs "
        "srca = 0x00000000, while signext extends 16'h0050 to signimm = 0x00000050 (selected as srcb). The ALU computes aluout = 0x00000050 "
        "(byte address 80 = word 20, where Cycle 12 just stored 7). Data memory dmem outputs readdata = 0x00000007 combinationally; resmux "
        "(memtoreg = 1) drives result = 0x00000007, wrmux (regdst = 0) drives writereg = 5'd2, and at the 160 ns rising edge $2 latches 7."
    )
    add_bullet(
        doc,
        "Detailed Waveform Walkthrough 2 — Branch Equal beq Not-Taken (Cycle 6, 85 ns) vs. Taken (Cycle 8, 105 ns): ",
        "At Cycle 6 (PC = 0x18, instr = 0x10A7000A, beq $5, $7, end), branch = 1 and alucontrol = 110 (subtract), but srca = R[$5] = 0x0B "
        "and srcb = R[$7] = 0x03 give aluout = 0x08 != 0, so zero = 0, pcsrc = 1 & 0 = 0, and PC increments normally to 0x1C. Two cycles later "
        "at Cycle 8 (t = 100..110 ns, PC = 0x20, instr = 0x10800001, beq $4, $0, around), R[$4] was cleared to 0 by Cycle 7's slt: "
        "srca = 0x00000000, srcb = 0x00000000 -> aluout = 0x00000000 -> zero = 1 -> pcsrc = 1 & 1 = 1! In parallel, signimm = 0x00000001 shifts "
        "left by 2 to 0x00000004 and pcadd2 computes pcbranch = 0x24 + 0x04 = 0x28; pcbrmux selects 0x28, skipping 0x24 (addi $5, $0, 0) at 110 ns."
    )

    add_figure(doc, WF_DIR / "WF08_processor.png", "Figure 6.1. QuestaSim GUI Waveform: Complete Single-Cycle Processor Execution (memfile.asm, Cycles 0–15, SW mem[80]=7 at 145 ns and SW mem[84]=7 PASS at 175 ns).", width_in=6.5)

    doc.add_heading("6.2 Answers to Experiment 4 Report Questions", level=2)
    add_bullet(
        doc,
        "Ex4 Q1 (CPI and execution time of fib.asm at 50 MHz): ",
        "Because every instruction completes in exactly one enabled clock cycle without stalls or flushes, CPI = 1.00. At 50 MHz "
        "(T = 20.000 ns), fib.asm executes 119 dynamic instructions (including the terminating end: j end cycle checked by tb_top) in "
        "119 x 20 ns = 2,380 ns = 2.38 microseconds."
    )
    add_bullet(
        doc,
        "Ex4 Q2 (Isolated Bug Experiment — Swapping d0 and d1 of wrmux): ",
        "An isolated copy of datapath.v with wrmux inputs swapped (.d0(instr[15:11]), .d1(instr[20:16])) was simulated against both testbenches "
        "(log: simulation/questa/logs/bug_exp4_wrmux_swapped.log). In tb_top_manual, Cycles 0 and 1 silently wrote to $0 (instr[15:11] of "
        "0x20020005 is 00000), Cycle 2 wrote xxxxxxxx to $31 (bits [15:11] of -9 = 0xFFF7 are 11111), and at Cycle 6 beq $5, $7, end compared "
        "two unwritten x registers, turning PC into 000000XX and printing 34 lines of xxxxxxxx before ending in 'Timeout' at Cycle 40. By contrast, "
        "tb_top immediately flagged the exact root cause on Cycle 0: 'ERROR cycle 0 pc=00000000: write register = 00000000, expected 00000002'. "
        "Consulting Table 19 ('write register wrong -> RegDst or wrmux inputs swapped') locates the bug in seconds."
    )
    add_bullet(
        doc,
        "Ex4 Q3 (Why tb_top compares signals at the falling clock edge): ",
        "At posedge clk, pcreg, regfile, and dmem update simultaneously, launching a wave of combinational transitions across imem -> controller/rf "
        "-> alu -> dmem -> resmux. Sampling at negedge clk (5 ns into the 10 ns simulation period) guarantees all combinational signals for the "
        "current instruction have settled and are observed cleanly right before the next posedge clk commits state writes."
    )
    add_bullet(
        doc,
        "Ex4 Q4 (Errors a same-author golden model cannot detect): ",
        "When the golden ISS (mipsasm.py) and RTL are written by the same engineer, common-mode architectural misunderstandings—such as "
        "misinterpreting an ISA specification (e.g., computing branch targets from PC instead of PC + 4 in both models, using sign extension instead "
        "of zero extension for ori in both models, or omitting unaligned address exceptions in both models)—agree between golden trace and RTL and "
        "therefore escape detection unless cross-checked against an independent third-party MIPS reference."
    )

    # ==================== SECTION 7: EXPERIMENT 5 ====================
    doc.add_heading("7. Experiment 5: DE2-115 FPGA Top-Level, Quartus Synthesis & Timing Analysis (CP5)", level=1)
    add_p(
        doc,
        "Experiment 5 wraps the processor inside board/lab8_top.v for the Terasic DE2-115 board. The processor runs directly "
        "on the 50 MHz crystal oscillator CLOCK_50 with zero clock division or clock gating; human-observable stepping (KEY[0] via "
        "key_pulse) and continuous 2 Hz / 50 Hz execution (tick_gen) are achieved exclusively through the synchronous 1-cycle "
        "clock enable en = ~reset & (SW[17] ? (SW[16] ? tick_fast : tick_slow) : step)."
    )

    add_figure(doc, FIG_DIR / "fig_ex5_board_architecture.png", "Figure 7.1. Experiment 5 Block Diagram: DE2-115 Single-Clock-Domain Architecture (lab8_top).")
    add_code_block(doc, "Listing 7.1 — Completed DE2-115 Top-Level Wrapper (lab8/board/lab8_top.v, Enable & Display Mux Sections)", read_rel("board/lab8_top.v"))

    add_p(
        doc,
        "Before compiling in Quartus, tb_lab8_top was simulated in both QuestaSim 2024.3 (log: ex5_tb_lab8_top.log, waveform: WF09.wlf) "
        "and Icarus Verilog 12.0 (-Wall, 0 warnings), passing all 10 automated checks ('lab8_top: 0 errors -> PASS'): KEY[1] synchronized "
        "reset (PC=0), KEY[0] single-stepping (1 step -> PC=4, 3 steps -> PC=0xC, R[7]=3), fast run mode to memfile PASS (LEDG[0]=1, "
        "mem[84]=7), and program switch SW[12]=1 to fib.dat (LEDG[7] halted=1, $s0=0x3DB, mem[60]=0x262, HEX0=7'b0100100 for digit '2')."
    )

    add_figure(doc, WF_DIR / "WF09_fpga_wrapper.png", "Figure 7.2. QuestaSim GUI Waveform: DE2-115 FPGA Top-Level Wrapper (tb_lab8_top, Synchronized Reset, Single-Step KEY[0], Run Mode, LEDG[0] PASS at 1370 ns, and fib.dat Switch).", width_in=6.5)

    add_p(
        doc,
        "Following simulation and Quartus timing closure, the bitstreams were programmed onto a physical Terasic DE2-115 "
        "(EP4CE115F29C7N) board over USB-Blaster (RUN mode on SW19). Figures 7.3 and 7.4 document the captured hardware checks: "
        "active-low reset to PC=0x00000000, single-step KEY[0] advance to PC=0x00000004 with LEDG[8] toggle, live switch-to-LED "
        "mirror verification, memfile.asm completion asserting LEDG[0] PASS, and fib.asm 50 Hz run mode halting at LEDG[7]=1 "
        "with debug register read $s0 ($16) = 0x000003db (987 = F16)."
    )

    add_photo_grid(
        doc,
        [
            (HW_DIR / "hw01_reset_pc0.jpg", "(a) Test 1 Reset: SW[17:0]=0, HEX=00000000, LEDR[11:0]=010_000000101, LEDG[0]=0."),
            (HW_DIR / "hw02_step1_pc4.jpg", "(b) Test 2 Single-Step (1x KEY[0]): HEX=00000004, LEDG[8]=1 toggled, LEDR[10,2,0]=1."),
            (HW_DIR / "hw03_step1_sw_mirror.jpg", "(c) Switch-Mirror Check at PC=00000004: SW[3:2]=11 mirrored on LEDR[15:14]=11."),
            (HW_DIR / "hw04_memfile_pass.jpg", "(d) memfile.asm Run Mode PASS: LEDG[0]=1 lit green (mem[84]=7), PC=00000048."),
        ],
        "Figure 7.3. Physical Terasic DE2-115 Hardware Verification — Baseline Reset, Single-Step, Switch Mirror, and memfile.asm PASS.",
        width_in=3.08,
    )

    add_photo_grid(
        doc,
        [
            (HW_DIR / "hw05_fib_halted_run.jpg", "(a) fib.asm 50 Hz Run HALTED: LEDG[7]=1, SW[15:13]=110, count=00000398 in j end loop."),
            (HW_DIR / "hw06_fib_reg_s0_03db.jpg", "(b) fib.asm Debug Reg $s0 ($16): SW[15:13]=100, SW[4:0]=10000 (LEDR[16]=1), HEX=000003db (987)."),
        ],
        "Figure 7.4. Physical Terasic DE2-115 Hardware Verification — fib.asm 50 Hz Automatic Run HALTED and $s0 = 987 Readback.",
        width_in=3.08,
    )

    doc.add_page_break()
    add_styled_table(
        doc,
        "Table 7.1. Single-Step Control-LED Predictions & RTL-Simulated Values for memfile.asm (Manual Table 22).",
        ["Step", "PC", "Instruction", "LEDR[11:9] ALUCtl", "LEDR[8:0] {PCSrc,Z,J,Br,M2R,MW,AS,RD,RW}", "Sim Verified", "Physical Board"],
        [
            ["0", "00", "addi $2, $0, 5", "010", "000000101", "010 | 000000101", "PASS (010 | 000000101, Fig. 7.3a)"],
            ["1", "04", "addi $3, $0, 12", "010", "000000101", "010 | 000000101", "PASS (010 | 000000101, Fig. 7.3b)"],
            ["2", "08", "addi $7, $3, -9", "010", "000000101", "010 | 000000101", "Run-verified (not individually photo'd)"],
            ["3", "0c", "or   $4, $7, $2", "001", "000000011", "001 | 000000011", "Run-verified (not individually photo'd)"],
            ["4", "10", "and  $5, $3, $4", "000", "000000011", "000 | 000000011", "Run-verified (not individually photo'd)"],
            ["5", "14", "add  $5, $5, $4", "010", "000000011", "010 | 000000011", "Run-verified (not individually photo'd)"],
            ["6", "18", "beq  $5, $7, end", "110", "000100000", "110 | 000100000", "Run-verified (not individually photo'd)"],
            ["7", "1c", "slt  $4, $3, $4", "111", "010000011", "111 | 010000011", "Run-verified (not individually photo'd)"],
            ["8", "20", "beq  $4, $0, around", "110", "110100000", "110 | 110100000", "Run-verified (not individually photo'd)"],
            ["9", "28", "slt  $4, $7, $2", "111", "000000011", "111 | 000000011", "Run-verified (not individually photo'd)"],
            ["10", "2c", "add  $7, $4, $5", "010", "000000011", "010 | 000000011", "Run-verified (not individually photo'd)"],
            ["11", "30", "sub  $7, $7, $2", "110", "000000011", "110 | 000000011", "Run-verified (not individually photo'd)"],
            ["12", "34", "sw   $7, 68($3)", "010", "000001100", "010 | 000001100", "Run-verified (not individually photo'd)"],
            ["13", "38", "lw   $2, 80($0)", "010", "000010101", "010 | 000010101", "Run-verified (not individually photo'd)"],
            ["14", "3c", "j    end", "010", "011000000", "010 | 011000000", "Run-verified (not individually photo'd)"],
            ["15", "44", "sw   $2, 84($0)", "010", "000001100", "010 | 000001100", "PASS (LEDG[0]=1 lit, Fig. 7.3d)"],
        ],
        col_widths=[0.4, 0.38, 1.35, 0.82, 1.55, 1.15, 1.25],
        mono_cols=[1, 2, 3, 4, 5],
    )

    add_p(
        doc,
        " Because memfile.asm ends at 0x44 without a self-jump (end: j end), running continuously at 2 Hz advances PC into words "
        "18..63 (0x48..0xFC), which mipsasm.py padded with 0x00000000. In our decoder, op = 000000 decodes as R-type (RegWrite = 1, "
        "RegDst = 1, MemWrite = 0, Branch = 0, Jump = 0) with destination rd = instr[15:11] = $0! Although funct = 000000 hits "
        "aludec's don't-care default (synthesized to deterministic logic on the FPGA), writing to $0 has zero effect on regfile "
        "(since $0 is hardwired to 0) and MemWrite = 0 leaves dmem untouched—so every 0x00000000 executes as a harmless architectural "
        "NOP! Furthermore, once PC reaches 0x00000100, imem's 6-bit index pc[7:2] wraps modulo 64 back to word 0 (0x00), re-executing "
        "memfile.asm repeatedly while LEDG[0] (pass) remains latched ON and count increments monotonically.",
        bold_prefix="Behavior of memfile.asm After 0x44 in Continuous Run Mode (Manual Section II.5.6.3):"
    )

    add_styled_table(
        doc,
        "Table 7.2. Experiment 5 Quartus Prime Lite 24.1 Implementation, Timing & Fibonacci Results (Manual Table 23).",
        ["Metric / Check", "Target / Expected", "Quartus Prime 24.1 / Simulation Actual", "Hardware Status"],
        [
            ["Quartus Compile Status", "0 errors, 0 latches, 0 truncations", "status=success, rc=0, 0 errors, 0 latches (10240), 0 truncations (10230)", "lab8.sof generated"],
            ["Total Logic Elements (LEs)", "EP4CE115F29C7 (114,480 max)", "5,602 / 114,480 (5%) [4,936 combinational LUTs]", "Verified (.fit.rpt)"],
            ["Dedicated Logic Registers", "~3,000 FFs (async regfile+dmem)", "3,187 / 114,480 (3%)", "Verified (.fit.rpt)"],
            ["Total Memory Bits / M9K", "0 M9K (asynchronous reads)", "0 / 3,981,312 bits (0%)  |  0 / 432 M9K blocks", "Verified (.fit.rpt)"],
            ["Assigned I/O Pins", "106 scalar ports matched to CSV", "106 / 529 (20%), 0 pin conflicts", "Verified (.pin)"],
            ["TimeQuest Fmax (Slow 1200mV 85C)", "Must be > 50.00 MHz", "50.28 MHz (Restricted Fmax = 50.28 MHz; Setup Slack = +0.111 ns)", "PASS (> 50 MHz)"],
            ["TimeQuest Fmax (Slow 1200mV 0C)", "> 50.00 MHz", "54.64 MHz (Setup Slack = +1.697 ns; Hold Slack = +0.353 ns)", "PASS"],
            ["Fast 1200mV 0C Hold/Setup Slack", "All >= 0.000 ns", "Setup Slack = +9.742 ns; Hold Slack = +0.181 ns (timing_met = True)", "PASS"],
            ["fib.asm mem word 10 / word 15", "0x00000037 (55) / 0x00000262 (610)", "Sim verified: mem[40]=0x37, mem[60]=0x262; board reached HALTED (word 10/15 not separately photo'd)", "SIM PASS"],
            ["fib.asm $s0 (R[16]) & halt", "0x000003DB (987) / LEDG[7]=1", "DE2-115 verified: $s0 = 0x000003db (987, Fig. 7.4b); LEDG[7]=1 HALTED in 50 Hz Run Mode (Fig. 7.4a)", "PASS (DE2-115 Verified)"],
        ],
        col_widths=[1.75, 1.55, 2.45, 1.15],
    )

    add_p(
        doc,
        "All 22 non-critical Quartus compilation warnings were audited and confirmed benign: Warning (10030) on imem.v(8) occurs "
        "because imem is a read-only ROM array with no write port; Warning (13024) reflects constant-zero outputs LEDG[6:3] = 4'b0000; "
        "Warning (21074) reflects the 3 unused physical bus inputs KEY[3:2] and SW[11]; Warning (18236) notes default parallel CPU core "
        "selection; and TimeQuest reports 0 unconstrained clocks alongside 19 human-operated switch/button inputs and 79 LED/7-segment outputs "
        "that have no external synchronous setup/hold clock reference."
    )

    doc.add_heading("7.1 Answers to Experiment 5 Report Questions", level=2)
    add_bullet(
        doc,
        "Ex5 Q1 (Why regfile and dmem write enables must be ANDed with en): ",
        "In step mode (SW[17]=0), CLOCK_50 still ticks 50,000,000 times per second while en = 0 between button presses. Without ANDing "
        "we3 = regwrite & en and dmem.we = memwrite & en, any instruction paused at the current PC would overwrite its destination register "
        "or data memory 50 million times per second! Worse, for a self-modifying register update such as addi $7, $3, -9 or add $5, $5, $4, "
        "$5 would be incremented by $4 on every single 20 ns clock tick (50 million times per second!) while waiting for the user to press KEY[0], "
        "completely destroying program state."
    )
    add_bullet(
        doc,
        "Ex5 Q2 (TimeQuest critical path vs. DDCA 7.3.4 lw critical path): ",
        "Section 13 of lab8.sta.rpt (Slow 1200mV 85C) reports the worst setup path from mips:cpu|datapath:dp|flopenr:pcreg|q[6] to "
        "mips:cpu|datapath:dp|regfile:rf|rf[11][4] with Data Delay = 19.792 ns, Clock Skew = -0.095 ns, and Slack = +0.111 ns (Tc = 19.889 ns -> "
        "Fmax = 50.28 MHz). This silicon path traverses PC -> imem (ROM + prog mux) -> regfile combinational read mux -> 32-bit ALU carry chain "
        "-> dmem 64-to-1 asynchronous read LUT mux -> resmux -> regfile write input, which matches the exact lw critical path of DDCA Section 7.3.4!"
    )
    add_bullet(
        doc,
        "Ex5 Q3 (Why wiring a push-button directly to the CPU clock input is bad): ",
        "Mechanical push-buttons exhibit contact bounce (multiple noisy transitions over 1–20 ms) that trigger multiple false clock edges per press, "
        "route through non-global logic interconnect with severe clock skew (causing hold-time violations across the 3,187 flip-flops), prevent "
        "TimeQuest static timing analysis against CLOCK_50, and prevent clean switching between manual stepping and 2 Hz / 50 Hz run ticks without "
        "glitchy combinational clock multiplexers."
    )
    add_bullet(
        doc,
        "Ex5 Q4 (Dedicated 3rd read port ra3/rd3 vs. multiplexing ra1): ",
        "A dedicated combinational debug read port (ra3/rd3) is completely non-intrusive: it adds zero multiplexer delay to the processor's "
        "19.792 ns lw critical path and allows SW[4:0] to inspect any register live while the current instruction simultaneously drives its true "
        "srca = R[rs] into the ALU (preserving real-time Zero, PCSrc, and ALU result visibility on LEDR and HEX displays)."
    )

    # ==================== SECTION 8: EXPERIMENT 6 ====================
    doc.add_heading("8. Experiment 6: Extending the ISA with bne and ori (CP6)", level=1)
    add_p(
        doc,
        "Experiment 6 extends the processor in lab8/exp6/ to execute bne (op = 000101, branch if R[rs] != R[rt]) and ori "
        "(op = 001101, bitwise OR with a 16-bit zero-extended immediate). Logical immediates represent unsigned 16-bit bitmasks, "
        "so ori $t0, $zero, 0x8001 must produce 0x00008001 rather than sign-extended 0xFFFF8001."
    )

    add_figure(doc, FIG_DIR / "fig_ex6_bne_ori_active.png", "Figure 8.1. Experiment 6 Block Diagram: Extended Controller & Selectable Sign/Zero Immediate Extender (immext).")

    add_styled_table(
        doc,
        "Table 8.1. Experiment 6 Extended 11-Bit Main Decoder Truth Table (Manual Table 25).",
        ["Instr", "op", "RegW", "RegDst", "ALUSrc", "Branch", "Bne", "MemW", "M2R", "Jump", "ZeroExt", "ALUOp", "11-Bit controls"],
        [
            ["R-type", "000000", "1", "1", "0", "0", "0", "0", "0", "0", "0", "10", "11'b11000000010"],
            ["lw",     "100011", "1", "0", "1", "0", "0", "0", "1", "0", "0", "00", "11'b10100010000"],
            ["sw",     "101011", "0", "0", "1", "0", "0", "1", "0", "0", "0", "00", "11'b00100100000"],
            ["beq",    "000100", "0", "0", "0", "1", "0", "0", "0", "0", "0", "01", "11'b00010000001"],
            ["bne",    "000101", "0", "0", "0", "0", "1", "0", "0", "0", "0", "01", "11'b00001000001"],
            ["addi",   "001000", "1", "0", "1", "0", "0", "0", "0", "0", "0", "00", "11'b10100000000"],
            ["ori",    "001101", "1", "0", "1", "0", "0", "0", "0", "0", "1", "11", "11'b10100000111"],
            ["j",      "000010", "0", "0", "0", "0", "0", "0", "0", "1", "0", "00", "11'b00000001000"],
        ],
        col_widths=[0.58, 0.55, 0.43, 0.48, 0.48, 0.48, 0.4, 0.45, 0.4, 0.43, 0.52, 0.48, 1.22],
        mono_cols=[1, 11, 12],
    )

    add_code_block(
        doc,
        "Listing 8.1 — Experiment 6 Modified Modules (exp6/maindec.v, exp6/aludec.v, exp6/controller.v, exp6/immext.v)",
        read_rel("exp6/maindec.v") + "\n\n" + read_rel("exp6/aludec.v") + "\n\n" + read_rel("exp6/controller.v") + "\n\n" + read_rel("exp6/immext.v"),
    )

    add_styled_table(
        doc,
        "Table 8.2. Experiment 6 Simulation, Regression & Quartus FPGA Results (Manual Table 28 + Board Build).",
        ["Test / Build Target", "Expected Result", "Observed QuestaSim 2024.3 / Quartus 24.1 Result", "Status"],
        [
            ["tb_controller_x", "11 rows, 0 errors -> PASS", "controller (Exp. 6): 11 rows, 0 errors -> PASS", "PASS"],
            ["tb_top (exp6, PROG=test_ext)", "22 instructions, $t0=0x8001, mem[84]=15", "test_ext: 22 instructions checked, 0 errors -> PASS ($t0=0x8001, $t1=0x80f1)", "PASS"],
            ["tb_top (exp6, PROG=lab6_prog1)", "11 instructions, $s8=0x10, mem[0x58]=0x33", "lab6_prog1: 11 instructions checked, 0 errors -> PASS ($30=0x10)", "PASS"],
            ["tb_top (exp6, PROG=lab6_prog2)", "9 instructions, $s8=0", "lab6_prog2: 9 instructions checked, 0 errors -> PASS ($30=0)", "PASS"],
            ["tb_top (exp6, PROG=memfile)", "16 instructions, 0 errors (regression)", "memfile: 16 instructions checked, 0 errors -> PASS", "PASS"],
            ["tb_top (BASE rtl, PROG=lab6_prog1)", "Fails at cycle 7 (bne -> x controls)", "ERROR cycle 7 pc=0000001c: regwrite/memwrite = X -> stopped", "EXPECTED FAIL"],
            ["tb_lab8_top_exp6 (PROG1=test_ext)", "word 21 = 0x0000000F, word 22 = 0x000080F1", "ok word 21 = 0000000f, ok word 22 = 000080f1 -> 0 errors -> PASS", "PASS"],
            ["Quartus Ex6 (lab8_exp6.qpf)", "Fmax > 50 MHz, 0 latches, PROG1=test_ext.dat", "5,462 LEs, 3,187 FFs, 0 M9K, Slow 85C Fmax = 50.89 MHz (+0.350 ns slack)", "PASS (DE2-115 Verified)"],
        ],
        col_widths=[1.75, 1.8, 2.35, 1.0],
        mono_cols=[0],
    )

    add_p(
        doc,
        "In WF08 (log: waveform_values_memfile_and_exp6.log; database: WF08.wlf), Cycle 0 (t = 25 ns, PC = 0x00, instr = 0x34088001, "
        "ori $t0, $zero, 0x8001) asserts zeroext = 1 and alucontrol = 001 (OR), producing signimm = 0x00008001 (instead of 0xFFFF8001) "
        "and writing result = 0x00008001 into $t0 ($8). At Cycle 6 (t = 85 ns, PC = 0x18, instr = 0x1540FFFD, bne $t2, $zero, loop), "
        "bne = 1, srca = R[$t2] = 4, srcb = 0 -> aluout = 4 -> zero = 0 -> pcsrc = (0 & 0) | (1 & ~0) = 1, branching back to 0x10 four "
        "times until Cycle 18 (t = 205 ns) when $t2 == 0 sets zero = 1 and pcsrc = 0, exiting to store 15 (0x0F) at mem[84] and 0x80F1 at mem[88]."
    )

    add_figure(doc, WF_DIR / "WF10_exp6_bne_ori.png", "Figure 8.2. QuestaSim GUI Waveform: Experiment 6 Extended Processor (test_ext.asm, ori Zero-Extension at 25 ns, bne Loop, SW mem[84]=15 at 225 ns, SW mem[88]=0x80F1 at 235 ns).", width_in=6.5)

    add_p(
        doc,
        "On the physical Terasic DE2-115 board programmed with lab8_exp6.sof (SW[12]=1 selecting test_ext.dat, SW[17]=1 Run Mode), "
        "after halting at end: j end (LEDG[7]=1), inspecting data memory via SW[15:13]=101 directly confirms both expected "
        "architectural results in hardware (Figure 8.3): Mem[84] = 0x0000000F (15, proving the 5-iteration bne loop executed correctly) "
        "and Mem[88] = 0x000080F1 (proving ori performs zero-extension rather than sign-extension)."
    )

    add_photo_grid(
        doc,
        [
            (HW_DIR / "hw07_exp6_mem84_000f.jpg", "(a) Mem[84] (word 21, SW[10:5]=010101): HEX=0000000F (15, bne loop), LEDG[7]=1 HALTED."),
            (HW_DIR / "hw08_exp6_mem88_80f1.jpg", "(b) Mem[88] (word 22, SW[10:5]=010110): HEX=000080F1 (ori zero-extension), LEDG[7]=1 HALTED."),
        ],
        "Figure 8.3. Physical Terasic DE2-115 Hardware Verification — Experiment 6 (lab8_exp6.sof) test_ext.dat Memory Readback.",
        width_in=3.08,
    )

    doc.add_heading("8.1 Answers to Experiment 6 Report Questions", level=2)
    add_bullet(
        doc,
        "Ex6 Q1 (Changed files, new signals, and necessity of memfile regression): ",
        "Six modules constitute exp6/: maindec.v (widened controls from 9 to 11 bits, adding bne and zeroext outputs and rows 000101/001101), "
        "aludec.v (added aluop = 2'b11 -> 3'b001 OR), controller.v (added zeroext port, internal bne wire, and pcsrc = (branch & zero) | (bne & ~zero)), "
        "immext.v (new selectable sign/zero extender replacing signext.v), datapath.v (connected zeroext to immext), and mips.v (routed zeroext). "
        "Re-running memfile.asm is mandatory because widening controls[10:0] by two columns, modifying pcsrc, and replacing signext with immext can "
        "easily shift bit positions in existing rows (e.g., accidentally setting zeroext=1 on lw/addi/beq or misaligning aluop), which only a full "
        "regression across all original 10 instructions guarantees did not break."
    )
    add_bullet(
        doc,
        "Ex6 Q2 (Could bne be implemented by changing only the ALU without a new control signal?): ",
        "Not without changing how the ALU is commanded! Even if one added a new ALU operation 'sub_not_equal' that inverted the zero output "
        "(setting zero_out = (a - b != 0)) so controller could keep pcsrc = branch & zero_out without a bne wire, the ALU decoder would still "
        "have to distinguish beq (op=000100) from bne (op=000101). Because aludec only sees 2-bit ALUOp (where 00, 01, 10, and 11 are already "
        "fully occupied once ori uses 11!), differentiating bne from beq requires at least 1 extra control bit out of maindec—making the explicit "
        "1-bit bne signal into pcsrc = (branch & zero) | (bne & ~zero) cleaner, faster, and orthogonal to the ALU's zero flag."
    )
    add_bullet(
        doc,
        "Ex6 Q3 (andi $t0, $t0, 0xFFFF under sign vs. zero extension, and MIPS zero-extended instructions): ",
        "With sign extension, 16'hFFFF becomes 32'hFFFFFFFF, so $t0 & 32'hFFFFFFFF leaves all 32 bits of $t0 completely unchanged (failing to "
        "mask the upper halfword!). With zero extension, 16'hFFFF becomes 32'h0000FFFF, so $t0 & 32'h0000FFFF properly clears the upper 16 bits "
        "and isolates the lower 16 bits. In the standard 32-bit MIPS ISA, the logical immediate instructions andi, ori, and xori use zero extension "
        "(while lui shifts its 16-bit immediate into bits [31:16] and fills bits [15:0] with zeros)."
    )

    # ==================== SECTION 9: BONUS EXERCISES ====================
    doc.add_heading("9. Bonus Exercises: ISA Extensions (andi/slti and jal/jr) & Fmax Performance Analysis", level=1)
    add_p(
        doc,
        "Two full RTL + test-program + golden-model + regression bonus exercises (the maximum two counted toward the +20 bonus "
        "mark cap in Table 29) were implemented in lab8/bonus/ without modifying lab8/rtl/, lab8/exp6/, or prog/mipsasm.py "
        "(which already natively assembles and simulates andi, slti, jal, and jr). In addition, quantitative TimeQuest Fmax "
        "performance analysis (Manual Bonus #4) is summarized in Subsection 9.3."
    )

    add_figure(doc, FIG_DIR / "fig_bonus_isa_active.png", "Figure 9.1. Bonus Exercises 1 & 3 Block Diagram: 3-Bit ALUOp (andi, slti), jal Link Muxes ($31 <- PC+4), and jr Register-Jump Mux.")

    add_styled_table(
        doc,
        "Table 9.1. Bonus Extended Controller Truth Table (13-Bit maindec + jr funct = 001000 Decode).",
        ["Instruction", "op / funct", "RW", "RD", "AS", "Br", "Bne", "MW", "M2R", "Jump", "Jal", "Jr", "ZeroExt", "ALUOp[2:0]", "ALUCtl"],
        [
            ["R-type ALU", "000000 / fn", "1", "1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "010", "per fn"],
            ["jr rs",      "000000 / 001000", "0*", "1", "0", "0", "0", "0", "0", "0", "0", "1", "0", "010", "010 (DC)"],
            ["lw / addi",  "100011 / 001000", "1", "0", "1", "0", "0", "0", "1/0", "0", "0", "0", "0", "000", "010 (add)"],
            ["sw",         "101011 / -", "0", "0", "1", "0", "0", "1", "0", "0", "0", "0", "0", "000", "010 (add)"],
            ["beq / bne",  "000100 / 000101", "0", "0", "0", "1/0", "0/1", "0", "0", "0", "0", "0", "0", "001", "110 (sub)"],
            ["ori",        "001101 / -", "1", "0", "1", "0", "0", "0", "0", "0", "0", "0", "1", "011", "001 (or)"],
            ["andi (NEW)", "001100 / -", "1", "0", "1", "0", "0", "0", "0", "0", "0", "0", "1", "100", "000 (and)"],
            ["slti (NEW)", "001010 / -", "1", "0", "1", "0", "0", "0", "0", "0", "0", "0", "0", "101", "111 (slt)"],
            ["j",          "000010 / -", "0", "0", "0", "0", "0", "0", "0", "1", "0", "0", "0", "000", "010 (DC)"],
            ["jal (NEW)",  "000011 / -", "1", "0", "0", "0", "0", "0", "0", "1", "1", "0", "0", "000", "010 (DC)"],
        ],
        col_widths=[0.85, 0.9, 0.35, 0.32, 0.32, 0.32, 0.35, 0.35, 0.38, 0.38, 0.35, 0.32, 0.5, 0.62, 0.59],
        mono_cols=[1, 13, 14],
    )

    add_code_block(
        doc,
        "Listing 9.1 — Bonus Controller & Datapath Modules (bonus/maindec.v, bonus/aludec.v, bonus/controller.v, bonus/datapath.v)",
        read_rel("bonus/maindec.v") + "\n\n" + read_rel("bonus/aludec.v") + "\n\n" + read_rel("bonus/controller.v") + "\n\n" + read_rel("bonus/datapath.v"),
    )
    add_code_block(
        doc,
        "Listing 9.2 — Bonus Assembly Verification Programs (prog/bonus1_andi_slti.asm & prog/bonus3_jal_jr.asm)",
        read_rel("prog/bonus1_andi_slti.asm") + "\n\n" + read_rel("prog/bonus3_jal_jr.asm"),
    )

    add_p(
        doc,
        "1) Bonus 1 (bonus1_andi_slti.asm, 16 instructions, 0 errors -> PASS): Verifies andi zero-extension on -20 (0xFFFFFFEC & "
        "0xFFFF -> 0x0000FFEC; & 0x800F -> 0x0000800C) and slti signed comparison (-20 < -10 -> 1, -20 < -25 -> 0, +65516 < -1 -> 0).\n"
        "2) Bonus 3 (bonus3_jal_jr.asm, 33 static / 101 dynamic instructions, 0 errors -> PASS): Computes sum_sq(4) = 4^2 + 3^2 + 2^2 + 1^2 = 30 "
        "via nested non-leaf (sum_sq) and leaf (square) subroutines allocating a 2-word stack frame in dmem ($sp = 240 -> 232) to preserve "
        "$ra (= 0x10) and callee-saved $s0 (= 99) across four inner jal square / jr $ra calls. Full regression on all 8 starter programs also PASSED (0 errors).\n"
        "3) Quantitative Performance Note (Manual Bonus #4): At Experiment 5's Slow 1200mV 85C Fmax = 50.28 MHz (Tmin = 19.889 ns), fib.asm "
        "(119 cycles) completes in 2,366.8 ns (2.367 us) vs. 2.178 us at Slow 0C (54.64 MHz). Compared with DDCA Example 7.4 (lw Tc = 925 ps), "
        "our FPGA's 19.792 ns data delay is dominated by the serialized LUT multiplexer trees of asynchronous-read regfile/dmem plus the 32-bit ALU, "
        "meaning the highest-impact speedup is pipelining fetch/memory stages so imem and dmem map into synchronous Cyclone IV E M9K SRAM blocks."
    )

    # ==================== SECTION 10: FULL REGRESSION SUMMARY ====================
    doc.add_heading("10. Complete Regression Verification Matrix (Section 6)", level=1)
    add_p(
        doc,
        "Every unit, controller, datapath, processor, board, extension, and bonus testbench was executed in both QuestaSim 2024.3 "
        "(via simulation/questa/run_all.do, 0 vlog warnings, 31 per-test logs in simulation/questa/logs/) and Icarus Verilog 12.0 "
        "(-g2005 -Wall, 0 compiler warnings across all 31 targets). No starter testbench, trace, or golden model was modified."
    )

    add_styled_table(
        doc,
        "Table 10.1. Master Regression Verification Matrix Across QuestaSim 2024.3 and Icarus Verilog 12.0 (-Wall).",
        ["#", "Testbench Target", "DUT (Library)", "Expected", "Actual Observed Summary", "Status"],
        [
            ["1", "tb_mux2", "mux2 #(4) (base)", "512 tests, 0 errors", "mux2: 512 tests, 0 errors -> PASS", "PASS"],
            ["2", "tb_adder", "adder (base)", "1004 tests, 0 errors", "adder: 1004 tests, 0 errors -> PASS", "PASS"],
            ["3", "tb_signext", "signext, sl2 (base)", "0 errors", "signext/sl2: 0 errors -> PASS", "PASS"],
            ["4", "tb_flopenr", "flopr, flopenr (base)", "0 errors", "flopr/flopenr: 0 errors -> PASS", "PASS"],
            ["5", "tb_regfile", "regfile (base)", "0 errors", "regfile: 0 errors -> PASS", "PASS"],
            ["6", "tb_alu", "alu (base)", "16 vectors, 0 errors", "alu: 16 vectors, 0 errors -> PASS", "PASS"],
            ["7", "tb_aludec", "aludec (base)", "0 errors", "aludec: 0 errors -> PASS", "PASS"],
            ["8", "tb_maindec", "maindec (base)", "0 errors", "maindec: 0 errors -> PASS", "PASS"],
            ["9", "tb_mem", "imem, dmem (base)", "0 errors + 18 ROM words", "dmem: 0 errors -> PASS (18 words match)", "PASS"],
            ["10", "tb_controller", "controller (base)", "11 rows, 0 errors", "controller: 11 rows, 0 errors -> PASS", "PASS"],
            ["11", "tb_fetch", "fetch (base)", "10 cycles = Table 12", "Cycles 0..9 match Table 12 (PC 0..1c)", "PASS"],
            ["12", "tb_top (prog_b_alu)", "top (base)", "11 instr, 0 errors", "prog_b_alu: 11 instructions checked, 0 errors -> PASS", "PASS"],
            ["13", "tb_top (prog_c_mem)", "top (base)", "11 instr, 0 errors", "prog_c_mem: 11 instructions checked, 0 errors -> PASS", "PASS"],
            ["14", "tb_top (prog_d_branch)", "top (base)", "46 instr, 0 errors", "prog_d_branch: 46 instructions checked, 0 errors -> PASS", "PASS"],
            ["15", "tb_top_manual", "top (base)", "Wrote 7 to addr 84", "Wrote 7 to address 84 - compare with expected 7", "PASS"],
            ["16", "tb_top (memfile)", "top (base)", "16 instr, 0 errors", "memfile: 16 instructions checked, 0 errors -> PASS", "PASS"],
            ["17", "tb_top (fib)", "top (base)", "119 instr, $s0=0x3db", "fib: 119 instructions checked, 0 errors -> PASS", "PASS"],
            ["18", "tb_lab8_top", "lab8_top (base)", "10 board checks, 0 err", "lab8_top: 0 errors -> PASS", "PASS"],
            ["19", "tb_controller_x", "controller (exp6)", "11 rows, 0 errors", "controller (Exp. 6): 11 rows, 0 errors -> PASS", "PASS"],
            ["20", "tb_top (test_ext)", "top (exp6)", "22 instr, 0 errors", "test_ext: 22 instructions checked, 0 errors -> PASS", "PASS"],
            ["21", "tb_top (lab6_prog1)", "top (exp6)", "11 instr, 0 errors", "lab6_prog1: 11 instructions checked, 0 errors -> PASS", "PASS"],
            ["22", "tb_top (lab6_prog2)", "top (exp6)", "9 instr, 0 errors", "lab6_prog2: 9 instructions checked, 0 errors -> PASS", "PASS"],
            ["23", "tb_top (memfile reg)", "top (exp6)", "16 instr, 0 errors", "memfile: 16 instructions checked, 0 errors -> PASS", "PASS"],
            ["24", "tb_lab8_top_exp6", "lab8_top (exp6)", "w21=0xF, w22=0x80F1", "lab8_top_exp6: 0 errors -> PASS", "PASS"],
            ["25", "tb_top (base on lab6_1)", "top (base)", "FAIL at cycle 7 (bne)", "ERROR cycle 7 pc=0000001c: X controls (expected)", "PASS (EXP. FAIL)"],
            ["26", "tb_controller_bonus", "controller (bonus)", "18 rows, 0 errors", "controller (Bonus): 18 rows, 0 errors -> PASS", "PASS"],
            ["27", "tb_top (bonus1_andi_slti)", "top (bonus)", "16 instr, 0 errors", "bonus1_andi_slti: 16 instructions checked, 0 errors -> PASS", "PASS"],
            ["28", "tb_top (bonus3_jal_jr)", "top (bonus)", "101 instr, 0 errors", "bonus3_jal_jr: 101 instructions checked, 0 errors -> PASS", "PASS"],
            ["29-31", "tb_top (bonus regressions)", "top (bonus)", "memfile/fib/test_ext", "16 / 119 / 22 instructions checked, 0 errors -> PASS", "PASS (ALL 3)"],
        ],
        col_widths=[0.42, 1.45, 1.15, 1.25, 1.95, 0.68],
        mono_cols=[1],
    )

    # ==================== SECTION 11: CONCLUSION & REFERENCES ====================
    doc.add_heading("11. Conclusion, Debugging Reflection, and References", level=1)
    add_p(
        doc,
        "Across Experiments 1–6 and Bonus Exercises 1 & 3, the complete 32-bit Harris & Harris single-cycle MIPS microprocessor "
        "was designed, verified cycle-by-cycle against a Python golden instruction-set simulator across 31 simulation targets in "
        "QuestaSim 2024.3 and Icarus Verilog 12.0 (-Wall), and synthesized for the Terasic DE2-115 Cyclone IV E FPGA (EP4CE115F29C7) "
        "achieving positive setup and hold slack across all process/temperature corners (Slow 1200mV 85C Fmax = 50.28 MHz for base "
        "lab8_top and 50.89 MHz for extended lab8_exp6, exceeding the 50.00 MHz board clock with zero latches and zero clock gating)."
    )
    add_p(
        doc,
        " During actual verification of Bonus Exercise 3 (bonus3_jal_jr.asm), tb_top caught a subtle hardware-versus-software mismatch "
        "at Cycle 5 ('ERROR cycle 5 pc=00000030: memory data = xxxxxxxx, expected 00000000'): the non-leaf subroutine sum_sq pushed "
        "callee-saved register $s0 onto the stack (sw $s0, 0($sp)) before main had ever initialized $s0. Because mipsasm.py initializes "
        "Python's rf = [0]*32 to zeros whereas hardware regfile flip-flops power up uninitialized (32'hxxxxxxxx in Verilog simulation), "
        "tb_top caught the uninitialized register read on the exact cycle it occurred! On physical DE2-115 hardware alone, $s0 would "
        "have powered up to random SRAM/FF bits without warning, masking the bug or causing intermittent failures hours later. "
        "Additionally, student's personal reflection note: [PENDING — Student may add personal note on the hardest concept/bug encountered].",
        bold_prefix="Factual Debugging Reflection (Actual Bug Caught During Verification):"
    )

    doc.add_heading("11.1 References", level=2)
    add_bullet(doc, "[1] ", "D. M. Harris and S. L. Harris, Digital Design and Computer Architecture (MIPS Edition), Morgan Kaufmann, Sections 4.2, 5.2, 5.5, 6.1–6.4, and 7.1–7.6.")
    add_bullet(doc, "[2] ", "Digital System Design Laboratory Manual — Lab 5 (internal header 'Lab 8'): Single-Cycle Microprocessor Design Using Verilog on the DE2-115 FPGA Kit (updated 16/11/2026).")
    add_bullet(doc, "[3] ", "Terasic Technologies Inc., DE2-115 User Manual and Official Cyclone IV E EP4CE115F29C7 Pin Assignment Table (DE2_115_pin_assignments.csv).")
    add_bullet(doc, "[4] ", "Intel / Altera Corporation, Quartus Prime Standard/Lite Edition Handbook (Version 24.1) & TimeQuest Timing Analyzer Reference.")

    doc.add_heading("Appendix A: Reproduction Commands Summary", level=2)
    add_code_block(
        doc,
        "Appendix A.1 — QuestaSim 2024.3, Icarus Verilog 12.0, and Quartus Prime 24.1 Commands",
        "# 1. Full QuestaSim 2024.3 batch regression (all 31 targets + transcripts):\n"
        "C:\\altera_lite\\24.1std\\questa_fse\\win64\\vsim.exe -c -do \"do C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa/run_all.do; quit -f\"\n\n"
        "# 2. Interactive QuestaSim GUI waveforms (WF01..WF09, onfinish stop enabled):\n"
        "do C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa/wave_WF07.do\n\n"
        "# 3. Quartus Prime Lite 24.1 Tcl project generation (Experiment 5 & Experiment 6):\n"
        "cd C:\\Users\\ADMIN\\Documents\\DSD_lab\\lab5\\DSD_Lab5\\quartus\n"
        "C:\\altera_lite\\24.1std\\quartus\\bin64\\quartus_sh.exe -t create_project.tcl\n"
        "C:\\altera_lite\\24.1std\\quartus\\bin64\\quartus_sh.exe --flow compile lab8",
    )

    doc.save(str(DOCX_PATH))
    print(f"Saved DOCX: {DOCX_PATH} ({DOCX_PATH.stat().st_size} bytes)")


def export_pdf_via_word():
    """Convert DOCX_PATH -> PDF_PATH using Microsoft Word COM automation for 1:1 visual fidelity."""
    import subprocess
    ps_script = f"""
$ErrorActionPreference = 'Stop'
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {{
    $doc = $word.Documents.Open('{str(DOCX_PATH)}')
    $doc.SaveAs([ref]'{str(PDF_PATH)}', [ref]17)
    $doc.Close([ref]0)
}} finally {{
    $word.Quit()
}}
"""
    p = subprocess.run(["powershell", "-NoProfile", "-Command", ps_script], capture_output=True, text=True, timeout=120)
    if p.returncode != 0 or not PDF_PATH.exists():
        raise RuntimeError(f"Word COM PDF export failed (rc={p.returncode}): {p.stdout} {p.stderr}")
    print(f"Saved PDF via Word COM: {PDF_PATH} ({PDF_PATH.stat().st_size} bytes)")


if __name__ == "__main__":
    build_docx()
    export_pdf_via_word()
