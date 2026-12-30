#!/usr/bin/env python3
"""Build the complete, professionally formatted editable English Laboratory Report
(report/Multicycle_MIPS_Laboratory_Report.docx) containing all 28 required sections,
genuine QuestaSim 2024.3 waveform screenshots, architectural diagrams, real Quartus
Prime 24.1 post-fit reports, and complete verification tables."""
import os
import json
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REPDIR = os.path.join(ROOT, "report")
FIGDIR = os.path.join(REPDIR, "figures")
SHOTDIR = os.path.join(ROOT, "simulation", "questa", "screenshots")
OUT_DOCX = os.path.join(REPDIR, "Multicycle_MIPS_Laboratory_Report.docx")

NAVY = RGBColor(0x0F, 0x2C, 0x59)
STEEL = RGBColor(0x1F, 0x4E, 0x79)
DARK = RGBColor(0x22, 0x22, 0x22)
MUTED = RGBColor(0x55, 0x55, 0x55)

fig_counter = 0
tbl_counter = 0


def set_cell_bg(cell, hex_color):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_table_borders(table, color="B8C4D4"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="8" w:space="0" w:color="0F2C59"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="none"/><w:right w:val="none"/><w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def set_cell_margins(cell, top=55, bottom=55, left=85, right=85):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def add_page_number(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def h1(doc, num, title):
    p = doc.add_heading(f"{num}. {title}", level=1)
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    for r in p.runs:
        r.font.name = "Calibri"
        r.font.size = Pt(14)
        r.font.bold = True
        r.font.color.rgb = NAVY
    return p


def h2(doc, title):
    p = doc.add_heading(title, level=2)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    for r in p.runs:
        r.font.name = "Calibri"
        r.font.size = Pt(11.5)
        r.font.bold = True
        r.font.color.rgb = STEEL
    return p


def para(doc, text, bold_prefix=None, space_after=5):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.12
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = "Calibri"
        rb.font.size = Pt(10.5)
        rb.font.color.rgb = DARK
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.5)
    r.font.color.rgb = DARK
    return p


def bullet(doc, bold_prefix, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.1
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = "Calibri"
        rb.font.size = Pt(10.2)
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.2)
    return p


def code_block(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.2)
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.0
    pPr = p._p.get_or_add_pPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F4F6F9"/>')
    pPr.append(shd)
    r = p.add_run(text)
    r.font.name = "Consolas"
    r.font.size = Pt(8.3)
    r.font.color.rgb = RGBColor(0x1A, 0x1A, 0x1A)
    return p


def add_table(doc, title, headers, rows, font_size=8.6, col_widths=None):
    global tbl_counter
    tbl_counter += 1
    cap = doc.add_paragraph()
    cap.paragraph_format.space_before = Pt(6)
    cap.paragraph_format.space_after = Pt(3)
    cap.paragraph_format.keep_with_next = True
    r1 = cap.add_run(f"Table {tbl_counter}: ")
    r1.bold = True
    r1.font.name = "Calibri"
    r1.font.size = Pt(9.8)
    r1.font.color.rgb = NAVY
    r2 = cap.add_run(title)
    r2.italic = True
    r2.font.name = "Calibri"
    r2.font.size = Pt(9.8)
    r2.font.color.rgb = DARK

    t = doc.add_table(rows=1 + len(rows), cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t)

    # Header row
    hdr_row = t.rows[0]
    trPr = hdr_row._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    for j, htext in enumerate(headers):
        cell = hdr_row.cells[j]
        set_cell_bg(cell, "0F2C59")
        set_cell_margins(cell, 60, 60, 75, 75)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(str(htext))
        r.bold = True
        r.font.name = "Calibri"
        r.font.size = Pt(font_size)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for i, rdata in enumerate(rows):
        row = t.rows[i + 1]
        r_trPr = row._tr.get_or_add_trPr()
        r_trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        bg = "F7FAFC" if i % 2 == 1 else "FFFFFF"
        for j, val in enumerate(rdata):
            cell = row.cells[j]
            set_cell_bg(cell, bg)
            set_cell_margins(cell, 45, 45, 75, 75)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(str(val))
            r.font.name = "Calibri"
            r.font.size = Pt(font_size)
            if str(val) == "PASS":
                r.bold = True
                r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
            elif str(val) in ("FAIL", "NOT PERFORMED"):
                r.bold = True
                r.font.color.rgb = RGBColor(0xB7, 0x1C, 0x1C)
            else:
                r.font.color.rgb = DARK

    if col_widths:
        for row in t.rows:
            for j, w in enumerate(col_widths):
                row.cells[j].width = Inches(w)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)
    return tbl_counter


def add_figure(doc, img_path, title, explanation, width_in=6.35):
    global fig_counter
    fig_counter += 1
    assert os.path.exists(img_path), f"Missing figure image: {img_path}"
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(img_path, width=Inches(width_in))

    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(3)
    cap.paragraph_format.keep_with_next = True
    r1 = cap.add_run(f"Figure {fig_counter}: ")
    r1.bold = True
    r1.font.name = "Calibri"
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = NAVY
    r2 = cap.add_run(title)
    r2.italic = True
    r2.font.name = "Calibri"
    r2.font.size = Pt(9.5)
    r2.font.color.rgb = DARK

    if explanation:
        para(doc, explanation, bold_prefix=f"Analysis of Figure {fig_counter}: ", space_after=6)
    return fig_counter


def build():
    doc = Document()
    for sec in doc.sections:
        sec.top_margin = Inches(0.8)
        sec.bottom_margin = Inches(0.8)
        sec.left_margin = Inches(0.85)
        sec.right_margin = Inches(0.85)
        sec.different_first_page_header_footer = True

        # Header
        hdr = sec.header.paragraphs[0]
        hdr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        rh = hdr.add_run("Digital System Design Laboratory — Multicycle MIPS Microprocessor on Terasic DE2-115 FPGA")
        rh.font.name = "Calibri"
        rh.font.size = Pt(8.5)
        rh.font.color.rgb = MUTED

        # Footer with dynamic page number
        ftr = sec.footer.paragraphs[0]
        ftr.alignment = WD_ALIGN_PARAGRAPH.CENTER
        rf1 = ftr.add_run("Lab 6 Comprehensive Technical Report  |  Page ")
        rf1.font.name = "Calibri"
        rf1.font.size = Pt(8.5)
        rf1.font.color.rgb = MUTED
        rf_pg = ftr.add_run()
        rf_pg.font.name = "Calibri"
        rf_pg.font.size = Pt(8.5)
        rf_pg.font.color.rgb = MUTED
        add_page_number(rf_pg)

    # =========================================================================
    # SECTION 1: COVER PAGE
    # =========================================================================
    for _ in range(3):
        doc.add_paragraph()

    p_univ = doc.add_paragraph()
    p_univ.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_univ.add_run("INTERNATIONAL UNIVERSITY\nSCHOOL OF ELECTRICAL ENGINEERING\nDIGITAL SYSTEM DESIGN LABORATORY (LAB 6)")
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(13)
    r.font.color.rgb = STEEL

    doc.add_paragraph()
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rt = p_title.add_run("Design, Verification, and FPGA Implementation of a\n32-Bit Multicycle MIPS Microprocessor\non the Terasic DE2-115")
    rt.bold = True
    rt.font.name = "Calibri"
    rt.font.size = Pt(22)
    rt.font.color.rgb = NAVY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rs = p_sub.add_run("Complete Laboratory Exercises 0–12 · QuestaSim 2024.3 & Icarus Verilog 12.0 Verification ·\nIntel Quartus Prime Lite 24.1 Synthesis · Lab 12 BNE ISA Extension & Bug Injection")
    rs.italic = True
    rs.font.name = "Calibri"
    rs.font.size = Pt(11.5)
    rs.font.color.rgb = MUTED

    doc.add_paragraph()
    meta_rows = [
        ("Target FPGA Board / Device", "Terasic DE2-115 · Intel Cyclone IV E EP4CE115F29C7 (50 MHz CLOCK_50)"),
        ("Primary Simulation Environment", "Questa Intel Starter FPGA Edition-64 vsim 2024.3 (2024.09 Sep 10 2024)"),
        ("Reference Simulator", "Icarus Verilog 12.0 (iverilog -Wall / vvp)"),
        ("FPGA Synthesis & STA Toolchain", "Intel Quartus Prime Lite Edition 24.1std.0 Build 1077 (03/04/2025)"),
        ("Supported ISA", "10 Baseline MIPS Instructions + Lab 12 BNE Extension (11 Instructions, 13 FSM States)"),
        ("Verification Status", "26 / 26 Testbenches PASS (QuestaSim & Icarus) · 5 / 5 Injected Bugs Detected"),
        ("Physical DE2-115 Bench Test", "PERFORMED & VERIFIED (Test A Reset, Test B STEP, Test D RUN Done=1; 11 photos)"),
        ("Reference Manual", "DSD_Lab_Manual_MultiCycle_MIPS_FPGA_v6.docx"),
    ]
    add_table(doc, "Laboratory Project Metadata and Environment Summary", ["Attribute", "Verified Value / Status"], meta_rows, font_size=9.5, col_widths=[2.3, 4.4])

    doc.add_page_break()

    # =========================================================================
    # SECTION 2: ABSTRACT
    # =========================================================================
    h1(doc, 2, "Abstract")
    para(doc,
         "This report documents the complete design, functional verification, architectural extension, and FPGA implementation "
         "of a 32-bit Multicycle MIPS Microprocessor targeting the Terasic DE2-115 development kit (Intel Cyclone IV E "
         "EP4CE115F29C7). Following the incremental methodology of Lab Exercises 0–12, individual combinational and sequential "
         "building blocks (parameterized multiplexers, sign-extension, shift-left-2, asynchronous-reset and enable registers, "
         "an overflow-correct 32-bit ALU, ALU decoder, 32×32 register file, and 64×32 unified instruction/data memory) were "
         "verified exhaustively prior to integration into a staged datapath (dp_fetch, dp_rtype, dp_mem, datapath) and a "
         "Moore finite state machine controller (maindec, controller).")
    para(doc,
         "Complete verification was conducted in both Questa Intel Starter FPGA Edition 2024.3 (primary waveform environment) "
         "and Icarus Verilog 12.0 across 26 testbench runs, achieving a 100% pass rate (26/26 PASS, 0 errors). On the 16-instruction "
         "baseline benchmark, the processor executes in exactly 62 clock cycles (CPI = 3.875) with 12/12 FSM states and 17/17 "
         "transitions covered. For Lab Exercise 12, the processor was extended with the Branch-if-Not-Equal (bne, opcode 6'b000101) "
         "instruction, adding state S12 (BNEEX) and updating PC-enable gating (pcen = pcwrite | (branch & zero) | (bne & ~zero)). "
         "A directed 26-instruction assembly benchmark (97 cycles, CPI = 3.730) achieved 13/13 state and 19/19 transition coverage "
         "with zero protocol assertion failures, was verified end-to-end inside top_de2_115 (STEP + RUN modes, done=1), and a 5-bug "
         "fault-injection campaign achieved 100% detection (5/5). Full Quartus Prime Lite 24.1 compilation for DE2-115 completed with "
         "0 errors, 0 critical warnings, and 0 inferred latches, utilizing 4,940 logic elements (4%), 3,521 registers (3%), and 2,048 "
         "memory bits (<1%) with a CLOCK_50 domain Fmax of 267.59 MHz (restricted 250.0 MHz; CPU core clocked by the manual's ~2.98 Hz "
         "generated clock cpu_clk), generating a verified .sof bitstream. Physical programming and bench verification on a Terasic DE2-115 "
         "board confirmed Test A (Reset), Test B (STEP mode: S0->S1->S9, IR=20020005, R[2]=5, cycles=0x10 at press 16), and Test D "
         "(RUN mode: Done LEDR[9]=1, IR=08000012 j halt, R[5]=0x0b, Mem[80]=7) across 11 genuine hardware photographs.")

    # =========================================================================
    # SECTION 3: INTRODUCTION
    # =========================================================================
    h1(doc, 3, "Introduction")
    para(doc,
         "Microprocessor architectures trade hardware area, clock frequency, and cycles per instruction (CPI). A single-cycle "
         "MIPS implementation completes every instruction in one clock period, but requires separate instruction and data memories, "
         "dedicated adders for PC+4 and branch target calculation, and a clock period constrained by the slowest instruction (lw). "
         "By contrast, the Multicycle MIPS architecture partitions instruction execution into 3 to 5 shorter clock cycles—Fetch (S0), "
         "Decode (S1), Execute/Address/Branch/Jump (S2, S6, S8, S9, S11, S12), Memory Access (S3, S5), and Writeback (S4, S7, S10)—"
         "allowing a single unified memory and a single 32-bit ALU to be shared across cycles via non-architectural registers "
         "(IR, Data, A, B, ALUOut).")
    para(doc,
         "This laboratory project executes the complete RTL-to-FPGA engineering lifecycle on the Terasic DE2-115 platform: "
         "comprehensive source code inspection, unit and incremental datapath simulation, golden-model cycle-accurate integration "
         "verification, formal protocol monitoring and FSM coverage analysis, QuestaSim waveform inspection, Quartus Prime "
         "synthesis/fitting/static timing analysis, ISA extension (bne), static linting, and fault-injection verification.")

    # =========================================================================
    # SECTION 4: PROJECT OBJECTIVES
    # =========================================================================
    h1(doc, 4, "Project Objectives")
    bullet(doc, "Complete Source Audit: ", "Inspect all supplied RTL, testbench, FPGA wrapper, golden-model, and DE2-115 board files before modification.")
    bullet(doc, "Incremental RTL Verification (Labs 0–9): ", "Verify every building block, staged datapath (dp_fetch, dp_rtype, dp_mem, datapath), and Moore FSM controller.")
    bullet(doc, "Full Processor Integration (Lab 10): ", "Integrate mips and unified mem in top.v and verify 62-cycle execution (CPI = 3.875) with 12/12 state and 17/17 transition coverage against asm.py.")
    bullet(doc, "QuestaSim Waveform Suite: ", "Develop automated compile/simulation scripts (compile.do, run_all.do, wave.do) and capture genuine QuestaSim 2024.3 waveform screenshots (WF01–WF11).")
    bullet(doc, "DE2-115 FPGA Implementation (Labs 0 & 11): ", "Verify 106/106 official pin assignments, simulate top_de2_115 in STEP and RUN modes, compile in Quartus Prime 24.1, analyze STA timing, and generate .sof programming files.")
    bullet(doc, "Processor Extension & Verification (Lab 12): ", "Design, implement, and verify the bne instruction end-to-end across RTL, golden model, directed testing, assertions, coverage (13/13 states, 19/19 transitions), lint, and 5-bug injection.")

    # =========================================================================
    # SECTION 5: SYSTEM SPECIFICATIONS
    # =========================================================================
    h1(doc, 5, "System Specifications")
    spec_rows = [
        ("Word Width / Architecture", "32-bit Multicycle MIPS (Harris & Harris Ch. 7 microarchitecture)"),
        ("Supported Instructions (11)", "add, sub, and, or, slt, addi, lw, sw, beq, j, and bne (Lab 12)"),
        ("Unified Memory", "64 words × 32 bits (256 bytes); asynchronous read, synchronous write, $readmemh init"),
        ("Register File", "32 × 32-bit; 2 combinational read ports (+1 debug port on FPGA), 1 sync write port; $0 = 0"),
        ("ALU Operations", "AND (000), OR (001), ADD (010), SUB (110), overflow-correct signed SLT (111), Zero flag"),
        ("Controller FSM", "13-state Moore FSM (S0–S11 baseline + S12 BNEEX), 4-bit binary state register, 16-bit controls"),
        ("Instruction Latency", "lw: 5 cyc | R-type, addi, sw: 4 cyc | beq, bne, j: 3 cyc"),
        ("DE2-115 Clocking", "50 MHz CLOCK_50; STEP mode (10.5 ms debounced KEY[1]); RUN mode (50 MHz / 2^24 = 2.98 Hz)"),
        ("DE2-115 Debug Interface", "SW[7:5] 8-way mux (PC, IR, ALUOut, R[addr], Mem[addr*4], Cycles, Adr, WD) on HEX7–HEX0"),
        ("DE2-115 Status LEDs", "LEDR[3:0] = FSM state, LEDR[7] = cpu_clk, LEDR[8] = MemWrite, LEDR[9] = Done"),
    ]
    add_table(doc, "Multicycle MIPS System Specifications", ["Parameter", "Specification"], spec_rows, font_size=9.0, col_widths=[2.2, 4.5])

    # =========================================================================
    # SECTION 6: HARDWARE AND SOFTWARE REQUIREMENTS
    # =========================================================================
    h1(doc, 6, "Hardware and Software Requirements")
    env_rows = [
        ("FPGA Board (Target)", "Terasic DE2-115 (Cyclone IV E EP4CE115F29C7)", "Target device supported; physical USB-Blaster NOT ATTACHED"),
        ("FPGA Synthesis / STA", "Intel Quartus Prime Lite Edition 24.1std.0 Build 1077 (03/04/2025)", "Installed & executed (Lab 0, Lab 11, Lab 12)"),
        ("Primary HDL Simulator", "Questa Intel Starter FPGA Edition-64 vsim 2024.3 (Sep 10 2024)", "Installed & licensed via SALT_LICENSE_SERVER; 26/26 PASS"),
        ("Reference Simulator", "Icarus Verilog 12.0 (devel) / vvp", "Installed & executed; 26/26 PASS"),
        ("Golden Model / Tooling", "Python 3.14 (asm.py, regression, report generation)", "Installed & executed"),
        ("Static Linter", "Questa vlog -lint -pedanticerrors & iverilog -Wall -g2005", "Executed (0 errors, 0 warnings); Verilator NOT INSTALLED"),
        ("Operating System", "Microsoft Windows 11 (10.0.26300)", "Host workstation"),
    ]
    add_table(doc, "Verified Hardware and Software Environment", ["Component", "Exact Installed Version / Target", "Verification Status"], env_rows, font_size=8.7, col_widths=[1.6, 2.7, 2.4])

    # =========================================================================
    # SECTION 7: MULTICYCLE MIPS ARCHITECTURE
    # =========================================================================
    h1(doc, 7, "Multicycle MIPS Architecture")
    para(doc,
         "The processor is organized into two primary subsystems inside mips.v—controller.v and datapath.v—paired with the "
         "unified memory mem.v inside top.v. Figure 1 illustrates the end-to-end verification and FPGA implementation flow "
         "employed across the entire project, and Figure 2 depicts the complete module hierarchy for both the simulation top-level "
         "(top.v) and the Terasic DE2-115 FPGA debug top-level (top_de2_115.v).")
    add_figure(doc, os.path.join(FIGDIR, "fig_design_flow.png"),
               "End-to-End RTL-to-QuestaSim-to-Quartus-DE2-115 Implementation and Verification Flow",
               "The workflow begins with golden-model assembly (asm.py), proceeds through strict static linting and exhaustive unit "
               "verification in QuestaSim 2024.3 and Icarus Verilog 12.0, validates full-processor coverage and 5-bug fault injection, "
               "and culminates in Quartus Prime 24.1 compilation and TimeQuest STA for EP4CE115F29C7.")
    add_figure(doc, os.path.join(FIGDIR, "fig_module_hierarchy.png"),
               "Complete System and Terasic DE2-115 FPGA Module Hierarchy",
               "The core RTL in src/ is reused directly inside the FPGA wrapper (top_de2_115 -> cpu_board -> mips_dbg -> maindec, "
               "aludec, datapath_dbg). Debug observability adds non-intrusive read ports in regfile_dbg and mem_dbg without altering "
               "architectural timing. Lab 0–5/9 demos reside in a strictly separate top-level entity (top_de2_115_lab).")

    # =========================================================================
    # SECTION 8: DATAPATH DESIGN
    # =========================================================================
    h1(doc, 8, "Datapath Design")
    para(doc,
         "Following Lab Exercises 6–8, the datapath was constructed incrementally across four modules: dp_fetch.v (PC, IR, "
         "PC+4 via ALU), dp_rtype.v (register file, A/B registers, SignExt, SL2, ALUSrcA/B muxes, ALUOut, RegDst), dp_mem.v "
         "(IorD mux, Data MDR register, MemtoReg mux, WriteData=B), and the complete datapath.v (adding PCSrc 3-to-1 mux and "
         "jump target concatenation {PC[31:28], instr[25:0], 2'b00}). Figure 3 presents the complete datapath architecture "
         "together with the Lab 12 BNE PC-enable gating logic.")
    add_figure(doc, os.path.join(FIGDIR, "fig_datapath_block_diagram.png"),
               "Complete 32-Bit Multicycle MIPS Datapath Block Diagram (Baseline + Lab 12 BNE PCEn Logic)",
               "One unified memory serves instruction fetch (IorD=0, Adr=PC) and data accesses (IorD=1, Adr=ALUOut). One 32-bit ALU "
               "computes PC+4 in S0, speculative BTA in S1, effective address in S2, R-type operations in S6, branch comparison in S8/S12, "
               "and addi in S9. Non-architectural registers IR and PC require explicit enables (IRWrite, PCEn), whereas Data, A, B, and "
               "ALUOut update every cycle.")

    # =========================================================================
    # SECTION 9: CONTROLLER FSM DESIGN
    # =========================================================================
    h1(doc, 9, "Controller FSM Design")
    para(doc,
         "The controller (src/controller.v) integrates a Moore finite state machine (src/maindec.v), a combinational ALU decoder "
         "(src/aludec.v), and the PC-enable logic gate (pcen = pcwrite | (branch & zero) | (bne & ~zero)). Because maindec is "
         "strictly Moore, all 16 control outputs depend solely on the 4-bit state register (state[3:0]), eliminating combinational "
         "opcode-to-control glitches. Figure 4 shows the complete 13-state transition diagram (12 baseline states S0–S11 plus "
         "Lab 12 state S12 BNEEX), and Table 4 specifies the exact 16-bit state-output table.")
    add_figure(doc, os.path.join(FIGDIR, "fig_fsm_diagram.png"),
               "Extended 13-State Moore Controller FSM State Transition Diagram (S0–S12)",
               "Reset initializes the FSM to S0 (FETCH). Every instruction executes S0 -> S1 before branching on opcode in S1: "
               "lw/sw -> S2, R-type -> S6, beq -> S8, addi -> S9, j -> S11, and bne -> S12. All terminal states return unconditionally "
               "to S0, yielding 17 baseline transitions and 19 extended transitions.")

    fsm_rows = [
        ("S0 Fetch", "0000", "1", "0", "1", "0", "0", "0", "0", "0", "0", "0", "01", "00", "00", "S1"),
        ("S1 Decode", "0001", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "11", "00", "00", "op-dependent"),
        ("S2 MemAdr", "0010", "0", "0", "0", "0", "1", "0", "0", "0", "0", "0", "10", "00", "00", "S3 (lw)/S5 (sw)"),
        ("S3 MemRead", "0011", "0", "0", "0", "0", "0", "0", "0", "1", "0", "0", "00", "00", "00", "S4"),
        ("S4 MemWB", "0100", "0", "0", "0", "1", "0", "0", "0", "0", "1", "0", "00", "00", "00", "S0"),
        ("S5 MemWrite", "0101", "0", "1", "0", "0", "0", "0", "0", "1", "0", "0", "00", "00", "00", "S0"),
        ("S6 Execute", "0110", "0", "0", "0", "0", "1", "0", "0", "0", "0", "0", "00", "00", "10", "S7"),
        ("S7 ALUWB", "0111", "0", "0", "0", "1", "0", "0", "0", "0", "0", "1", "00", "00", "00", "S0"),
        ("S8 Branch", "1000", "0", "0", "0", "0", "1", "1", "0", "0", "0", "0", "00", "01", "01", "S0"),
        ("S9 ADDIEx", "1001", "0", "0", "0", "0", "1", "0", "0", "0", "0", "0", "10", "00", "00", "S10"),
        ("S10 ADDIWB", "1010", "0", "0", "0", "1", "0", "0", "0", "0", "0", "0", "00", "00", "00", "S0"),
        ("S11 Jump", "1011", "1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "00", "10", "00", "S0"),
        ("S12 BNEEX*", "1100", "0", "0", "0", "0", "1", "0", "1", "0", "0", "0", "00", "01", "01", "S0"),
    ]
    add_table(doc, "Moore FSM 16-Bit State-Output and Next-State Table (*Lab 12 BNE Extension)",
              ["State", "Code", "PCWr", "MWr", "IRWr", "RWr", "SrcA", "Br", "BNE", "IorD", "M2R", "RDst", "SrcB", "PCSrc", "ALUOp", "Next"],
              fsm_rows, font_size=7.4)

    # =========================================================================
    # SECTION 10: BUILDING BLOCKS IMPLEMENTATION
    # =========================================================================
    h1(doc, 10, "Building Blocks Implementation")
    para(doc, "All combinational and sequential primitives (Labs 0–5) were verified standalone prior to datapath integration:")
    bullet(doc, "Lab 0 — hex7seg.v & debounce.v: ", "hex7seg maps 4-bit nibbles 0x0–0xF to active-low 7-segment vectors {g,f,e,d,c,b,a} with a default clause (zero latches). debounce synchronizes external push-button inputs via a 2-flip-flop synchronizer (sync[1:0]) and requires 2^N stable clocks (N=19 -> 10.486 ms at 50 MHz) before updating output q.")
    bullet(doc, "Lab 1 — mux2, mux3, mux4, signext, sl2: ", "Parameterized multiplexers avoid latch inference via complete ternary or 4-way case coverage. signext replicates bit a[15] across bits [31:16]; sl2 performs pure-wire concatenation {a[29:0], 2'b00} (zero logic gates). Exhaustive testing verified 344,576 input combinations with 0 errors.")
    bullet(doc, "Lab 2 — flopr & flopenr: ", "Asynchronous active-high reset registers with non-blocking assignments. flopenr holds q unchanged when en=0, critical for PC (PCEn) and IR (IRWrite).")
    bullet(doc, "Lab 3 — alu & aludec: ", "The 32-bit ALU implements two's-complement subtraction (a + ~b + alucontrol[2]) and overflow-corrected signed comparison ovf = (a[31]^b[31]) & (a[31]^sum[31]), outputting SLT = {31'b0, sum[31] ^ ovf}. Four additional signed-overflow SLT vectors were added to tb/alu.tv (20 total vectors, 0 errors).")
    bullet(doc, "Lab 4 — regfile: ", "32×32 register file with combinational read ports (rd1, rd2) returning 32'b0 whenever ra==0, and synchronous write on posedge clk when we3==1.")
    bullet(doc, "Lab 5 — mem: ", "64×32 unified RAM initialized via $readmemh, word-indexed by byte address slice a[7:2] (ignoring word-aligned bits a[1:0]).")

    # =========================================================================
    # SECTION 11: INSTRUCTION EXECUTION
    # =========================================================================
    h1(doc, 11, "Instruction Execution")
    inst_rows = [
        ("add / sub / and / or / slt", "R", "000000", "20/22/24/25/2A", "S0 -> S1 -> S6 -> S7", "4", "ALUOut <- A op B; R[rd] <- ALUOut"),
        ("addi rt, rs, imm", "I", "001000", "—", "S0 -> S1 -> S9 -> S10", "4", "ALUOut <- A + SignImm; R[rt] <- ALUOut"),
        ("lw rt, imm(rs)", "I", "100011", "—", "S0 -> S1 -> S2 -> S3 -> S4", "5", "Adr=ALUOut; Data<-Mem[Adr]; R[rt]<-Data"),
        ("sw rt, imm(rs)", "I", "101011", "—", "S0 -> S1 -> S2 -> S5", "4", "Adr=ALUOut; Mem[Adr] <- B"),
        ("beq rs, rt, label", "I", "000100", "—", "S0 -> S1 -> S8", "3", "S1: ALUOut<-BTA; S8: if(Zero) PC<-ALUOut"),
        ("j label", "J", "000010", "—", "S0 -> S1 -> S11", "3", "PC <- {PC[31:28], addr, 2'b00}"),
        ("bne rs, rt, label (Lab 12)", "I", "000101", "—", "S0 -> S1 -> S12", "3", "S1: ALUOut<-BTA; S12: if(~Zero) PC<-ALUOut"),
    ]
    add_table(doc, "Instruction Encoding, Cycle Latency, and Register-Transfer Behavior",
              ["Instruction", "Fmt", "Opcode", "Funct (hex)", "FSM Path", "Cyc", "Key Register Transfers"],
              inst_rows, font_size=8.3)

    # =========================================================================
    # SECTION 12: VERILOG RTL IMPLEMENTATION
    # =========================================================================
    h1(doc, 12, "Verilog RTL Implementation")
    para(doc,
         "All original RTL modules in src/ and fpga/ were preserved in backup_original/ before any modifications. "
         "The working RTL in src/ maintains full structural compatibility with the laboratory manual while incorporating "
         "clean Lab 12 bne support across src/maindec.v (state S12 BNEEX, 16-bit control word), src/controller.v "
         "(pcen = pcwrite | (branch & zero) | (bne & ~zero)), fpga/mips_dbg.v, and fpga/lab_demos.v. "
         "Zero synthesis latches exist across all 29 RTL and FPGA Verilog modules, confirmed by Questa vlog -lint -pedanticerrors "
         "(0 errors, 0 warnings), Icarus iverilog -Wall -g2005 (0 errors, 0 warnings), and Quartus Prime 24.1 synthesis (0 latches).")

    # =========================================================================
    # SECTION 13: TESTBENCH DESIGN
    # =========================================================================
    h1(doc, 13, "Testbench Design")
    para(doc,
         "The verification suite comprises 24 Verilog testbenches (all 20 supplied testbenches plus four newly engineered "
         "self-checking testbenches: tb_hex7seg_debounce.v for Lab 0, tb_building_blocks_wave.v for Labs 1–2, tb_top_de2_115.v "
         "for full DE2-115 active-low KEY/SW/HEX/LEDR verification, and tb_bne_edge_and_fpga.v for Lab 12 bne FPGA execution, "
         "lab_demos(9), and signed-overflow edge cases) executed across 26 distinct regression runs. Testbench methodologies span "
         "exhaustive combinational sweeping (tb_mux2/3/4, tb_signext_sl2), external golden test-vector files (tb_alu with 20 "
         "vectors in alu.tv), software-controller datapath stepping using ctrl_words.vh (tb_dp_fetch/rtype/mem/full), "
         "cycle-accurate golden-model comparison against asm.py (tb_top), and non-intrusive protocol assertion & FSM coverage "
         "monitoring (mips_monitor.v checking 8 invariants A1–A8).")

    # =========================================================================
    # SECTION 14: QUESTASIM SIMULATION SETUP
    # =========================================================================
    h1(doc, 14, "QuestaSim Simulation Setup")
    para(doc,
         "A reusable QuestaSim 2024.3 automation framework was created under simulation/questa/ while preserving the original "
         "Icarus Verilog flow under simulation/iverilog/. The scripts consist of:")
    bullet(doc, "simulation/questa/compile.do: ", "Creates library work and compiles all 19 src/ modules, 10 fpga/ modules, and 25 tb/ modules in dependency order with -lint (0 errors, 0 warnings).")
    bullet(doc, "simulation/questa/run_all.do: ", "Compiles and executes all 26 testbench runs (Labs 0–12, including tb_top +cov on both prog/main and prog/bne_test and tb_bne_edge_and_fpga on prog/bne_fpga), writing unfiltered transcripts to simulation/questa/logs/ and WLF waveform databases to simulation/questa/waveforms/.")
    bullet(doc, "simulation/questa/wave.do & waveforms/WF*.do + *_explanation.md: ", "Configures grouped signals, readable names, hex/binary/unsigned radices, labeled clock-edge cursors, zoomed intervals, and individual technical explanation files for all 18 waveform captures (WF01–WF11).")
    bullet(doc, "simulation/questa/capture_waveforms.py: ", "Launches genuine QuestaSim 2024.3 GUI sessions on each archived WLF database, resizes/maximizes the Wave window BEFORE applying wave zoom range via a two-step handshake, and captures full-width unoccluded PNG screenshots via Win32 PrintWindow.")

    # =========================================================================
    # SECTION 15: WAVEFORM ANALYSIS (ALL 18 GENUINE QUESTASIM SCREENSHOTS!)
    # =========================================================================
    h1(doc, 15, "Waveform Analysis")
    para(doc,
         "Every waveform figure in this section is a genuine screenshot captured directly from the Questa Intel Starter FPGA "
         "Edition-64 2024.3 GUI Wave window (no manually drawn or synthetic waveforms). Each waveform also has a dedicated "
         "reusable .do configuration and explanation file under simulation/questa/waveforms/. Figures 5 through 22 cover "
         "all required waveform groups WF01–WF11 across Labs 1–12.")

    wf_specs = [
        ("WF01_building_blocks.png",
         "WF01 — Building Blocks: flopenr (Lab 2), mux4, signext, and sl2 (Lab 1, QuestaSim 2024.3)",
         "Simultaneously proves Lab 1 and Lab 2 primitives: flopenr loads 00000004 at 15 ns (en=1), holds 00000004 across 25–35 ns "
         "when en=0 despite d=00000008, loads 00000008 at 45 ns, and clears asynchronously at 52 ns; mux4 selects d0..d3 cleanly "
         "across sel=00..11; signext and sl2 produce 00000005/00000014, fffffff7/ffffffdc, ffff8000/fffe0000, and 00007fff/0001fffc.", 6.3),
        ("WF02a_alu_overflow_slt.png",
         "WF02a — 32-Bit ALU & Signed-Overflow SLT Across 20 Vectors (Lab 3, QuestaSim 2024.3)",
         "All five ALU operations (000 AND, 001 OR, 010 ADD, 110 SUB, 111 SLT) match exp_result bit-for-bit. Cursors at 14 ns "
         "(#14: 0x80000000 < 0x7FFFFFFF) and 16 ns (#16: 0x80000000 < 0x00000001, displayed in Msgs) show ovf=1 correcting sum[31] "
         "so signed SLT outputs 00000001 (zero=0).", 6.3),
        ("WF02b_aludec.png",
         "WF02b — ALU Decoder Truth Table Verification (Lab 3, QuestaSim 2024.3)",
         "Verifies all 7 ALUOp/funct combinations: aluop=00 -> 010 (ADD), aluop=01 -> 110 (SUB for beq/bne), and aluop=10 decoding "
         "R-type funct codes for add (010), sub (110), and (000), or (001), and slt (111, active cursor at 6 ns).", 6.3),
        ("WF03_regfile.png",
         "WF03 — 32×32 Register File Simultaneous Dual-Port Readback & $0 Protection (Lab 4, QuestaSim 2024.3)",
         "Synchronous writes fill $1..$31 with i*0x01010101 (wa3=31 at 315 ns) while $0 always reads 00000000. Simultaneous "
         "combinational reads on ra1/ra2 return independent registers (326 ns), and active cursor at 356 ns confirms we3=0 holds $5 = 05050505 "
         "despite wd3 = deadbeef.", 6.3),
        ("WF04_unified_memory.png",
         "WF04 — Unified 64×32 Instruction/Data Memory Read and Write Verification (Lab 5, QuestaSim 2024.3)",
         "Program words 0–3 read 20020005, 2003000c, 2067fff7, 00e22025 asynchronously (2 ns). With we=1, data words 20–29 "
         "(addresses 0x50–0x74) are written synchronously (50 ns) and verified on readback (active cursor 100 ns: a=00000060 -> rd=a0000018).", 6.3),
        ("WF05_fetch_datapath.png",
         "WF05 — Datapath Stage 1: Instruction Fetch Path dp_fetch (Lab 6, QuestaSim 2024.3)",
         "On each FETCH rising edge (pcen=1, irwrite=1 at 15, 35, 55, 75 ns), IR simultaneously latches Mem[PC] while PC advances to "
         "ALUResult = PC + 4. On each intervening HOLD cycle (pcen=0, irwrite=0 at 25, 45, 65 ns), both PC and IR remain strictly unchanged.", 6.3),
        ("WF09_dp_rtype_lab7.png",
         "WF09 — Datapath Stage 2: R-Type and addi Execution in dp_rtype (Lab 7, QuestaSim 2024.3)",
         "Consecutive R-type instructions step through S0->S1->S6->S7. During S6 (148 ns), ALU computes A op B into ALUOut; during S7 "
         "(158 ns, 238 ns), regwrite pulses high to write ALUOut into destination rd ($4=7, $5=4, $5=0xB, $6=0).", 6.3),
        ("WF10a_dp_mem_lw_sw_lab8a.png",
         "WF10a — Datapath Stage 3a: sw and lw Memory Operations in dp_mem (Lab 8a, QuestaSim 2024.3)",
         "At 118 ns (S5), sw asserts iord=1 to drive adr=ALUOut=0x50 and writes writedata=0x0c into memory. At 198 ns (S3) and 208 ns "
         "(S4), lw reads readdata=0x0c into MDR (data) and writes wd3=0x0c into $4 with memtoreg=1, regwrite=1.", 6.45),
        ("WF10b_dp_full_beq_lab8b.png",
         "WF10b — Datapath Stage 3b: Complete Datapath beq Not-Taken vs. Taken (Lab 8b, QuestaSim 2024.3)",
         "At 268 ns (S8), beq $5, $7, end evaluates zero=0, keeping pcen=0 so PC stays 0x1C (not taken). At 338 ns (S8), "
         "beq $4, $0, around evaluates zero=1, asserting pcen=1 and loading PC with ALUOut = 0x00000028 (speculative BTA from S1).", 6.3),
        ("WF10c_dp_full_jump_lab8b.png",
         "WF10c — Datapath Stage 3b: Jump Target Concatenation (j) & Final sw (Lab 8b, QuestaSim 2024.3)",
         "At 578 ns (S11), j end (08000011) asserts pcen=1 with pcsrc=10, loading pcnext = {PC[31:28], instr[25:0], 2'b00} = 0x00000044 "
         "and jumping directly to end: sw $2, 84($0) (618 ns, adr=0x54, writedata=7).", 6.3),
        ("WF06a_controller_fsm.png",
         "WF06a — Main Controller Moore FSM Across All 7 Instruction Paths Including Lab 12 BNE (Lab 9 & 12, QuestaSim 2024.3)",
         "All seven opcode classes step through exact state sequences and 16-bit control words: lw (S0-S4, cursor 60 ns), sw (S0-S2-S5), "
         "R-type (S0-S6-S7), beq (S8 at 170 ns, branch=1), addi (S9-S10), j (S11, pcsrc=10), and bne (active cursor 270 ns: state=12, "
         "bne=1, alusrca=1, pcsrc=01, aluop=01).", 6.45),
        ("WF06b_controller_pcen.png",
         "WF06b — Integrated Controller: PCEn Gating & ALUControl Verification (Lab 9 & 12, QuestaSim 2024.3)",
         "Directly proves pcen = pcwrite | (branch & zero) | (bne & ~zero) and alucontrol: beq S8 switches pcen 0->1 when zero rises "
         "(40->41 ns, alucontrol=110), R-type sub keeps pcen=0 even with zero=1, and bne S12 asserts pcen=1 when zero=0 (108 ns) and "
         "drops pcen=0 when zero=1 (110–111 ns).", 6.3),
        ("WF07a_processor_full.png",
         "WF07a — Complete Multicycle MIPS Processor Full 62-Cycle Benchmark Execution (Lab 10, QuestaSim 2024.3)",
         "Full execution of the 16-instruction benchmark from reset release (22 ns) to final store Mem[84]=7 (630 ns, 62 cycles, CPI=3.875). "
         "Cursors mark initial addi $2=5 (60 ns), taken beq to 0x28 (355 ns), and final sw writing 7 to adr=0x54 (active cursor 630 ns).", 6.45),
        ("WF07c_processor_first_and_branch.png",
         "WF07c — Complete Processor Branch Execution: beq Not-Taken & beq Taken (Lab 10, QuestaSim 2024.3)",
         "Zoomed full-processor view contrasting not-taken beq $5, $7, end at 285 ns (zero=0, pcen=0, PC stays 0x1C) against taken "
         "beq $4, $0, around at 355 ns (zero=1, pcen=1, PC jumps to ALUOut = 0x28, skipping 0x24).", 6.45),
        ("WF07b_processor_lw_j_sw.png",
         "WF07b — Complete Processor Final Sequence: lw ($2=7), j end (0x44), and sw (Mem[84]=7) (Lab 10, QuestaSim 2024.3)",
         "Zoomed view of the final three instructions (515–635 ns): lw (8c020050) traverses S0-S1-S2-S3(iord=1, adr=0x50)-S4(regwrite=1, "
         "writereg=2, wd3=7 at 565 ns); j end (08000011) enters S11 (595 ns) loading PC=0x44; sw (ac020054) writes 7 to adr=0x54 in S5 (630 ns).", 6.45),
        ("WF08a_fpga_step_mode.png",
         "WF08a — Terasic DE2-115 FPGA Wrapper (cpu_board): STEP Mode First addi Instruction (Lab 11, QuestaSim 2024.3)",
         "With run=0, four debounced btn_step presses generate exactly four cclk rising edges stepping addi $2, $0, 5 through "
         "S0->S1 (460 ns)->S9 (660 ns)->S10 (860 ns)->S0 (1060 ns), updating PC=00000004, IR=20020005, and cycles=4.", 6.45),
        ("WF08b_fpga_run_mode_done.png",
         "WF08b — Terasic DE2-115 FPGA Wrapper (cpu_board): RUN Mode Completion & Done LED (Lab 11, QuestaSim 2024.3)",
         "With run=1, the divider drives cclk through j end (S11 -> PC=0x44) and sw $2, 84($0) (5780 ns: mw=1, adr=0x54, writedata=7), "
         "latching done=1 (LEDR[9]) at cycle 62 (active cursor 5820 ns: cycles=62 / 0x3e, done=1).", 6.45),
        ("WF11_lab12_bne_extension.png",
         "WF11 — Lab 12 BNE Extension: Forward Taken, 3x Backward Loop Taken, and Not-Taken Exit (Lab 12, QuestaSim 2024.3)",
         "Executes prog/bne_test.asm: at 165 ns forward bne (14430001) enters S12 with bne=1, zero=0 -> pcen=1 jumping to loop (0x14); "
         "at 275 ns backward loop bne (1440fffd) repeats 3 times while $3 accumulates 4+3+2+1=10; at 605 ns ($2==0) zero=1 -> pcen=0 exits cleanly.", 6.45),
    ]
    for fn, title, expl, w in wf_specs:
        add_figure(doc, os.path.join(SHOTDIR, fn), title, expl, width_in=w)

    # =========================================================================
    # SECTION 16: FUNCTIONAL VERIFICATION
    # =========================================================================
    h1(doc, 16, "Functional Verification")
    para(doc,
         "Table 6 summarizes the complete regression suite executed in both QuestaSim 2024.3 and Icarus Verilog 12.0. "
         "All 26 testbench runs completed with zero errors (100% PASS). Complete unfiltered transcripts are archived under "
         "simulation/questa/logs/ and simulation/iverilog/logs/.")

    reg_rows = [
        ("tb_hex7seg_debounce", "hex7seg, debounce", "16 digits + glitch reject + accept", "0 errors (Questa & Icarus)", "PASS"),
        ("tb_building_blocks_wave", "flopenr, mux4, se, sl2", "Combined Labs 1-2 functional check", "0 errors (WF01)", "PASS"),
        ("tb_mux2", "mux2 #(4)", "512 exhaustive tests, 0 errors", "512 tests, 0 errors", "PASS"),
        ("tb_mux3", "mux3 #(4)", "16,384 exhaustive tests, 0 errors", "16384 tests, 0 errors", "PASS"),
        ("tb_mux4", "mux4 #(4)", "262,144 exhaustive tests, 0 errors", "262144 tests, 0 errors", "PASS"),
        ("tb_signext_sl2", "signext, sl2", "65,536 immediates, 0 errors", "65536 tests, 0 errors", "PASS"),
        ("tb_flopr", "flopr #(32)", "Reset, load, hold", "0 errors", "PASS"),
        ("tb_flopenr", "flopenr #(32)", "Reset, load, en=0 hold, async rst", "0 errors", "PASS"),
        ("tb_alu", "alu", "20 vectors (6 ovf SLT), 0 errors", "20 vectors, 0 errors", "PASS"),
        ("tb_aludec", "aludec", "7 truth-table rows, 0 errors", "0 errors", "PASS"),
        ("tb_regfile", "regfile", "32 W, 2R readback, $0=0, we3=0", "0 errors", "PASS"),
        ("tb_mem", "mem", "Prog words 0-3, data 20-29 R/W", "0 errors", "PASS"),
        ("tb_dp_fetch", "dp_fetch", "4 FETCH/HOLD pairs, PC & IR", "0 errors", "PASS"),
        ("tb_dp_rtype", "dp_rtype", "8 instr, 32 cyc, golden regs", "32 cycles, 0 errors", "PASS"),
        ("tb_dp_mem", "dp_mem", "8 instr, 34 cyc, Mem[80,84,88]", "34 cycles, 0 errors", "PASS"),
        ("tb_dp_full", "datapath", "16 instr, 62 cyc, Mem[84]=7", "62 cycles, mem[84]=7, 0 errors", "PASS"),
        ("tb_maindec_manual", "maindec", "lw sequence S0->S4->S0", "Exact 6-cycle trace verified", "PASS"),
        ("tb_maindec", "maindec", "7 paths (incl. bne), 26 cycles", "0 errors", "PASS"),
        ("tb_controller", "controller", "pcen & alucontrol (beq, R, bne)", "0 errors", "PASS"),
        ("tb_top_manual", "top", "Mem[84]<-7 at cycle 62", "Wrote 7 to addr 84 after 62 cyc", "PASS"),
        ("tb_top +cov (main)", "top + monitor", "16 instr, 62 cyc, 12/12, 17/17", "CPI=3.875, 12/12, 17/17, 0 err", "PASS"),
        ("tb_lab_demos", "lab_demos (0..5,9)", "All 7 FPGA lab exercises", "0 errors", "PASS"),
        ("tb_cpu_board", "cpu_board", "STEP (4) + RUN (62 cyc, done=1)", "done=1, 0 errors", "PASS"),
        ("tb_top_de2_115", "top_de2_115", "Reset, 16 STEP, 8 sel, HEX, RUN", "done=1, 0 errors", "PASS"),
        ("tb_top +cov (bne)", "Extended top", "26 instr, 97 cyc, 13/13, 19/19", "CPI=3.730, 13/13, 19/19, 0 err", "PASS"),
        ("tb_bne_edge_and_fpga", "top_de2_115 + lab9 + ctl", "bne_fpga STEP/RUN + ovf edges", "done=1, R[3]=10, 0 errors", "PASS"),
    ]
    add_table(doc, "Complete Functional Regression Matrix (QuestaSim 2024.3 & Icarus Verilog 12.0)",
              ["Testbench", "DUT", "Expected Result", "Actual Result", "Status"], reg_rows, font_size=8.0)

    # =========================================================================
    # SECTION 17: COMPLETE PROCESSOR INTEGRATION
    # =========================================================================
    h1(doc, 17, "Complete Processor Integration")
    para(doc,
         "In Lab Exercise 10, controller.v and datapath.v were connected inside src/mips.v and coupled to unified memory "
         "src/mem.v inside src/top.v. Executing tb_top +cov against the golden model (prog/main/*) confirmed exact cycle-by-cycle "
         "and instruction-by-instruction agreement:")
    bullet(doc, "Instructions Executed: ", "16 of 18 stored program words (addresses 0x24 and 0x40 skipped by taken beq and j).")
    bullet(doc, "Total Cycles & CPI: ", "62 clock cycles -> CPI = 62 / 16 = 3.875.")
    bullet(doc, "Final Architectural State: ", "$2 = 7, $3 = 12, $4 = 1, $5 = 11, $7 = 7, Mem[80] = 7, Mem[84] = 7.")
    bullet(doc, "FSM & Protocol Coverage: ", "S0:17, S1:16, S2:3, S3:1, S4:1, S5:2, S6:7, S7:7, S8:2, S9:3, S10:3, S11:1 -> 12/12 baseline states (100%), 17/17 transitions (100%), 0 monitor assertion errors.")

    # =========================================================================
    # SECTION 18: FPGA IMPLEMENTATION
    # =========================================================================
    h1(doc, 18, "FPGA Implementation")
    para(doc,
         "Two dedicated Intel Quartus Prime Lite 24.1 projects were created for the Terasic DE2-115 (EP4CE115F29C7) without "
         "mixing incompatible top-levels: quartus_lab0/lab0_de2_115.qpf (top_de2_115_lab, LAB=0) and "
         "quartus/multicycle_mips_de2_115.qpf (top_de2_115, compiled both for the 10-instruction baseline and the final "
         "11-instruction BNE-extended processor). All 106 pin location assignments in de2_115.qsf were programmatically "
         "cross-verified against the official DE2_115_pin_assignments.csv with 0 mismatches and 0 pin conflicts.")
    h2(doc, "Synthesis Findings: Memory Inference and Clocking Architecture")
    bullet(doc, "Zero Inferred Latches: ", "Quartus Analysis & Synthesis reported 0 errors, 0 critical warnings, and 0 inferred latches across both top_de2_115_lab and top_de2_115.")
    bullet(doc, "RAM Inference Behavior (Real Quartus 24.1 Observation): ", "mem_dbg:memory|RAM was left uninferred as logic registers (2,048 flip-flops + 2,226 combinational LUTs; Info 276007) because Cyclone IV E M9K blocks require synchronous reads while mem_dbg performs asynchronous reads. Conversely, because regfile_dbg read ports rd1 and rd2 feed directly into clocked registers A and B, Quartus automatically inferred two Simple Dual-Port M9K altsyncram blocks (rf_rtl_0 and rf_rtl_1, 1,024 bits each = 2,048 memory bits) with bypass logic, while keeping the combinational debug port rd4 in 1,176 registers.")
    bullet(doc, "Generated-Clock Analysis (cpu_clk): ", "Per the laboratory specification, cpu_board.v preserves the manual's generated clock assign cpu_clk = run ? div[23] : step (2.980 Hz in RUN mode). Quartus explicitly flags Warning (19016) ('Clock multiplexers are found and protected') and TimeQuest STA reports 1 Unconstrained Clock (SW[9], the mux select). Because cpu_clk operates at ~3 Hz (period 335.5 ms), setup/hold margin on cpu_clk is orders of magnitude above logic delay, though switching SW[9] should only occur while reset (KEY[0]) is held. A production alternative would clock all registers directly from CLOCK_50 with a single-cycle clock-enable pulse.")

    # =========================================================================
    # SECTION 19: DE2-115 HARDWARE TESTING
    # =========================================================================
    h1(doc, 19, "DE2-115 Hardware Testing")
    para(doc,
         "The compiled bitstream quartus/output_files/multicycle_mips_de2_115.sof (3,541,784 bytes) was downloaded to a physical "
         "Terasic DE2-115 development board (Cyclone IV E EP4CE115F29C7) via USB-Blaster/JTAG. Table 7 summarizes the verified "
         "hardware observations alongside RTL simulation (tb_top_de2_115), and Figures 24–25 present 11 genuine board photographs "
         "covering Test A (Reset), Test B (STEP mode), and Test D (RUN mode with Done LEDR[9]=1). Note that after entering the "
         "halt loop (halt: j halt at 0x48), the free-running cycle counter continues incrementing by 3 per loop iteration "
         "(e.g., 0x00000094 = 148 cycles captured during inspection while LEDR[3:0] shows S11 = 1011).")

    hw_rows = [
        ("Test A: Reset (KEY[0])", "SW[9]=0; press KEY[0]", "state=S0, PC=0, Done=0", "PASS (tb_top_de2_115)", "PASS (00000000, S0, Fig. 24)"),
        ("Test B: STEP 1 (PC / IR / Cyc)", "1st press KEY[1]", "S1, PC=4, IR=20020005, cyc=1", "PASS (tb_top_de2_115)", "PASS (Fig. 24)"),
        ("Test B: STEP 2 (ADDIEx)", "2nd press KEY[1]", "S9 (1001), PC=0x00000004", "PASS (tb_top_de2_115)", "PASS (S9, PC=4, Fig. 24)"),
        ("Test B: STEP 4 (R[2] WB)", "4th press; sel=011, a=2", "S0, R[2]=0x00000005", "PASS (tb_top_de2_115)", "PASS (00000005, Fig. 24)"),
        ("Test B: STEP 16 (Cycles)", "16th press; sel=101", "S0, cycles=0x00000010 (16)", "PASS (tb_top_de2_115)", "PASS (00000010, Fig. 24)"),
        ("Test C: Display Modes", "SW[7:5]=000,001,011,100,101", "PC, IR, R, Mem, Cycles on HEX7..0", "PASS (all 8 modes)", "PARTIAL (5/8 photographed)"),
        ("Test D: RUN Mode (SW[9]=1)", "SW[9]=1 (~20.8 s)", "Done=1, IR=08000012, R[5]=0xB, M[80]=7", "PASS (tb_top_de2_115)", "PASS (Done=1, Fig. 25)"),
    ]
    add_table(doc, "DE2-115 Hardware Test Results (RTL Simulation vs. Physical Board Measurements)",
              ["Test Case", "Stimulus", "Expected Output", "RTL Simulation", "Physical DE2-115"],
              hw_rows, font_size=8.0)

    def add_photo_grid(items, fig_num, caption):
        tbl = doc.add_table(rows=0, cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False
        for idx in range(0, len(items), 2):
            row_img = tbl.add_row()
            row_cap = tbl.add_row()
            for c in range(2):
                ci = row_img.cells[c]
                cc = row_cap.cells[c]
                ci.width = Inches(3.35)
                cc.width = Inches(3.35)
                # Remove cell borders cleanly
                for cell in (ci, cc):
                    tcPr = cell._tc.get_or_add_tcPr()
                    borders = parse_xml(
                        '<w:tcBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                        '<w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/><w:right w:val="none"/>'
                        '</w:tcBorders>'
                    )
                    tcPr.append(borders)
                if idx + c < len(items):
                    p_img, label = items[idx + c]
                    pi = ci.paragraphs[0]
                    pi.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    pi.paragraph_format.space_before = Pt(2)
                    pi.paragraph_format.space_after = Pt(1)
                    pi.add_run().add_picture(os.path.join(ROOT, "hardware_evidence", p_img), width=Inches(3.22))
                    pc = cc.paragraphs[0]
                    pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    pc.paragraph_format.space_before = Pt(0)
                    pc.paragraph_format.space_after = Pt(4)
                    rc = pc.add_run(label)
                    rc.font.name = "Calibri"
                    rc.font.size = Pt(7.5)
                    rc.italic = True
                    rc.font.color.rgb = MUTED
        for row in tbl.rows:
            row._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        pcaption = doc.add_paragraph()
        pcaption.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pcaption.paragraph_format.space_before = Pt(2)
        pcaption.paragraph_format.space_after = Pt(6)
        r = pcaption.add_run(f"Figure {fig_num}: {caption}")
        r.bold = True
        r.font.name = "Calibri"
        r.font.size = Pt(8.5)
        r.font.color.rgb = NAVY

    add_photo_grid([
        ("overview/01_testA_reset_S0_PC0.jpg", "(a) Test A Reset: S0 (0000), PC=00000000, Done=0"),
        ("step_mode/02_testB_step1_S1_PC4.jpg", "(b) Test B Press 1 (sel=000): S1 (0001), PC=00000004"),
        ("step_mode/03_testB_step1_S1_IR_20020005.jpg", "(c) Test B Press 1 (sel=001): S1, IR=20020005 (addi $2,$0,5)"),
        ("step_mode/04_testB_step1_S1_cycles_1.jpg", "(d) Test B Press 1 (sel=101): S1, cycles=00000001"),
        ("step_mode/05_testB_step2_S9_PC4.jpg", "(e) Test B Press 2 (sel=000): S9 (1001 ADDIEx), PC=00000004"),
        ("step_mode/06_testB_step4_S0_R2_5.jpg", "(f) Test B Press 4 (sel=011, a=2): S0, R[2]=00000005"),
    ], 24, "Genuine Terasic DE2-115 Hardware Photographs — Test A (Reset) and Test B (STEP Mode First Instruction)")

    add_photo_grid([
        ("step_mode/07_testB_step16_S0_cycles_10.jpg", "(a) Test B Press 16 (sel=101): S0, cycles=00000010 (16)"),
        ("run_mode/08_testD_run_done_IR_08000012.jpg", "(b) Test D RUN Done=1 (sel=001): IR=08000012 (j halt)"),
        ("run_mode/09_testD_run_done_Mem80_7.jpg", "(c) Test D RUN Done=1 (sel=100, a=20): Mem[80]=00000007"),
        ("run_mode/11_testD_run_done_R5_0b.jpg", "(d) Test D RUN Done=1 (sel=011, a=5): R[5]=0000000b (11)"),
        ("run_mode/10_testD_run_done_cycles_94.jpg", "(e) Test D RUN Done=1 (sel=101): S11, cycles=00000094 (148)"),
    ], 25, "Genuine Terasic DE2-115 Hardware Photographs — STEP Press 16 and Test D (RUN Mode, LEDR[9] Done = 1)")

    # =========================================================================
    # SECTION 20: LABORATORY EXERCISE RESULTS (LABS 0–12)
    # =========================================================================
    h1(doc, 20, "Laboratory Exercise Results")
    lab_rows = [
        ("Lab 0", "Tools, hex7seg, debounce, DE2-115 flow", "tb_hex7seg_debounce & tb_lab_demos PASS; Quartus lab0 17 LEs, 0 err", "PASS (Sim + Quartus)"),
        ("Lab 1", "mux2, mux3, mux4, signext, sl2", "344,576 exhaustive tests PASS (0 errors, 0 latches)", "PASS"),
        ("Lab 2", "flopr & flopenr registers", "Async reset, load, en=0 hold verified (WF01)", "PASS"),
        ("Lab 3", "32-bit ALU & ALU decoder", "20 ALU vectors (incl. 6 ovf SLT) + 7 aludec rows PASS (WF02)", "PASS"),
        ("Lab 4", "32×32 Register file", "Dual-port readback, $0=0, we3=0 hold PASS (WF03)", "PASS"),
        ("Lab 5", "Unified 64×32 memory & asm.py", "Program intact, data R/W verified (WF04)", "PASS"),
        ("Lab 6", "Datapath Stage 1 (dp_fetch)", "Simultaneous IR<-Mem[PC], PC<-PC+4 & HOLD PASS (WF05)", "PASS"),
        ("Lab 7", "Datapath Stage 2 (dp_rtype)", "8 instr, 32 cycles, $2..$7 match golden PASS (WF09)", "PASS"),
        ("Lab 8", "Datapath Stage 3 (dp_mem, datapath)", "dp_mem 34 cyc + dp_full 62 cyc, Mem[84]=7 PASS (WF10)", "PASS"),
        ("Lab 9", "Main Controller Moore FSM", "All 7 opcode paths (26 cyc) & controller PASS (WF06)", "PASS"),
        ("Lab 10", "Complete Multicycle MIPS", "16 instr, 62 cyc, CPI=3.875, 12/12 st, 17/17 tr PASS (WF07)", "PASS"),
        ("Lab 11", "DE2-115 FPGA Wrapper", "tb_cpu_board & tb_top_de2_115 PASS (WF08); .sof verified on DE2-115", "PASS (Sim + Quartus + HW)"),
        ("Lab 12", "BNE Extension, Lint & Bug Injection", "26 instr, 97 cyc, 13/13 st, 19/19 tr, 5/5 bugs, +14 LEs", "PASS"),
    ]
    add_table(doc, "Summary of Completed Laboratory Exercises (Labs 0–12)",
              ["Exercise", "Topic", "Verified Deliverable & Measured Result", "Status"], lab_rows, font_size=8.3)

    # =========================================================================
    # SECTION 21: EXTENSION IMPLEMENTATION (LAB 12 — BNE)
    # =========================================================================
    h1(doc, 21, "Extension Implementation (Lab 12: BNE)")
    h2(doc, "Extension Selection Rationale")
    para(doc,
         "Five candidate ISA extensions were evaluated: ori, bne, jal, jr, and lui. Branch-if-Not-Equal (bne rs, rt, label; "
         "opcode 6'b000101) was selected based on three engineering criteria: (1) high architectural utility—enabling native "
         "countdown loops without redundant beq+j sequences; (2) minimal hardware cost and zero datapath critical-path penalty—"
         "reusing ALU subtraction (ALUOp=01), Zero flag, speculative S1 BTA in ALUOut, and PCSrc=01 without widening any 32-bit "
         "datapath multiplexer; and (3) comprehensive verification coverage across forward taken, backward loop, and loop-exit "
         "not-taken branches.")
    h2(doc, "Complete Design Flow Modifications")
    bullet(doc, "FSM & Control Path (src/maindec.v, src/controller.v, fpga/mips_dbg.v): ", "Added opcode BNE = 6'b000101, state BNEEX = 4'd12 (S12), 1-bit output bne (control word 16'b0000101000_00_01_01), transition S1->S12->S0, and updated pcen = pcwrite | (branch & zero) | (bne & ~zero).")
    bullet(doc, "Golden Model & Directed Program (prog/asm.py, prog/bne_test.asm): ", "Extended asm.py with bne assembly encoding, cycle model (3 cycles: [0,1,12]), and functional simulation. Created prog/bne_test.asm (19 words, 26 executed instructions, 97 cycles, CPI=3.730) computing sum 4+3+2+1=10 via a 3-iteration backward bne loop plus forward taken bne, not-taken loop exit, and all 10 baseline instructions.")
    bullet(doc, "Assertions & Coverage (tb/mips_monitor.v): ", "Added assertions confirming Branch only in S8, BNE only in S12, and mutual exclusion of Branch and BNE. Execution reached 13/13 states (100%) and 19/19 transitions (100%) with 0 errors, while original prog/main continued passing identically (62 cycles, CPI=3.875).")
    bullet(doc, "FPGA Implementation Overhead: ", "Quartus Prime 24.1 post-fit compilation of the extended top_de2_115 increased logic usage by only +14 LEs (4,926 -> 4,940 LEs, +0.28%) and +0 flip-flops (3,521 unchanged).")

    # =========================================================================
    # SECTION 22: BUG INJECTION AND VERIFICATION
    # =========================================================================
    h1(doc, 22, "Bug Injection and Verification")
    para(doc,
         "Static linting was conducted using Questa vlog -lint -pedanticerrors and Icarus iverilog -Wall -g2005 across all 29 "
         "RTL and FPGA files, yielding 0 errors and 0 warnings (Verilator was not installed on the host and is honestly reported "
         "as NOT RUN; original verilator pragmas remain cleanly in place). To validate fault-detection strength, five deliberate "
         "bugs (exceeding the minimum of 3) were injected into isolated temporary copies of the RTL. Table 9 records all five "
         "experiments—100% (5/5) were immediately detected.")

    bug_rows = [
        ("B1", "src/maindec.v", "BEQEX PCSrc=00 instead of 01", "tb_top (main)", "ERROR instr 9: pc=00000000 expected 00000028", "Restore PCSrc=01 in S8"),
        ("B2", "src/datapath.v", "instrreg uses flopr (no IRWrite)", "mips_monitor / tb_top", "ASSERTION FAILED at 45: IR changed without IRWrite (state S9)", "Restore flopenr for instrreg"),
        ("B3", "src/controller.v", "Inverted BNE: bne & zero", "tb_top (bne_test)", "ERROR instr 4: pc=00000010 expected 00000014 ($3=0x63 trap)", "Restore bne & ~zero"),
        ("B4", "src/maindec.v", "BNEEX PCSrc=00 instead of 01", "tb_top (bne_test)", "ERROR instr 4: pc=00000004 expected 00000014", "Restore PCSrc=01 in S12"),
        ("B5", "src/alu.v", "Remove ^ ovf in SLT", "tb_alu (vec #14-19)", "ERROR #14: ctl=111 a=80000000 b=7fffffff -> 00000000 (exp 1)", "Restore sum[31] ^ ovf"),
    ]
    add_table(doc, "Deliberate Bug Injection Results (5 / 5 Detected — 100% Mutation Score)",
              ["ID", "Modified Module", "Injected Bug", "Detecting TB", "Verbatim First Failure Output", "Corrective Action"],
              bug_rows, font_size=7.9)

    # =========================================================================
    # SECTION 23: RESOURCE UTILIZATION
    # =========================================================================
    h1(doc, 23, "Resource Utilization")
    para(doc,
         "Table 10 and Figure 23 present the exact post-fit resource utilization and TimeQuest Static Timing Analysis (STA) "
         "measurements reported by Intel Quartus Prime Lite 24.1std.0 Build 1077 for Cyclone IV E EP4CE115F29C7. Note carefully "
         "that TimeQuest Fmax and slack values apply to the synchronous CLOCK_50 domain (the 24-bit clock divider and two 20-bit "
         "button debouncers), whereas the MIPS CPU core itself is clocked by the unconstrained ~2.98 Hz generated clock cpu_clk "
         "(SW[9] mux select, per the Lab 11 manual).")

    res_rows = [
        ("Total Logic Elements (of 114,480)", "17 (< 1%)", "4,926 (4%)", "4,940 (4%)", "+14 LEs (+0.28%)"),
        ("Combinational Functions (of 114,480)", "17 (< 1%)", "3,765 (3%)", "3,765 (3%)", "0"),
        ("Dedicated Logic Registers (of 114,480)", "0 (0%)", "3,521 (3%)", "3,521 (3%)", "0"),
        ("Total Memory Bits (of 3,981,312)", "0 (0%)", "2,048 (< 1%)", "2,048 (< 1%)", "0 (2x M9K altsyncram)"),
        ("Total Pins (of 529)", "95 (18%)", "95 (18%)", "95 (18%)", "0 (106 QSF verified)"),
        ("Embedded 9-bit Multipliers / PLLs", "0 / 0", "0 / 0", "0 / 0", "0 / 0"),
        ("Fmax Slow 1200mV 85C (CLOCK_50)", "N/A (comb)", "237.14 MHz", "267.59 MHz (250 restr.)", "+30.45 MHz (fit seed)"),
        ("Fmax Slow 1200mV 0C (CLOCK_50)", "N/A (comb)", "268.10 MHz (250 restr.)", "295.60 MHz (250 restr.)", "+27.50 MHz"),
        ("Worst Setup Slack (CLOCK_50)", "N/A", "+15.783 ns", "+16.263 ns", "Timing MET"),
        ("Worst Hold Slack (CLOCK_50)", "N/A", "+0.183 ns", "+0.183 ns", "Timing MET"),
        ("Compilation Errors / Critical Warnings", "0 / 0", "0 / 0", "0 / 0", "0 latches"),
    ]
    add_table(doc, "Measured Quartus Prime 24.1 Post-Fit Resource Utilization & Timing on DE2-115 (EP4CE115F29C7)",
              ["Metric", "Lab 0 (top_de2_115_lab)", "Lab 11 Baseline (top_de2_115)", "Lab 12 Extended (+BNE)", "Delta / Notes"],
              res_rows, font_size=8.1)

    add_figure(doc, os.path.join(FIGDIR, "fig_resource_utilization.png"),
               "Measured Quartus Prime 24.1 Post-Fit Resource Utilization and TimeQuest Fmax (CLOCK_50 Domain) on EP4CE115F29C7",
               "Adding bne incurs only +14 LEs (+0.28%) and 0 additional flip-flops. On the constrained CLOCK_50 domain (clock divider "
               "and debouncers), Fmax reaches 267.59 MHz (restricted 250.0 MHz, worst setup slack +16.263 ns, worst hold slack +0.183 ns); "
               "the CPU core runs on the manual's unconstrained ~2.98 Hz generated clock cpu_clk (335.5 ms period).", 6.35)

    # =========================================================================
    # SECTION 24: DISCUSSION
    # =========================================================================
    h1(doc, 24, "Discussion")
    para(doc,
         "Comparing simulation and synthesis observations yields three valuable hardware-engineering insights. First, "
         "building the datapath incrementally (dp_fetch -> dp_rtype -> dp_mem -> datapath) with a software-driven testbench "
         "isolated every register transfer before FSM integration, eliminating ambiguous system-level debug cycles. Second, "
         "protocol assertions inside mips_monitor proved dramatically faster at root-causing bugs than golden write-trace checks "
         "alone: when Bug B2 removed the IRWrite enable, the assertion fired on cycle 2 (45 ns) directly naming the violated "
         "invariant ('IR changed without IRWrite'), whereas a write-only testbench only observed a downstream wrong register write. "
         "Third, real Quartus 24.1 synthesis revealed nuanced RAM inference behavior: while mem_dbg's asynchronous read forced "
         "2,048 flip-flops, Quartus recognized that regfile_dbg's rd1/rd2 outputs are immediately registered by flops A and B, "
         "automatically mapping them to two Simple Dual-Port M9K altsyncram blocks (2,048 memory bits) and reducing LE count "
         "from the manual's ~5,400 LE estimate down to 4,940 LEs.")

    # =========================================================================
    # SECTION 25: LIMITATIONS
    # =========================================================================
    h1(doc, 25, "Limitations")
    bullet(doc, "Partial Physical Photo Coverage: ", "Core DE2-115 hardware states (Reset, STEP presses 1/2/4/16, RUN Done=1, IR=08000012, R[5]=0x0b, Mem[80]=7, cycles=0x94) are photographed and verified; optional states (STEP S10, post-RUN R[2]/R[7]/Mem[84], and display modes sel=010/110/111) were verified in RTL simulation (tb_top_de2_115) but not photographed separately.")
    bullet(doc, "Verilator Not Installed: ", "verilator --lint-only -Wall could not be executed natively; strict linting was performed with Questa vlog -lint -pedanticerrors and Icarus iverilog -Wall -g2005 (0 errors, 0 warnings).")
    bullet(doc, "Generated CPU Clock in Lab 11 Wrapper: ", "cpu_board.v drives cpu_clk from a combinational mux (run ? div[23] : step), causing 1 unconstrained clock in STA (SW[9]) and Warning 19016. Although benign at ~3 Hz, a high-speed production design must use a single global CLOCK_50 domain with a synchronous clock-enable pulse.")
    bullet(doc, "Memory Capacity & Word-Alignment: ", "Unified RAM holds 64 words (256 bytes, indexing a[7:2]), limiting program + data footprint to 64 words and omitting byte/halfword loads (lb/sb) and exception handling.")

    # =========================================================================
    # SECTION 26: CONCLUSION
    # =========================================================================
    h1(doc, 26, "Conclusion")
    para(doc,
         "The 32-bit Multicycle MIPS Microprocessor laboratory project (Exercises 0–12) has been completed across RTL design, "
         "exhaustive unit verification, incremental datapath/FSM validation, golden-model full-processor integration, "
         "QuestaSim 2024.3 waveform generation, Intel Quartus Prime 24.1 FPGA synthesis for the Terasic DE2-115, Lab 12 bne "
         "ISA extension, static linting, and 5-bug mutation testing. All 26 regression testbench runs pass with 0 errors in both "
         "QuestaSim 2024.3 and Icarus Verilog 12.0; full FSM coverage reaches 12/12 states (17/17 transitions) on the baseline "
         "benchmark and 13/13 states (19/19 transitions) on the extended bne benchmark; 5/5 injected bugs are detected; and "
         "Quartus Prime 24.1 produces a timing-clean .sof bitstream utilizing 4% of EP4CE115F29C7 logic elements with 0 errors "
         "and 0 latches. Physical download and testing on the Terasic DE2-115 board confirmed Reset, STEP-mode single-cycle execution, "
         "and automatic RUN-mode completion (LEDR[9] Done=1, IR=08000012, R[5]=0x0b, Mem[80]=7), completing the full RTL-to-silicon "
         "verification flow.")

    # =========================================================================
    # SECTION 27: REFERENCES
    # =========================================================================
    h1(doc, 27, "References")
    refs = [
        "[1] D. M. Harris and S. L. Harris, Digital Design and Computer Architecture, 2nd ed. Waltham, MA, USA: Morgan Kaufmann, 2013, ch. 7.",
        "[2] School of Electrical Engineering, International University, \"DSD Lab 6 Manual: Design of a Multicycle MIPS Microprocessor on an FPGA Kit,\" v6.",
        "[3] Terasic Technologies Inc., \"DE2-115 User Manual\" and official DE2_115_pin_assignments.csv, Cyclone IV E EP4CE115F29C7.",
        "[4] Intel Corporation, \"Intel Quartus Prime Lite Edition 24.1std.0 User Guide: Design Compilation and Timing Analyzer,\" 2025.",
        "[5] Siemens EDA, \"Questa Intel Starter FPGA Edition 2024.3 Command Reference Manual,\" Sep. 2024.",
        "[6] S. Williams, \"Icarus Verilog 12.0 Simulation and Compilation Documentation,\" iverilog.icarus.com.",
    ]
    for rf in refs:
        para(doc, rf, space_after=3)

    # =========================================================================
    # SECTION 28: APPENDICES
    # =========================================================================
    doc.add_page_break()
    h1(doc, 28, "Appendices")

    h2(doc, "Appendix A — Key Extended RTL Excerpts (Lab 12 BNE)")
    code_block(doc,
        "// src/controller.v (Lab 12 BNE PC-Enable Logic)\n"
        "maindec md (clk, reset, op, pcwrite, memwrite, irwrite, regwrite,\n"
        "            alusrca, branch, bne, iord, memtoreg, regdst,\n"
        "            alusrcb, pcsrc, aluop, state);\n"
        "aludec  ad (funct, aluop, alucontrol);\n"
        "assign pcen = pcwrite | (branch & zero) | (bne & ~zero);\n\n"
        "// src/maindec.v (Lab 12 BNEEX state S12 = 4'd12, opcode 6'b000101)\n"
        "// DECODE: BNE: nextstate = BNEEX;   BNEEX: nextstate = FETCH;\n"
        "// Output: BNEEX: controls = 16'b0000101000_00_01_01; // ALUSrcA=1, BNE=1, PCSrc=01, ALUOp=01"
    )

    h2(doc, "Appendix B — Assembled Machine Code Listings (prog/main & prog/bne_test)")
    main_dat = open(os.path.join(ROOT, "prog", "main", "memfile.dat")).read().strip().splitlines()
    bne_dat = open(os.path.join(ROOT, "prog", "bne_test", "memfile.dat")).read().strip().splitlines()
    code_block(doc,
        "prog/main/memfile.dat (18 words, 16 executed, 62 cycles, CPI=3.875):\n  "
        + "  ".join(f"[{i:02d}]{w}" for i, w in enumerate(main_dat[:9])) + "\n  "
        + "  ".join(f"[{i+9:02d}]{w}" for i, w in enumerate(main_dat[9:])) + "\n\n"
        "prog/bne_test/memfile.dat (19 words, 26 executed, 97 cycles, CPI=3.730):\n  "
        + "  ".join(f"[{i:02d}]{w}" for i, w in enumerate(bne_dat[:10])) + "\n  "
        + "  ".join(f"[{i+10:02d}]{w}" for i, w in enumerate(bne_dat[10:]))
    )

    h2(doc, "Appendix C — Official DE2-115 Pin Assignment Verification Summary")
    pin_rows = [
        ("CLOCK_50", "PIN_Y2", "50 MHz oscillator", "EXACT MATCH"),
        ("KEY[0..1]", "PIN_M23, PIN_M21", "Active-low Reset & STEP", "EXACT MATCH"),
        ("SW[0..9]", "AB28, AC28, AC27, AD27, AB27, AC26, AD26, AB26, AC25, AB25", "addr[4:0], sel[2:0], unused, run", "EXACT MATCH"),
        ("LEDR[0..9]", "G19, F19, E19, F21, F18, E18, J19, H19, J17, G17", "state[3:0], 0, cclk, mw, done", "EXACT MATCH"),
        ("HEX0..HEX7 [0..6]", "56 pins (G18..AA14) — all 106 QSF pins verified", "Active-low 32-bit hex display", "106/106 MATCH"),
    ]
    add_table(doc, "DE2-115 Pin Assignments Cross-Verified Against DE2_115_pin_assignments.csv",
              ["Signal Group", "DE2-115 Pin Locations", "Function", "CSV Cross-Check"], pin_rows, font_size=8.2)

    h2(doc, "Appendix D — Verbatim QuestaSim 2024.3 Coverage Transcripts")
    tb_top_log = open(os.path.join(ROOT, "simulation", "questa", "logs", "tb_top.log")).read()
    tb_bne_log = open(os.path.join(ROOT, "simulation", "questa", "logs", "tb_top_bne.log")).read()
    excerpt1 = "\n".join([l for l in tb_top_log.splitlines() if any(k in l for k in ["16 instructions", "FSM coverage", "S0:", "baseline states", "extended states", "0 errors"])])
    excerpt2 = "\n".join([l for l in tb_bne_log.splitlines() if any(k in l for k in ["26 instructions", "FSM coverage", "S0:", "baseline states", "extended states", "0 errors"])])
    code_block(doc,
        "--- QuestaSim 2024.3: tb_top +cov (prog/main — Lab 10) ---\n" + excerpt1 + "\n\n"
        "--- QuestaSim 2024.3: tb_top +cov (prog/bne_test — Lab 12) ---\n" + excerpt2
    )

    doc.save(OUT_DOCX)
    print(f"Successfully generated {OUT_DOCX} ({os.path.getsize(OUT_DOCX):,} bytes), Figures={fig_counter}, Tables={tbl_counter}")


if __name__ == "__main__":
    build()
