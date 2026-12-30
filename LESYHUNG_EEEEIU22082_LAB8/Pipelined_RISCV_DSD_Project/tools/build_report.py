#!/usr/bin/env python3
"""build_report.py - Build the complete English DSD Lab 8 Report DOCX
aligned in structure, content, margins, typography, and color palette with
DSD_Lab_8_Manual_Pipelined_RISCV_FPGA.docx, using the user's 10 genuine
QuestaSim GUI waveform screenshots (no synthetic/rendered waveform plots).

Output: docs/Pipelined_RISCV_DSD_Lab_Report.docx
"""
import csv
import os
from docx import Document
from docx.shared import Inches, Mm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIAG = os.path.join(ROOT, "docs", "diagrams")
WAVE_GUI = os.path.join(ROOT, "results", "modelsim", "waveforms", "questa_gui")
SIML = os.path.join(ROOT, "results", "simulation")
QLOG = os.path.join(ROOT, "results", "quartus")
OUT_DOCX = os.path.join(ROOT, "docs", "Pipelined_RISCV_DSD_Lab_Report.docx")

# Exact color palette matching DSD_Lab_8_Manual_Pipelined_RISCV_FPGA.docx
NAVY = RGBColor(0x0B, 0x25, 0x45)       # Heading 1, Heading 3, cover titles
TEAL = RGBColor(0x1F, 0x7A, 0x8C)       # Heading 2, table header fill (#1F7A8C)
COVER_BLUE = RGBColor(0x00, 0x70, 0xC0) # Cover "Lab 8" accent
IU_RED = RGBColor(0xC0, 0x00, 0x00)     # Cover "INTERNATIONAL UNIVERSITY"
DARK = RGBColor(0x1A, 0x20, 0x2C)       # Body text
MUTED = RGBColor(0x44, 0x44, 0x44)      # Subtitle / header / footer

TEAL_HEX = "1F7A8C"
NAVY_HEX = "0B2545"
LIGHT_BG = "F2F7F9"
REMINDER_BG = "EEF6F8"

fig_counter = 0
tbl_counter = 0


def set_cell_bg(cell, hex_color):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=50, bottom=50, left=75, right=75):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, border_color="CBD5E0", outer_color=TEAL_HEX):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="8" w:space="0" w:color="{outer_color}"/>'
        f'<w:bottom w:val="single" w:sz="8" w:space="0" w:color="{outer_color}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f'<w:left w:val="none"/><w:right w:val="none"/><w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def add_field(paragraph, field_text, font_size=9.5, color=MUTED):
    r_beg = paragraph.add_run()
    r_beg.font.name = "Times New Roman"
    r_beg.font.size = Pt(font_size)
    r_beg.font.color.rgb = color
    r_beg._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w")))

    r_ins = paragraph.add_run()
    r_ins.font.name = "Times New Roman"
    r_ins.font.size = Pt(font_size)
    r_ins.font.color.rgb = color
    r_ins._r.append(parse_xml(r'<w:instrText %s xml:space="preserve"> %s </w:instrText>' % (nsdecls("w"), field_text)))

    r_sep = paragraph.add_run()
    r_sep._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w")))

    r_end = paragraph.add_run()
    r_end._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w")))


def setup_document():
    doc = Document()
    for sec in doc.sections:
        # Exact manual geometry: A4, 20 mm margins all around (usable width = 170 mm = 6.69 in)
        sec.page_width = Mm(210)
        sec.page_height = Mm(297)
        sec.top_margin = Mm(20)
        sec.bottom_margin = Mm(20)
        sec.left_margin = Mm(20)
        sec.right_margin = Mm(20)
        sec.different_first_page_header_footer = True

        # Running header matching manual
        hdr = sec.header
        hp = hdr.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        hr = hp.add_run("DSD Lab Report – Pipelined RISC-V Processor on an FPGA Kit (Terasic DE2-115)")
        hr.font.name = "Times New Roman"
        hr.font.size = Pt(9.0)
        hr.font.italic = True
        hr.font.color.rgb = MUTED
        pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="4" w:space="3" w:color="{TEAL_HEX}"/></w:pBdr>')
        hp._p.get_or_add_pPr().append(pBdr)

        # Running footer matching manual: "International University – School of Electrical Engineering – page X of Y"
        ftr = sec.footer
        fp = ftr.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pBdrF = parse_xml(f'<w:pBdr {nsdecls("w")}><w:top w:val="single" w:sz="4" w:space="3" w:color="CBD5E0"/></w:pBdr>')
        fp._p.get_or_add_pPr().append(pBdrF)
        r1 = fp.add_run("International University – School of Electrical Engineering – page ")
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(9.0)
        r1.font.color.rgb = MUTED
        add_field(fp, "PAGE", 9.0, MUTED)
        r2 = fp.add_run(" of ")
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(9.0)
        r2.font.color.rgb = MUTED
        add_field(fp, "NUMPAGES", 9.0, MUTED)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(11.5)
    normal.font.color.rgb = DARK
    normal.paragraph_format.line_spacing = 1.35
    normal.paragraph_format.space_after = Pt(5)
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # Heading styles matching manual sizes & colors
    for lvl, (sz, col, sb, sa) in enumerate([
        (16.5, NAVY, 12, 5),
        (13.0, TEAL, 10, 3),
        (11.0, NAVY, 7, 2),
    ], start=1):
        st = doc.styles[f"Heading {lvl}"]
        st.font.name = "Times New Roman"
        st.font.size = Pt(sz)
        st.font.bold = True
        st.font.color.rgb = col
        st.paragraph_format.space_before = Pt(sb)
        st.paragraph_format.space_after = Pt(sa)
        st.paragraph_format.line_spacing = 1.15
        st.paragraph_format.keep_with_next = True

    for toc_lvl, sz in [(1, 8.8), (2, 8.5), (3, 8.0)]:
        st_name = f"TOC {toc_lvl}"
        if st_name in doc.styles:
            ts = doc.styles[st_name]
            ts.font.name = "Times New Roman"
            ts.font.size = Pt(sz)
            ts.paragraph_format.line_spacing = 1.0
            ts.paragraph_format.space_before = Pt(0)
            ts.paragraph_format.space_after = Pt(0)

    return doc


def add_h1(doc, text, page_break=False):
    p = doc.add_heading(text, level=1)
    if page_break:
        p.paragraph_format.page_break_before = True
    pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="10" w:space="2" w:color="{TEAL_HEX}"/></w:pBdr>')
    p._p.get_or_add_pPr().append(pBdr)
    return p


def add_p(doc, text, bold_prefix=None, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=4.5, size=11.0):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = 1.32
    p.paragraph_format.space_after = Pt(space_after)
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = "Times New Roman"
        rb.font.size = Pt(size)
        rb.font.color.rgb = NAVY
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    r.italic = italic
    r.font.color.rgb = DARK
    return p


def add_bullet(doc, text, bold_prefix=None, size=10.8):
    p = doc.add_paragraph(style="List Bullet")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.25
    p.paragraph_format.space_after = Pt(2.5)
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = "Times New Roman"
        rb.font.size = Pt(size)
        rb.font.color.rgb = NAVY
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    r.font.color.rgb = DARK
    return p


def add_box(doc, title, body_lines, bg=REMINDER_BG, bar_color=TEAL_HEX):
    """Shaded callout box matching the manual's 'Reminder for the home exercise' style."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_bg(cell, bg)
    set_cell_margins(cell, top=55, bottom=55, left=105, right=95)
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="20" w:space="0" w:color="{bar_color}"/>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="CBD5E0"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="CBD5E0"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E0"/>'
        f'</w:tcBorders>'
    ))
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing = 1.2
    p.paragraph_format.space_after = Pt(2)
    rt = p.add_run(title)
    rt.bold = True
    rt.font.name = "Times New Roman"
    rt.font.size = Pt(10.0)
    rt.font.color.rgb = NAVY
    for idx, ln in enumerate(body_lines):
        pl = cell.add_paragraph()
        pl.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pl.paragraph_format.line_spacing = 1.18
        pl.paragraph_format.space_after = Pt(1.5 if idx < len(body_lines) - 1 else 0)
        rl = pl.add_run(ln)
        rl.font.name = "Times New Roman"
        rl.font.size = Pt(9.8)
        rl.font.color.rgb = DARK
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(3)
    sp.paragraph_format.line_spacing = 1.0


def add_eq(doc, eq_text, eq_num=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.2
    r = p.add_run(eq_text)
    r.font.name = "Cambria Math"
    r.font.size = Pt(11.0)
    r.font.color.rgb = NAVY
    if eq_num:
        rn = p.add_run(f"        ({eq_num})")
        rn.font.name = "Times New Roman"
        rn.font.size = Pt(10.0)
        rn.font.color.rgb = MUTED
    return p


def add_code(doc, title, code_text, font_size=7.6):
    if title:
        pt = doc.add_paragraph()
        pt.paragraph_format.space_before = Pt(4)
        pt.paragraph_format.space_after = Pt(1.5)
        pt.paragraph_format.keep_with_next = True
        rt = pt.add_run(title)
        rt.bold = True
        rt.font.name = "Times New Roman"
        rt.font.size = Pt(9.8)
        rt.font.color.rgb = NAVY
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_bg(cell, "F7FAFC")
    set_cell_margins(cell, top=50, bottom=50, left=90, right=90)
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="16" w:space="0" w:color="{TEAL_HEX}"/>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="CBD5E0"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="CBD5E0"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E0"/>'
        f'</w:tcBorders>'
    ))
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing = 1.05
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(code_text.rstrip())
    r.font.name = "Consolas"
    r.font.size = Pt(font_size)
    r.font.color.rgb = DARK
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(3)
    sp.paragraph_format.line_spacing = 1.0


def add_table(doc, label, caption, headers, rows, font_size=8.4, mono_cols=None, left_cols=None):
    """Table styled to match manual (#1F7A8C header fill, 'Table X – Caption' label)."""
    global tbl_counter
    tbl_counter += 1
    mono_cols = set(mono_cols or [])
    left_cols = set(left_cols or [])
    pc = doc.add_paragraph()
    pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pc.paragraph_format.space_before = Pt(5)
    pc.paragraph_format.space_after = Pt(2.5)
    pc.paragraph_format.keep_with_next = True
    rc1 = pc.add_run(f"{label} – ")
    rc1.bold = True
    rc1.font.name = "Times New Roman"
    rc1.font.size = Pt(9.8)
    rc1.font.color.rgb = NAVY
    rc2 = pc.add_run(caption)
    rc2.font.name = "Times New Roman"
    rc2.font.size = Pt(9.8)
    rc2.font.color.rgb = DARK

    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl)

    hdr_row = tbl.rows[0]
    trPr = hdr_row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))
    trPr.append(OxmlElement("w:cantSplit"))
    for j, h in enumerate(headers):
        c = hdr_row.cells[j]
        set_cell_bg(c, TEAL_HEX)
        set_cell_margins(c, top=48, bottom=48, left=52, right=52)
        c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.05
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(str(h))
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(font_size)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for i, row_data in enumerate(rows):
        row = tbl.rows[i + 1]
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        bg = LIGHT_BG if i % 2 == 1 else "FFFFFF"
        for j, val in enumerate(row_data):
            c = row.cells[j]
            set_cell_bg(c, bg)
            set_cell_margins(c, top=36, bottom=36, left=48, right=48)
            c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = c.paragraphs[0]
            if j in left_cols or (not left_cols and j in (0, len(headers) - 1) and len(str(val)) > 16):
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.line_spacing = 1.08
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(str(val))
            r.font.name = "Consolas" if j in mono_cols else "Times New Roman"
            r.font.size = Pt(font_size - 0.5 if j in mono_cols else font_size)
            r.font.color.rgb = DARK

    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(3)
    sp.paragraph_format.line_spacing = 1.0
    return tbl_counter


def add_figure(doc, img_path, label, caption, width_in=6.5):
    """Figure styled to match manual ('Figure X.Y – Caption')."""
    global fig_counter
    fig_counter += 1
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(img_path, width=Inches(width_in))

    pc = doc.add_paragraph()
    pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pc.paragraph_format.space_after = Pt(6)
    pc.paragraph_format.line_spacing = 1.15
    rc1 = pc.add_run(f"{label} – ")
    rc1.bold = True
    rc1.font.name = "Times New Roman"
    rc1.font.size = Pt(9.8)
    rc1.font.color.rgb = NAVY
    rc2 = pc.add_run(caption)
    rc2.font.name = "Times New Roman"
    rc2.font.size = Pt(9.8)
    rc2.font.italic = True
    rc2.font.color.rgb = DARK
    return fig_counter


def add_questions(doc, qa_pairs):
    doc.add_heading("Check questions", level=2)
    for q, a in qa_pairs:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.25
        p.paragraph_format.space_after = Pt(3)
        rq = p.add_run(f"{q} ")
        rq.bold = True
        rq.font.name = "Times New Roman"
        rq.font.size = Pt(10.5)
        rq.font.color.rgb = NAVY
        ra = p.add_run(a)
        ra.font.name = "Times New Roman"
        ra.font.size = Pt(10.5)
        ra.font.color.rgb = DARK


def read_txt(path, max_lines=None):
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()
    if max_lines and len(lines) > max_lines:
        return "\n".join(lines[:max_lines]) + "\n..."
    return "\n".join(lines)


def build_cover_and_frontmatter(doc):
    # Cover page matching DSD_Lab_8_Manual_Pipelined_RISCV_FPGA.docx exact typography & colors
    sp0 = doc.add_paragraph(); sp0.paragraph_format.space_after = Pt(18)
    for txt, sz, bold, col, sa in [
        ("INTERNATIONAL UNIVERSITY", 15, True, IU_RED, 4),
        ("School of Electrical Engineering", 12, False, NAVY, 28),
        ("DIGITAL SYSTEM DESIGN LABORATORY", 20, True, NAVY, 10),
        ("Lab 8", 24, True, COVER_BLUE, 10),
        ("Design of a Pipelined RISC-V Processor on an FPGA Kit", 17, True, NAVY, 8),
        ("LABORATORY REPORT  •  TARGET BOARD: TERASIC DE2-115 (CYCLONE IV E)", 11.5, True, TEAL, 8),
        ("Building blocks · nine-step assembly of the pipeline · hazard unit · verification · FPGA implementation", 10.5, False, MUTED, 30),
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.2
        p.paragraph_format.space_after = Pt(sa)
        r = p.add_run(txt)
        r.font.name = "Times New Roman"
        r.font.size = Pt(sz)
        r.bold = bold
        r.font.color.rgb = col

    # Decorative teal rule
    pr = doc.add_paragraph()
    pr.paragraph_format.space_after = Pt(22)
    pr._p.get_or_add_pPr().append(parse_xml(
        f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="1" w:color="{TEAL_HEX}"/></w:pBdr>'
    ))

    # Group / project info table
    meta = [
        ("Student Name(s):", "[Student Name 1] — [Student Name 2]"),
        ("Student ID(s):", "[Student ID 1] — [Student ID 2]"),
        ("Group / Class:", "[Group #] — Digital System Design Laboratory"),
        ("Instructor:", "Vo Minh Thanh, M.Eng"),
        ("Target FPGA Kit:", "Terasic DE2-115 (Cyclone IV E EP4CE115F29C7, 50 MHz)"),
        ("Simulators Used:", "Questa Intel Starter FPGA Edition 2024.3 (GUI & Batch), Icarus Verilog 12.0"),
        ("FPGA Toolchain:", "Intel Quartus Prime Lite 24.1std.0 Build 1077"),
        ("Verification Tools:", "Python 3.14 (rvgold.py, step_expect.py, rand_test.py, mutate.py, rv32asm.py)"),
    ]
    tbl = doc.add_table(rows=len(meta), cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, border_color="CBD5E0", outer_color=NAVY_HEX)
    for i, (k, v) in enumerate(meta):
        c0, c1 = tbl.rows[i].cells
        set_cell_bg(c0, REMINDER_BG)
        set_cell_bg(c1, "FFFFFF")
        set_cell_margins(c0, 52, 52, 85, 85)
        set_cell_margins(c1, 52, 52, 85, 85)
        p0 = c0.paragraphs[0]; p0.alignment = WD_ALIGN_PARAGRAPH.LEFT; p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(k); r0.bold = True; r0.font.name = "Times New Roman"; r0.font.size = Pt(10.5); r0.font.color.rgb = NAVY
        p1 = c1.paragraphs[0]; p1.alignment = WD_ALIGN_PARAGRAPH.LEFT; p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(v); r1.font.name = "Times New Roman"; r1.font.size = Pt(10.5); r1.font.color.rgb = DARK

    sp_b = doc.add_paragraph(); sp_b.paragraph_format.space_after = Pt(46)
    for txt, sz, bold, col in [
        ("Vo Minh Thanh, M.Eng", 13, True, NAVY),
        ("Semester I – Academic Year 2026 – 2027", 11, False, DARK),
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(txt)
        r.font.name = "Times New Roman"
        r.font.size = Pt(sz)
        r.bold = bold
        r.font.color.rgb = col

    doc.add_page_break()

    # Contents page matching manual
    pc_t = doc.add_paragraph()
    pc_t.paragraph_format.space_after = Pt(6)
    rt = pc_t.add_run("Contents")
    rt.font.name = "Times New Roman"
    rt.font.size = Pt(16)
    rt.bold = True
    rt.font.color.rgb = NAVY
    pc_t._p.get_or_add_pPr().append(parse_xml(
        f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="10" w:space="2" w:color="{TEAL_HEX}"/></w:pBdr>'
    ))
    p_toc = doc.add_paragraph()
    p_toc.paragraph_format.space_after = Pt(4)
    add_field(p_toc, 'TOC \\o "1-1" \\h \\z \\u', 10.0, DARK)
    add_p(doc, "If the table of contents is empty, right-click it in Word and choose Update Field.",
          italic=True, size=9.5, space_after=8)
    doc.add_page_break()


def build_overview(doc):
    add_h1(doc, "Overview – Summary and Manual Alignment")
    add_p(doc,
          "This laboratory report presents the completed design, incremental assembly, dual-simulator verification, "
          "and Terasic DE2-115 FPGA implementation of the five-stage pipelined 32-bit RISC-V (RV32I) processor "
          "specified in DSD Lab 8 Manual – Design of a Pipelined RISC-V Processor on an FPGA Kit [1] and Harris & "
          "Harris (Section 7.5) [2]. The report mirrors the exact progression of the manual: Part A (Lab Exercises 0–6: "
          "Building Blocks), Part B (Lab Exercises 7–15: Nine-Step Assembly of the Pipeline), and Part C (Lab Exercises "
          "16–18: Verification, FPGA Implementation, and Optional Extension bne/jalr), including every Home Exercise "
          "table and all 72 Check Questions.")
    add_p(doc,
          "All waveform figures in Lab Exercises 1, 3, 7, 9, 10, 13, 14, and 15 are genuine Questa Intel Starter FPGA "
          "Edition 2024.3 GUI screenshots captured directly from interactive simulations. For Lab Exercises 4 and 5 "
          "(tb_regfile and tb_controller), where live GUI screenshots were not supplied, exact verified Questa 2024.3 "
          "console transcript tables are presented rather than synthetic waveform drawings. Technical block and "
          "pipeline diagrams are vector-rendered directly from the verified Verilog RTL.")

    add_figure(doc, os.path.join(DIAG, "fig01_overall_architecture.png"),
               "Figure 0.1", "Overall organization of the pipelined RISC-V processor (src/top.v = riscv + imem + dmem).", 5.8)

    doc.add_heading("The method and achieved results", level=2)
    add_p(doc,
          "Following the manual's methodology, no module is tested only inside the finished CPU. Every building block "
          "passes its own self-checking unit testbench first (Part A), then the pipeline grows one stage or hazard "
          "mechanism at a time (Part B). Table 0.1 compares the actual Icarus Verilog 12.0 simulation results obtained "
          "in this project across steps 6–9, matching the manual's expected staircase exactly.")
    add_table(doc, "Table 0.1", "Simulation results of the test programs on steps 6–9 (actual run_all.sh output)",
              ["Program (Lab)", "step 6: no hazard unit", "step 7: + forwarding", "step 8: + stall", "step 9: + flush (top)"],
              [
                  ["riscvtest_nops (Lab 12)", "PASS", "PASS", "PASS", "PASS"],
                  ["riscvtest_fwd, t1_forward (Lab 13)", "fail", "PASS", "PASS", "PASS"],
                  ["riscvtest_br, t2_lwstall (Lab 14)", "fail", "fail", "PASS", "PASS"],
                  ["riscvtest, t3_branch (Lab 15)", "fail", "fail", "fail", "PASS"],
              ], font_size=8.6, mono_cols={1, 2, 3, 4}, left_cols={0})

    doc.add_heading("Equipment, software, and project folders", level=2)
    add_table(doc, "Table 0.2a", "Tools and hardware used in this completed project",
              ["Item", "Used for", "Actual Environment / Notes"],
              [
                  ["Icarus Verilog 12.0", "Automated CLI regression", "iverilog / vvp; sh run_all.sh -> 26 PASS, 0 FAIL"],
                  ["Questa Intel Starter 2024.3", "GUI waveform simulation & regression", "modelsim/run_all.do -> 22/22 PASS; 10 GUI screenshots"],
                  ["Python 3.14", "Golden model, random tests, mutation, assembler", "rvgold.py, step_expect.py, rand_test.py, mutate.py, rv32asm.py"],
                  ["Terasic DE2-115 (EP4CE115F29C7)", "Target FPGA kit (adapted from Basys 3 / DE10-Lite)", "fpga/de2_115/; 106 pins verified from official Terasic CSV"],
                  ["Quartus Prime Lite 24.1std.0", "Synthesis, Fitter, STA, bitstream", "de2_115.sof (3,541,736 B); 0 errors, 0 STA warnings"],
              ], font_size=8.2, left_cols={0, 1, 2})

    add_table(doc, "Table 0.2b", "Report structure mapped to manual grading sections",
              ["Section", "Manual Marks", "Where Covered in This Report"],
              [
                  ["Home Exercise", "20 %", "Completed hand-calculated Table H*.1 at the start of every Lab Exercise (Labs 0–18)"],
                  ["Design", "20 %", "Actual Verilog modules (src/, steps/, ext/, fpga/de2_115/) & key excerpts"],
                  ["Simulation", "30 %", "Verified Questa 2024.3 & Icarus 12.0 outputs + 10 real Questa GUI screenshots"],
                  ["FPGA", "15 %", "DE2-115 wrapper, official CSV pins, Quartus compilation & STA (physical board pending)"],
                  ["Questions", "15 %", "All 72 manual Check Questions answered with simulation & Quartus evidence"],
              ], font_size=8.3, left_cols={0, 2})

    add_box(doc, "Conventions matching the Lab 8 Manual", [
        "• Cycle numbers: Cycle 1 fetches address 0x00; cycle n ends with the n-th rising clock edge after reset. Thus addi x2,x0,5 writes Back in cycle 5 and riscvtest stores 25 to address 100 in cycle 26 (the textbook testbench counts rising edges and prints 'cycle 25').",
        "• Sampling point: Values reported in a cycle are sampled just before its ending rising edge (testbenches sample at negedge clk after the register file write completes).",
        "• Stage suffixes: F = Fetch, D = Decode, E = Execute, M = Memory, W = Writeback (e.g., InstrD, ALUResultM, RegWriteW).",
        "• Original backup preserved: All original code in lab8/code/ remains untouched; project deliverables reside in Pipelined_RISCV_DSD_Project/.",
    ])


# =====================================================================
# PART A – BUILDING BLOCKS (LAB EXERCISES 0–6)
# =====================================================================
def build_part_a(doc):
    # --- LAB 0 ---
    add_h1(doc, "Home Exercise 0", page_break=True)
    add_p(doc,
          "Table H0.1 completes the hand-assembled RV32I machine code for the selected instructions of riscvtest.s "
          "using the six RV32I instruction formats shown in Figure 0.3 and verified against Table 0.3 and tests/riscvtest.txt.")
    add_table(doc, "Table H0.1", "Completed machine code for riscvtest.s (verified 21/21 words via rv32asm.py)",
              ["Addr", "Instruction", "Fmt", "Binary Fields (31..0)", "Hex Word"],
              [
                  ["0x08", "addi x7, x3, -9", "I", "111111110111 00011 000 00111 0010011", "FF718393"],
                  ["0x0C", "or x4, x7, x2", "R", "0000000 00010 00111 110 00100 0110011", "0023E233"],
                  ["0x18", "beq x5, x7, end (+48)", "B", "0000001 00111 00101 000 10000 1100011", "02728863"],
                  ["0x30", "sub x7, x7, x2", "R", "0100000 00010 00111 000 00111 0110011", "402383B3"],
                  ["0x34", "sw x7, 84(x3)", "S", "0000010 00111 00011 010 10100 0100011", "0471AA23"],
                  ["0x38", "lw x2, 96(x0)", "I", "000001100000 00000 010 00010 0000011", "06002103"],
                  ["0x40", "jal x3, end (+8)", "J", "0 0000000100 0 00000000 00011 1101111", "008001EF"],
              ], font_size=8.1, mono_cols={0, 3, 4}, left_cols={1})
    add_p(doc, "0x0041F2B3 = and x5, x3, x4 (0x10);  0x0221A023 = sw x2, 32(x3) (0x4C);  0x00210063 = beq x2, x2, done (0x50).",
          bold_prefix="Hand-decoded instructions: ", size=10.3)

    add_h1(doc, "Lab Exercise 0 – Tools, the RISC-V Subset and the FPGA Kit")
    doc.add_heading("Objectives", level=2)
    for b in [
        "Verify the simulation toolchain (Icarus Verilog 12.0, Questa Intel Starter FPGA Edition 2024.3, Python 3.14).",
        "Encode and decode the 13-instruction RV32I base subset (plus optional Lab 18 bne and jalr) and inspect riscvtest.s.",
        "Confirm Terasic DE2-115 (Cyclone IV E EP4CE115F29C7) board readiness and lab0_demo mapping.",
    ]:
        add_bullet(doc, b)

    doc.add_heading("Background", level=2)
    add_p(doc,
          "The complete five-stage pipelined RISC-V processor built across this laboratory (Figure 0.2 and Figure 0.3) "
          "partitions execution into Fetch (IF), Decode (ID), Execute (EX), Memory (MEM), and Writeback (WB) stages "
          "separated by synchronous pipeline registers, with a combinational hazard unit resolving RAW data hazards and "
          "control hazards. Table 0.2 lists all 13 mandatory base RV32I instructions plus the 2 optional Lab 18 instructions.")
    add_figure(doc, os.path.join(DIAG, "fig02_five_stage_pipeline.png"),
               "Figure 0.2", "Five-stage pipeline execution stages, pipeline registers, forwarding bypasses, and branch redirect path.", 6.3)
    add_figure(doc, os.path.join(DIAG, "fig11_complete_processor_block.png"),
               "Figure 0.3", "Complete pipelined RISC-V processor block diagram (datapath, control unit, and hazard unit).", 6.4)
    add_table(doc, "Table 0.2", "Instructions implemented by the processor (base subset and optional Lab 18 extension)",
              ["Instruction", "Format", "op[6:0]", "funct3", "funct7", "Operation", "Scope"],
              [
                  ["lw",   "I", "0000011", "010", "—", "rd = Mem[rs1 + sext(imm12)]", "Base"],
                  ["sw",   "S", "0100011", "010", "—", "Mem[rs1 + sext(imm12)] = rs2", "Base"],
                  ["add",  "R", "0110011", "000", "0000000", "rd = rs1 + rs2", "Base"],
                  ["sub",  "R", "0110011", "000", "0100000", "rd = rs1 - rs2", "Base"],
                  ["and",  "R", "0110011", "111", "0000000", "rd = rs1 & rs2", "Base"],
                  ["or",   "R", "0110011", "110", "0000000", "rd = rs1 | rs2", "Base"],
                  ["slt",  "R", "0110011", "010", "0000000", "rd = ($signed(rs1) < $signed(rs2))", "Base"],
                  ["beq",  "B", "1100011", "000", "—", "if (rs1 == rs2) PC = PC + sext(imm13)", "Base"],
                  ["addi", "I", "0010011", "000", "—", "rd = rs1 + sext(imm12)", "Base"],
                  ["andi", "I", "0010011", "111", "—", "rd = rs1 & sext(imm12)", "Base"],
                  ["ori",  "I", "0010011", "110", "—", "rd = rs1 | sext(imm12)", "Base"],
                  ["slti", "I", "0010011", "010", "—", "rd = ($signed(rs1) < sext(imm12))", "Base"],
                  ["jal",  "J", "1101111", "—",   "—", "rd = PC + 4; PC = PC + sext(imm21)", "Base"],
                  ["bne",  "B", "1100011", "001", "—", "if (rs1 != rs2) PC = PC + sext(imm13)", "Lab 18"],
                  ["jalr", "I", "1100111", "000", "—", "rd = PC + 4; PC = (rs1 + sext(imm12)) & ~1", "Lab 18"],
              ], font_size=8.0, mono_cols={0, 2, 3, 4}, left_cols={5})

    add_table(doc, "Table 0.3", "RV32I instruction formats and immediate sign-extension rules implemented in extend.v",
              ["Format", "Bits [31:25]", "[24:20]", "[19:15]", "[14:12]", "[11:7]", "[6:0]", "ImmSrc / Immediate"],
              [
                  ["R-type", "funct7", "rs2", "rs1", "funct3", "rd", "op", "Unused (don't care)"],
                  ["I-type", "imm[11:5]", "imm[4:0]", "rs1", "funct3", "rd", "op", "00: {{20{instr[31]}}, instr[31:20]}"],
                  ["S-type", "imm[11:5]", "rs2", "rs1", "funct3", "imm[4:0]", "op", "01: {{20{instr[31]}}, instr[31:25], instr[11:7]}"],
                  ["B-type", "imm[12|10:5]", "rs2", "rs1", "funct3", "imm[4:1|11]", "op", "10: {{20{instr[31]}}, instr[7], instr[30:25], instr[11:8], 1'b0}"],
                  ["U-type", "imm[31:12]", "—", "—", "—", "rd", "op", "Not used in Lab 8 subset"],
                  ["J-type", "imm[20|10:1|11|19:12]", "—", "—", "—", "rd", "op", "11: {{12{instr[31]}}, instr[19:12], instr[20], instr[30:21], 1'b0}"],
              ], font_size=7.9, mono_cols={7}, left_cols={7})

    doc.add_heading("Design & Verification", level=2)
    add_p(doc,
          "Because riscv64-unknown-elf-as is not installed on this Windows host, tools/rv32asm.py was added as a "
          "pure-Python fallback inside tools/asm.sh for the exact Lab 8/18 instruction subset. It matched tests/riscvtest.txt "
          "21/21 words bit-for-bit. All 19 base RTL modules in src/, 10 step modules in steps/, and 4 extension modules "
          "in ext/ compiled cleanly with 0 errors and 0 warnings in both Icarus Verilog 12.0 (-g2005 -Wall) and Questa "
          "2024.3 (vlog -vlog01compat). The lab0_demo module compiles cleanly in top_de2_115.v with -DLAB0.")
    add_questions(doc, [
        ("Q1.", "Because RV32I instructions are 2-byte/4-byte aligned, bit 0 of every branch offset is always 0; omitting imm[0] doubles the signed 13-bit reach to [-4096, +4094] bytes."),
        ("Q2.", "In jal x3, +8 (0x008001EF), bits [30:21] hold imm[10:1] = 0000000100 (4, shifted left by 1 = +8), while bit 31 (imm[20]), bit 20 (imm[11]), and bits [19:12] are all 0."),
        ("Q3.", "Address 0x54 (word 21) returns 0x00000013 (nop = addi x0, x0, 0), pre-filled by imem so the processor never executes undefined words."),
        ("Q4.", "Demo designs restrict inputs to SW[9:0] so they fit cleanly on both Basys 3 and DE10-Lite (10 switches) as well as DE2-115 (18 switches)."),
    ])

    # --- LAB 1 ---
    add_h1(doc, "Home Exercise 1", page_break=True)
    add_p(doc, "Table H1.1 completes the expected truth table of all four 8-bit pipeline registers tested by tb_flops.v.")
    add_table(doc, "Table H1.1", "Pipeline-register truth table (completed and verified against tb_flops)",
              ["Edge / Event", "reset", "en", "clear", "d", "flopr", "flopenr", "floprc", "flopenrc"],
              [
                  ["(reset)", "1", "1", "0", "AA", "00", "00", "00", "00"],
                  ["1 (load AA)", "0", "1", "0", "AA", "AA", "AA", "AA", "AA"],
                  ["2 (stall)", "0", "0", "0", "55", "55", "AA", "55", "AA"],
                  ["3 (flush)", "0", "1", "1", "77", "77", "77", "00", "00"],
                  ["4 (clr > en)", "0", "0", "1", "99", "99", "77", "00", "00"],
                  ["5 (load 3C)", "0", "1", "0", "3C", "3C", "3C", "3C", "3C"],
                  ["async rst", "1", "1", "0", "3C", "00", "00", "00", "00"],
              ], font_size=8.4, mono_cols={4, 5, 6, 7, 8})

    add_h1(doc, "Lab Exercise 1 – Pipeline Registers")
    doc.add_heading("Objectives", level=2)
    add_bullet(doc, "Verify asynchronous reset, synchronous load, hold/stall (en=0), flush (clear=1), and clear-over-enable priority across flopr, flopenr, floprc, and flopenrc.")
    add_bullet(doc, "Confirm exact pipeline register bit widths across the complete five-stage processor (522 bits base; 524 with Lab 18 extension).")

    doc.add_heading("Background & Design", level=2)
    add_p(doc,
          "Figure 1.1 summarizes the exact flip-flop types, control pins, and bit widths of every pipeline register "
          "instantiated in src/datapath.v and src/controller.v. Table 1.1 lists their usage.")
    add_figure(doc, os.path.join(DIAG, "fig03_pipeline_registers.png"),
               "Figure 1.1", "Pipeline register organization, flip-flop types, control pins, and exact bit widths.", 6.4)
    add_table(doc, "Table 1.1", "The pipeline registers of the processor",
              ["Instance (File)", "Module Type", "Width", "Enable", "Clear", "Contents"],
              [
                  ["pcreg (datapath.v)", "flopenr", "32", "~StallF", "—", "PCF"],
                  ["regD (datapath.v)", "flopenrc", "96", "~StallD", "FlushD", "InstrF, PCF, PCPlus4F"],
                  ["regE (datapath.v)", "floprc", "175", "—", "FlushE", "RD1D, RD2D, PCD, Rs1D, Rs2D, RdD, ImmExtD, PCPlus4D"],
                  ["controlregE (controller.v)", "floprc", "10", "—", "FlushE", "RegW, ResSrc[1:0], MemW, Br, Jump, ALUCtl[2:0], ALUSrc"],
                  ["regM (datapath.v)", "flopr", "101", "—", "—", "ALUResultE, WriteDataE, RdE, PCPlus4E"],
                  ["controlregM (controller.v)", "flopr", "4", "—", "—", "RegW, ResSrc[1:0], MemW"],
                  ["regW (datapath.v)", "flopr", "101", "—", "—", "ALUResultM, ReadDataM, RdM, PCPlus4M"],
                  ["controlregW (controller.v)", "flopr", "3", "—", "—", "RegW, ResSrc[1:0]"],
              ], font_size=8.0, mono_cols={0, 1, 3, 4}, left_cols={5})

    doc.add_heading("Simulation & FPGA Implementation", level=2)
    add_p(doc,
          "tb_flops passed 100% in both Icarus Verilog 12.0 (PASS tb_flops) and Questa 2024.3 (0 errors). "
          "Figure 1.2 shows the actual QuestaSim GUI waveform captured from modelsim/sim_pipeline_registers.do: "
          "reset drives all outputs to 00, en=0 freezes flopenr and flopenrc at aa while d=55, clear=1 synchronously "
          "clears floprc and flopenrc to 00 even while en=0 (d=99), and the trailing reset=1 pulse resets asynchronously. "
          "For FPGA demo mode (-DLAB1), lab1_demo maps SW[5:0]=d, SW[8]=en, SW[9]=clear, KEY[1]=STEP, and compiled cleanly in iverilog -Wall (PASS tb_demos).")
    add_figure(doc, os.path.join(WAVE_GUI, "pipeline_registers.png"),
               "Figure 1.2", "Actual QuestaSim 2024.3 GUI waveform of tb_flops (sim_pipeline_registers.do) showing load, stall, flush, clear>en priority, and async reset.", 6.5)
    add_questions(doc, [
        ("Q1.", "Execute never needs to be stalled because load-use dependencies hold Fetch/Decode and flush Execute while letting the lw in Execute advance normally into Memory."),
        ("Q2.", "The PC is never cleared to 0 on a branch flush—instead pcmux loads PCTargetE into pcreg—so PC needs only an enable (~StallF) and async reset."),
        ("Q3.", "maindec outputs all zeros (RegWrite=MemWrite=Branch=Jump=0) for op=0000000, guaranteeing a flushed register produces a harmless bubble that modifies neither registers nor memory."),
        ("Q4.", "Mechanical push buttons bounce for milliseconds; without debouncing, one press generates multiple spurious clock edges and advances the pipeline unpredictably."),
    ])

    # --- LAB 2 ---
    add_h1(doc, "Home Exercise 2", page_break=True)
    add_p(doc, "Table H2.1 completes the hand-extracted immediate values verified by tb_extend.v.")
    add_table(doc, "Table H2.1", "Immediates verified by tb_extend (all 10 directed vectors)",
              ["Instruction", "Machine Code", "ImmSrc", "ImmExt (Hex)", "Decimal"],
              [
                  ["addi x2, x0, 5",  "00500113", "00 (I)", "00000005", "5"],
                  ["addi x7, x3, -9", "FF718393", "00 (I)", "FFFFFFF7", "-9"],
                  ["lw x2, 96(x0)",   "06002103", "00 (I)", "00000060", "96"],
                  ["sw x7, 84(x3)",   "0471AA23", "01 (S)", "00000054", "84"],
                  ["sw x2, 0x20(x3)", "0221A023", "01 (S)", "00000020", "32"],
                  ["beq x5, x7, +48", "02728863", "10 (B)", "00000030", "48"],
                  ["beq x4, x0, +8",  "00020463", "10 (B)", "00000008", "8"],
                  ["beq x2, x2, -4",  "FE210EE3", "10 (B)", "FFFFFFFC", "-4"],
                  ["jal x3, +8",      "008001EF", "11 (J)", "00000008", "8"],
                  ["jal x1, -8",      "FF9FF0EF", "11 (J)", "FFFFFFF8", "-8"],
              ], font_size=8.3, mono_cols={1, 2, 3}, left_cols={0})

    add_h1(doc, "Lab Exercise 2 – Multiplexers, Adder and Extend Unit")
    doc.add_heading("Objectives, Background & Design", level=2)
    add_p(doc,
          "Verify mux2, mux3 (s=00->d0, 01->d1, 1x->d2), the 32-bit ripple/carry-chain adder, and the four-format "
          "immediate sign-extender (extend.v). Table 2.1 lists every multiplexer and adder instance inside src/datapath.v.")
    add_table(doc, "Table 2.1", "Multiplexers and adders of the datapath",
              ["Instance", "Module", "Width", "Select", "Inputs -> Output"],
              [
                  ["pcmux", "mux2", "32", "PCSrcE", "{PCPlus4F, PCTargetE} -> PCNextF"],
                  ["faemux", "mux3", "32", "ForwardAE", "{RD1E, ResultW, ALUResultM} -> SrcAE"],
                  ["fbemux", "mux3", "32", "ForwardBE", "{RD2E, ResultW, ALUResultM} -> WriteDataE"],
                  ["srcbmux", "mux2", "32", "ALUSrcE", "{WriteDataE, ImmExtE} -> SrcBE"],
                  ["resultmux", "mux3", "32", "ResultSrcW", "{ALUResultW, ReadDataW, PCPlus4W} -> ResultW"],
                  ["pcadd", "adder", "32", "—", "PCF + 4 -> PCPlus4F"],
                  ["branchadd", "adder", "32", "—", "PCE + ImmExtE -> PCTargetE"],
              ], font_size=8.2, mono_cols={0, 1, 3}, left_cols={4})
    doc.add_heading("Simulation & FPGA Implementation", level=2)
    add_p(doc,
          "Both tb_mux (6 directed mux checks + 3 directed adder checks + 1,000 random additions) and tb_extend (10 "
          "directed instruction encodings) passed in Icarus Verilog 12.0 and Questa 2024.3 (0 errors). "
          "In lab2_demo (-DLAB2), selecting wrong format ImmSrc=00 on beq x2,x2,-4 (0xFE210EE3) outputs 0xFFFFFFE2 (-30), "
          "confirming the demo behavior in tb_demos (PASS tb_demos).")
    add_questions(doc, [
        ("Q1.", "No; hazard.v uses an if / else if priority chain so ForwardAE/BE can only take values 00, 01, or 10."),
        ("Q2.", "A 32-bit adder uses 32 full adders; FPGA synthesis maps it onto dedicated fast carry-chain primitives (CARRY4 on Artix-7, Cyclone IV E carry-chain LEs on DE2-115)."),
        ("Q3.", "Bits [6:0] hold only the opcode, decoded by maindec to produce ImmSrc; they never form part of any immediate."),
        ("Q4.", "R-type instructions (add, sub, and, or, slt) do not use immediates; maindec sets ImmSrc=00 so extend outputs upper 12 bits, which are ignored because ALUSrc=0 selects WriteDataE."),
    ])

    # --- LAB 3 ---
    add_h1(doc, "Home Exercise 3", page_break=True)
    add_table(doc, "Table H3.1", "ALU directed truth table (completed and verified by tb_alu)",
              ["ALUControl", "a (Hex)", "b (Hex)", "sum / logic", "v", "result (Hex)", "zero"],
              [
                  ["000 (add)", "00000002", "00000003", "00000005", "0", "00000005", "0"],
                  ["000 (add)", "FFFFFFFF", "00000001", "00000000", "0", "00000000", "1"],
                  ["001 (sub)", "00000005", "00000005", "00000000", "0", "00000000", "1"],
                  ["001 (sub)", "00000003", "00000005", "FFFFFFFE", "0", "FFFFFFFE", "0"],
                  ["010 (and)", "0000000C", "00000007", "00000004", "0", "00000004", "0"],
                  ["011 (or)",  "00000003", "00000005", "00000007", "0", "00000007", "0"],
                  ["101 (slt)", "FFFFFFF6", "00000002", "FFFFFFF4", "0", "00000001", "0"],
                  ["101 (slt)", "0000000C", "00000007", "00000005", "0", "00000000", "1"],
                  ["101 (slt)", "7FFFFFFF", "80000000", "FFFFFFFF", "1", "00000000", "1"],
                  ["101 (slt)", "80000000", "7FFFFFFF", "00000001", "1", "00000001", "0"],
              ], font_size=8.2, mono_cols={0, 1, 2, 3, 5})

    add_h1(doc, "Lab Exercise 3 – The ALU")
    doc.add_heading("Objectives, Design & Simulation", level=2)
    add_p(doc,
          "Figure 3.1 shows the internal block diagram of src/alu.v, which shares a single 32-bit adder across add (000), "
          "sub (001), and signed slt (101) via conditional inversion and carry-in:")
    add_eq(doc, "condinvb = alucontrol[0] ? ~b : b    ;    sum = a + condinvb + alucontrol[0]", "3.1")
    add_eq(doc, "v = ~(alucontrol[0] ^ a[31] ^ b[31]) & (a[31] ^ sum[31]) & isaddsub    ;    slt = sum[31] ^ v", "3.2")
    add_figure(doc, os.path.join(DIAG, "fig04_alu_block_diagram.png"),
               "Figure 3.1", "Internal block diagram of the 32-bit ALU (src/alu.v) with shared adder and signed SLT overflow correction.", 5.9)
    add_p(doc,
          "tb_alu checked all 10 directed vectors (Table H3.1) plus 2,000 random vectors (2,010 total) and reported "
          "PASS tb_alu in both Icarus Verilog 12.0 and Questa 2024.3 (0 errors). Figure 3.2 displays the actual "
          "QuestaSim GUI waveform overview captured from modelsim/sim_alu.do across the vector sweep, clearly showing "
          "signed overflow flag v pulses and zero flag assertions while bus hex values collapse at full zoom-out "
          "(exact per-vector values are recorded in Table H3.1).")
    add_figure(doc, os.path.join(WAVE_GUI, "alu_operations.png"),
               "Figure 3.2", "Actual QuestaSim 2024.3 GUI waveform of tb_alu (sim_alu.do) across the vector sweep showing overflow (v) and zero flag activity (zoomed out; numeric cursor shows -No Data-).", 6.5)

    doc.add_heading("FPGA Implementation (Table 3.1)", level=2)
    add_table(doc, "Table 3.1", "Board test of the 3-bit signed ALU demo (lab3_demo, verified in tb_demos)",
              ["SW[8:6] (ALUCtl)", "SW[2:0] (a)", "SW[5:3] (b)", "Expected HEX3..0", "zero LED"],
              [
                  ["000 (add)", "011 (+3)", "010 (+2)", "0005", "0"],
                  ["001 (sub)", "011 (+3)", "011 (+3)", "0000", "1"],
                  ["001 (sub)", "001 (+1)", "011 (+3)", "FFFE (-2)", "0"],
                  ["101 (slt)", "100 (-4)", "001 (+1)", "0001", "0"],
                  ["101 (slt)", "001 (+1)", "100 (-4)", "0000", "1"],
                  ["010 (and)", "011 (+3)", "110 (-2)", "0002", "0"],
                  ["011 (or)",  "101 (-3)", "010 (+2)", "FFFF (-1)", "0"],
              ], font_size=8.2, mono_cols={0, 1, 2, 3})
    add_questions(doc, [
        ("Q1.", "Removing overflow correction breaks the two overflow directed vectors (max<min, min<max) and ~25% of random slt vectors; riscvtest.s misses it because its operands are small integers (mutant M15)."),
        ("Q2.", "Unused codes 100, 110, 111 output 32'bx; harmless because aludec emits only valid encodings for supported instructions."),
        ("Q3.", "Computing zero from result rather than sum ensures zero accurately reflects logic and slt results as well as subtraction."),
        ("Q4.", "xor can be added using unused encoding ALUControl = 3'b100 (result = a ^ b) with funct3 = 3'b100 in aludec."),
    ])

    # --- LAB 4 ---
    add_h1(doc, "Home Exercise 4", page_break=True)
    add_p(doc,
          "In a pipelined processor with WB-to-ID sharing in the same cycle, the register file writes on negedge clk "
          "(first half of the cycle) and reads combinationally (second half). With a 10 ns clock period, a write "
          "scheduled in cycle 34 commits at t = 340 ns: reading x9 at t = 338 ns returns old value 0x09090909, while "
          "reading x9 at t = 342 ns returns new value 0xCAFEF00D.")

    add_h1(doc, "Lab Exercise 4 – Register File and Memories")
    doc.add_heading("Objectives, Background & Design", level=2)
    add_p(doc,
          "Verify x0 hardwiring, dual-port combinational reads, falling-edge write timing in src/regfile.v (Figure 4.1), "
          "nop-filled combinational ROM in src/imem.v, and posedge-write combinational-read RAM in src/dmem.v.")
    add_figure(doc, os.path.join(DIAG, "fig05_regfile_architecture.png"),
               "Figure 4.1", "Register file architecture and half-cycle Writeback-to-Decode timing (src/regfile.v).", 6.1)

    doc.add_heading("Simulation (Actual Questa 2024.3 Transcript)", level=2)
    add_p(doc,
          "Both tb_regfile and tb_mem passed in Icarus Verilog 12.0 and Questa 2024.3 (0 errors). Table 4.1 reproduces "
          "the exact verified Questa 2024.3 transcript events (a separate GUI screenshot for tb_regfile was not supplied, "
          "so no synthetic waveform plot is inserted).")
    add_table(doc, "Table 4.1", "Verified Questa 2024.3 transcript results for tb_regfile and tb_mem",
              ["Testbench / Time", "Operation Checked", "Observed Value", "Status"],
              [
                  ["tb_regfile", "Write then read x0 (hard-wired)", "00000000", "ok"],
                  ["tb_regfile", "Simultaneous read rd1=x5, rd2=x31", "05050505 / 1f1f1f1f", "ok"],
                  ["tb_regfile t=338 ns", "First half (before negedge clk): rd1(x9)", "09090909 (old)", "ok"],
                  ["tb_regfile t=342 ns", "Second half (after negedge clk): rd1(x9)", "cafef00d (new)", "ok"],
                  ["tb_mem", "imem PC=0x00, 0x04, 0x08, 0x54 (unused)", "00500113, 00c00193, ff718393, 00000013", "ok"],
                  ["tb_mem", "dmem we=1 a=96 wd=7 (after posedge)", "00000007 (a=98 ignores a[1:0])", "ok"],
                  ["tb_mem", "dmem read a=100", "00000019 (decimal 25)", "ok"],
              ], font_size=8.1, mono_cols={2}, left_cols={1})
    add_questions(doc, [
        ("Q1.", "Changing negedge to posedge causes tb_regfile's second-half check to fail (rd1 stays 09090909) and breaks riscvtest_nops (which assumes 2-nop spacing; posedge write requires 3 nops)."),
        ("Q2.", "Falling-edge write halves the setup window for the Writeback-to-regfile path (to T_clk/2), becoming the processor's Fmax bottleneck—confirmed directly by Quartus STA (46.76 MHz Slow 85 °C on Cyclone IV E)."),
        ("Q3.", "The output mux (a1 != 0 ? regs[a1] : 32'b0) enforces x0 = 0 unconditionally without extra write-enable gating."),
        ("Q4.", "Cyclone IV E M9K block RAMs require synchronous reads and have undefined dual-clock read-during-write behavior (Quartus Warning 276027); accordingly, de2_115.qsf sets AUTO_RAM_RECOGNITION OFF so regfile_dbg and dmem_dbg synthesize cleanly into deterministic logic flip-flops."),
    ])

    # --- LAB 5 ---
    add_h1(doc, "Home Exercise 5", page_break=True)
    add_table(doc, "Table H5.1 & H5.2", "Completed main decoder and ALU decoder truth tables (verified by tb_decoders)",
              ["Instruction", "op[6:0]", "RegW", "ImmSrc", "ALUSrc", "MemW", "ResSrc", "Br", "ALUOp", "Jump", "ALUCtl"],
              [
                  ["lw",      "0000011", "1", "00", "1", "0", "01", "0", "00", "0", "000 (add)"],
                  ["sw",      "0100011", "0", "01", "1", "1", "00", "0", "00", "0", "000 (add)"],
                  ["add",     "0110011", "1", "00", "0", "0", "00", "0", "10", "0", "000 (add)"],
                  ["sub",     "0110011", "1", "00", "0", "0", "00", "0", "10", "0", "001 (sub)"],
                  ["and/or/slt","0110011","1","00", "0", "0", "00", "0", "10", "0", "010/011/101"],
                  ["beq",     "1100011", "0", "10", "0", "0", "00", "1", "01", "0", "001 (sub)"],
                  ["addi/I-ALU","0010011","1","00", "1", "0", "00", "0", "10", "0", "000/010/011/101"],
                  ["jal",     "1101111", "1", "11", "0", "0", "10", "0", "00", "1", "000 (add)"],
                  ["bubble",  "0000000", "0", "00", "0", "0", "00", "0", "00", "0", "000 (nop)"],
              ], font_size=8.0, mono_cols={1, 3, 6, 8, 10})

    add_h1(doc, "Lab Exercise 5 – The Pipelined Control Unit")
    doc.add_heading("Objectives, Background & Design", level=2)
    add_p(doc,
          "Verify maindec, aludec, and the stage-aligned control pipeline registers (controlregE/M/W with FlushE "
          "bubble insertion) inside src/controller.v (Figure 5.1).")
    add_figure(doc, os.path.join(DIAG, "fig06_control_unit.png"),
               "Figure 5.1", "Pipelined control unit (src/controller.v) showing maindec, aludec, and E/M/W control pipeline registers.", 6.1)

    doc.add_heading("Simulation & FPGA Implementation", level=2)
    add_p(doc,
          "Both tb_decoders (all 15 cases) and tb_controller passed in Icarus Verilog 12.0 and Questa 2024.3 (0 errors). "
          "Table 5.1 prints the exact 8-cycle Questa 2024.3 transcript of tb_controller (no separate GUI screenshot was "
          "supplied, so no synthetic plot is embedded). The FlushE test confirms PCSrcE=0, ALUSrcE=0 (bubble) when jal "
          "is cleared in Decode. FPGA demo lab5_demo (-DLAB5) passed 14/14 instructions in tb_demos.")
    add_table(doc, "Table 5.1", "Verified Questa 2024.3 cycle-by-cycle output of tb_controller",
              ["cyc", "Decode (ImmSrcD)", "Execute (ALUCtl, ALUSrc, RS0, PCSrc)", "Memory (MemW, RegW)", "Writeback (RegW, ResSrc)"],
              [
                  ["1", "lw x2,96(x0) (00)", "nop (000, 1, 0, 0)", "bubble (0, 0)", "bubble (0, 00)"],
                  ["2", "sw x7,84(x3) (01)", "lw (000, 1, 1, 0)",  "nop (0, 1)",    "bubble (0, 00)"],
                  ["3", "sub x7,x7,x2 (00)", "sw (000, 1, 0, 0)",  "lw (0, 1)",     "nop (1, 00)"],
                  ["4", "beq x4,x0,+8 (10)", "sub (001, 0, 0, 0)", "sw (1, 0)",     "lw (1, 01)"],
                  ["5", "jal x3,+8 (11)",    "beq (001, 0, 0, 1)", "sub (0, 1)",    "sw (0, 00)"],
                  ["6", "nop (00)",          "jal (000, 0, 0, 1)", "beq (0, 0)",    "sub (1, 00)"],
                  ["7", "nop (00)",          "nop (000, 1, 0, 0)", "jal (0, 1)",    "beq (0, 00)"],
                  ["8", "nop (00)",          "nop (000, 1, 0, 0)", "nop (0, 1)",    "jal (1, 10)"],
              ], font_size=8.0, mono_cols={2, 3, 4}, left_cols={1})
    add_questions(doc, [
        ("Q1.", "ALUOp is consumed immediately in Decode by aludec to produce ALUControlD, which is then pipelined to Execute."),
        ("Q2.", "Only lw has ResultSrcE[0] = 1 (ResultSrc = 01); the hazard unit uses it to detect load-use hazards in Execute."),
        ("Q3.", "Because PCSrcE = (BranchE & ZeroE) | JumpE, even with ZeroE = 1, PCSrcE only asserts when BranchE=1 (beq, cycle 5) or JumpE=1 (jal, cycle 6)."),
        ("Q4.", "Driving ZeroE = 0 during the beq cycle in tb_controller and asserting PCSrcE == 0 immediately kills mutant M13."),
    ])

    # --- LAB 6 ---
    add_h1(doc, "Home Exercise 6", page_break=True)
    add_table(doc, "Table H6.1", "Hazard-unit truth table (completed and verified 10/10 by tb_hazard)",
              ["Case", "Rs1D,2D", "Rs1E,2E", "RdE,M,W", "PCS,RS0,RWM,RWW", "FAE", "FBE", "StF/D", "FlD", "FlE"],
              [
                  ["no hazard",       "1,2", "3,4", "5,6,7", "0,0,1,1", "00", "00", "0", "0", "0"],
                  ["Rs1E == RdM",     "1,2", "6,4", "5,6,7", "0,0,1,1", "10", "00", "0", "0", "0"],
                  ["Rs2E == RdW",     "1,2", "3,7", "5,6,7", "0,0,1,1", "00", "01", "0", "0", "0"],
                  ["RdM==RdW (M wins)","1,2","6,6", "5,6,6", "0,0,1,1", "10", "10", "0", "0", "0"],
                  ["RegWrite=0",      "1,2", "6,7", "5,6,7", "0,0,0,0", "00", "00", "0", "0", "0"],
                  ["x0 never fwd",    "1,2", "0,0", "5,0,0", "0,0,1,1", "00", "00", "0", "0", "0"],
                  ["lw, Rs1D==RdE",   "5,2", "3,4", "5,6,7", "0,1,1,1", "00", "00", "1", "0", "1"],
                  ["lw, Rs2D==RdE",   "1,5", "3,4", "5,6,7", "0,1,1,1", "00", "00", "1", "0", "1"],
                  ["ALU op in E",     "5,2", "3,4", "5,6,7", "0,0,1,1", "00", "00", "0", "0", "0"],
                  ["taken branch",    "1,2", "3,4", "5,6,7", "1,0,1,1", "00", "00", "0", "1", "1"],
              ], font_size=8.0, mono_cols={5, 6, 7, 8, 9}, left_cols={0})

    add_h1(doc, "Lab Exercise 6 – The Hazard Unit")
    doc.add_heading("Objectives, Background & Design", level=2)
    add_p(doc,
          "Figure 6.1 details the purely combinational hazard unit (src/hazard.v) implementing forwarding with "
          "Memory-over-Writeback priority and x0 blocking, load-use stall detection, and taken-branch/jump flushing. "
          "Table 6.1 summarizes each hazard class and its hardware solution.")
    add_figure(doc, os.path.join(DIAG, "fig07_hazard_unit.png"),
               "Figure 6.1", "Combinational hazard unit (src/hazard.v) generating ForwardAE/BE, StallF/D, and FlushD/E.", 6.1)
    add_table(doc, "Table 6.1", "Hazards of the pipelined processor and their solutions",
              ["Hazard Class", "Condition", "Action", "Penalty"],
              [
                  ["ALU RAW (distance 1)", "RsE == RdM & RegWriteM & RdM != 0", "ForwardAE/BE = 10 (ALUResultM)", "0 cycles"],
                  ["ALU RAW (distance 2)", "RsE == RdW & RegWriteW & RdW != 0", "ForwardAE/BE = 01 (ResultW)", "0 cycles"],
                  ["Load-Use RAW", "ResultSrcE0 & (Rs1D==RdE | Rs2D==RdE)", "StallF=StallD=1, FlushE=1", "1 cycle"],
                  ["Taken Branch / Jump", "PCSrcE = (BranchE & ZeroE) | JumpE", "FlushD=1, FlushE=1", "2 cycles"],
              ], font_size=8.2, mono_cols={1, 2}, left_cols={0})
    add_code(doc, "Listing 6.1 – src/hazard.v (complete combinational hazard unit)",
             read_txt(os.path.join(ROOT, "src", "hazard.v")), font_size=7.9)
    doc.add_heading("Simulation", level=2)
    add_p(doc, "tb_hazard passed all 10/10 directed cases in both Icarus Verilog 12.0 and Questa 2024.3 (0 errors).")
    add_questions(doc, [
        ("Q1.", "lw x0, 0(x1) followed by add x13, x0, x2 (in t2_lwstall) triggers an unnecessary 1-cycle stall because Rs1D == RdE == 0; the result remains correct (x0 stays 0)."),
        ("Q2.", "Comparing Rs2D even for I-type instructions may occasionally insert a harmless 1-cycle bubble if immediate bits [24:20] equal RdE, trading rare minor latency for simpler logic."),
        ("Q3.", "On a load-use stall, Decode holds its dependent instruction (StallD=1, FlushD=0) while Execute gets a bubble (FlushE=1); on a taken branch both Decode and Execute hold wrong-path instructions so FlushD=FlushE=1."),
        ("Q4.", "No; lwStall requires lw in Execute (ResultSrcE0=1), whereas PCSrcE requires beq or jal in Execute—mutually exclusive opcodes."),
    ])


# =====================================================================
# PART B – NINE-STEP ASSEMBLY (LAB EXERCISES 7–15)
# =====================================================================
def build_part_b(doc):
    # --- LAB 7 (Step 1) ---
    add_h1(doc, "Home Exercise 7", page_break=True)
    add_table(doc, "Table H7.1", "Fetch stage expected values, cycles 1–15 (verified by tb_step1)",
              ["Cycle", "PCF", "InstrF", "PCPlus4F", "PCSrcE", "PCTargetE", "Note"],
              [
                  ["1", "00000000", "00500113", "00000004", "0", "00000000", "addi x2,x0,5"],
                  ["2", "00000004", "00C00193", "00000008", "0", "00000000", "addi x3,x0,12"],
                  ["3", "00000008", "FF718393", "0000000C", "0", "00000000", "addi x7,x3,-9"],
                  ["4–12", "0x0C..0x2C", "(sequential)", "PC+4", "0", "00000000", "9 sequential fetches"],
                  ["13", "00000030", "402383B3", "00000034", "1", "00000010", "redirect requested"],
                  ["14", "00000010", "0041F2B3", "00000014", "0", "00000010", "PC loaded with target"],
                  ["15", "00000014", "004282B3", "00000018", "0", "00000010", "sequential again"],
              ], font_size=8.1, mono_cols={1, 2, 3, 5}, left_cols={6})

    add_h1(doc, "Lab Exercise 7 – Step 1: The Fetch Stage")
    doc.add_heading("Objectives, Design & Simulation", level=2)
    add_p(doc,
          "Step 1 (steps/step1_fetch.v) builds the Fetch stage: pcmux (mux2), pcreg (flopenr, en=1), pcadd (PCF+4), "
          "and imem. tb_step1 passed all 15 cycles in Icarus Verilog 12.0 and Questa 2024.3 (0 errors). "
          "Figure 7.1 shows the actual QuestaSim GUI waveform captured from modelsim/sim_fetch_stage.do, clearly "
          "showing PCF advancing by 4 every cycle until PCSrcE=1, PCTargetE=00000010 redirects PCNextF in cycle 13 "
          "and PCF jumps to 00000010 (InstrF=0041f2b3) in cycle 14.")
    add_figure(doc, os.path.join(WAVE_GUI, "fetch_stage.png"),
               "Figure 7.1", "Actual QuestaSim 2024.3 GUI waveform of tb_step1 (sim_fetch_stage.do) showing sequential fetch and PCSrcE=1 redirect to 0x00000010.", 6.5)
    add_questions(doc, [
        ("Q1.", "pcreg updates only on the rising clock edge ending cycle 13, so PCTargetE=0x10 appears on PCF in cycle 14."),
        ("Q2.", "Cycle 22 would fetch PCF = 0x54, reading nop (0x00000013)."),
        ("Q3.", "A synchronous block-RAM imem with 1-cycle read latency shifts instruction availability by one cycle and complicates branch redirection timing."),
    ])

    # --- LAB 8 (Step 2) ---
    add_h1(doc, "Home Exercise 8", page_break=True)
    add_table(doc, "Table H8.1", "Decode stage representative values, cycles 1–22 (verified by tb_step2)",
              ["Cycle", "PCF", "PCD", "InstrD", "rs1, rs2, rd", "RD1D", "RD2D"],
              [
                  ["1", "00000000", "00000000", "00000000", "0, 0, 0", "00000000", "00000000"],
                  ["2", "00000004", "00000000", "00500113", "0, 5, 2", "00000000", "00000050"],
                  ["3", "00000008", "00000004", "00C00193", "0, 12, 3", "00000000", "000000C0"],
                  ["4", "0000000C", "00000008", "FF718393", "3, 23, 7", "00000030", "00000170"],
                  ["16", "0000003C", "00000038", "06002103", "0, 0, 2", "00000000", "00000000"],
                  ["18", "00000044", "00000040", "008001EF", "0, 8, 3", "00000000", "00000080"],
                  ["22", "00000054", "00000050", "00210063", "2, 2, 0", "00000020", "00000020"],
              ], font_size=8.1, mono_cols={1, 2, 3, 5, 6})

    add_h1(doc, "Lab Exercise 8 – Step 2: Adding the Decode Register and the Register File")
    doc.add_heading("Objectives, Design & Simulation", level=2)
    add_p(doc,
          "Step 2 (steps/step2_decode.v) adds the 96-bit Decode register regD (flopenrc, clear=0, en=1) and a read-only "
          "regfile preloaded with x[i] = 0x10 * i. tb_step2 passed all 22 cycles in both Icarus Verilog 12.0 and "
          "Questa 2024.3 (0 errors). Note that in cycle 4, addi x7,x3,-9 reads preloaded x3 = 0x30 because Writeback "
          "and forwarding do not exist yet.")
    add_questions(doc, [
        ("Q1.", "PCF is the address of InstrF entering regD; storing PCD would hold the previous instruction's PC."),
        ("Q2.", "Reading x5 from bits [24:20] of addi is harmless (ALUSrc selects ImmExt, ignoring RD2) and enables fixed-format parallel decode."),
        ("Q3.", "0x00000000 has op=0000000, decoded by maindec as an all-zero harmless bubble."),
    ])

    # --- LAB 9 (Step 3) ---
    add_h1(doc, "Home Exercise 9", page_break=True)
    add_table(doc, "Table H9.1", "Decode-stage control signals, cycles 13–22 (verified by tb_step3)",
              ["Cycle", "InstrD", "ImmSrc", "ImmExtD", "RegW", "ALUSrc", "MemW", "ResSrc", "Br", "J", "ALUCtl"],
              [
                  ["13", "005203B3 (add)", "00", "00000005", "1", "0", "0", "00", "0", "0", "000"],
                  ["14", "402383B3 (sub)", "00", "00000402", "1", "0", "0", "00", "0", "0", "001"],
                  ["15", "0471AA23 (sw)",  "01", "00000054", "0", "1", "1", "00", "0", "0", "000"],
                  ["16", "06002103 (lw)",  "00", "00000060", "1", "1", "0", "01", "0", "0", "000"],
                  ["17", "005104B3 (add)", "00", "00000005", "1", "0", "0", "00", "0", "0", "000"],
                  ["18", "008001EF (jal)", "11", "00000008", "1", "0", "0", "10", "0", "1", "000"],
                  ["19", "00100113 (addi)","00", "00000001", "1", "1", "0", "00", "0", "0", "000"],
                  ["20", "00910133 (add)", "00", "00000009", "1", "0", "0", "00", "0", "0", "000"],
                  ["21", "0221A023 (sw)",  "01", "00000020", "0", "1", "1", "00", "0", "0", "000"],
                  ["22", "00210063 (beq)", "10", "00000000", "0", "0", "0", "00", "1", "0", "001"],
              ], font_size=7.9, mono_cols={1, 2, 3, 7, 10}, left_cols={1})

    add_h1(doc, "Lab Exercise 9 – Step 3: Adding the Control Decoders and the Extend Unit")
    doc.add_heading("Objectives, Design & Simulation", level=2)
    add_p(doc,
          "Step 3 (steps/step3_decode_ctrl.v) integrates maindec, aludec, and extend into Decode. tb_step3 passed "
          "all 22 cycles in Icarus Verilog 12.0 and Questa 2024.3 (0 errors). Figure 9.1 displays the actual QuestaSim "
          "GUI waveform captured from modelsim/sim_decode_stage.do covering all 22 cycles, clearly showing ImmSrcD "
          "switching across 00/01/10/11, BranchD pulses, JumpD at jal (008001ef), MemWriteD on sw, and ResultSrcD "
          "(01 for lw, 10 for jal).")
    add_figure(doc, os.path.join(WAVE_GUI, "decode_stage.png"),
               "Figure 9.1", "Actual QuestaSim 2024.3 GUI waveform of tb_step3 (sim_decode_stage.do) showing Decode datapath and control signals across cycles 1–22.", 6.5)
    add_questions(doc, [
        ("Q1.", "For sub x7,x7,x2 (0x402383B3), ImmSrc=00 makes extend sign-extend bits [31:20]=0x402; ignored because ALUSrc=0."),
        ("Q2.", "Without an Execute stage or branch flush, Fetch continues sequentially through 0x24 (addi x5,x0,0)."),
        ("Q3.", "Switching or to ori changes ALUSrcD from 0 to 1 (keeping RegWrite=1, ALUControl=011)."),
    ])

    # --- LAB 10 (Step 4) ---
    add_h1(doc, "Home Exercise 10", page_break=True)
    add_table(doc, "Table H10.1", "Execute-stage highlights, cycles 15–26 (verified by tb_step4)",
              ["Cycle", "PCF", "PCE", "ALUCtl / ALUSrc", "SrcAE", "SrcBE", "ALUResultE", "Zero", "PCSrcE", "PCTargetE"],
              [
                  ["15", "0038", "0030", "001 / 0", "00000070", "00000020", "00000050", "0", "0", "0432"],
                  ["16", "003C", "0034", "000 / 1", "00000030", "00000054", "00000084", "0", "0", "0088"],
                  ["17", "0040", "0038", "000 / 1", "00000000", "00000060", "00000060", "0", "0", "0098"],
                  ["19 (jal)", "0048", "0040", "000 / 0", "00000000", "00000080", "00000080", "0", "1", "0048"],
                  ["20 (unflushed)", "0048", "0044", "000 / 1", "00000000", "00000001", "00000001", "0", "0", "0045"],
                  ["21 & 22 (dup!)", "004C/50", "0048", "000 / 0", "00000020", "00000090", "000000B0", "0", "0", "0051"],
                  ["24 (beq)", "0058", "0050", "001 / 0", "00000020", "00000020", "00000000", "1", "1", "0050"],
              ], font_size=7.9, mono_cols={1, 2, 4, 5, 6, 9})

    add_h1(doc, "Lab Exercise 10 – Step 4: Adding the Execute Stage")
    doc.add_heading("Objectives, Design & Simulation", level=2)
    add_p(doc,
          "Step 4 (steps/step4_execute.v) adds regE (175b floprc), controlregE (10b floprc), srcbmux, alu, branchadd, "
          "and PCSrcE closing the branch feedback loop to pcmux. tb_step4 passed all 26 cycles in Icarus Verilog 12.0 "
          "and Questa 2024.3 (0 errors). Figure 10.1 displays the actual QuestaSim GUI waveform from "
          "modelsim/sim_execute_stage.do, showing the control hazard clearly: without flushing, jal (cycle 19 -> 0x48) "
          "allows 0x44 to enter EX (cycle 20) and executes 0x48 twice (cycles 21 and 22).")
    add_figure(doc, os.path.join(WAVE_GUI, "execute_stage.png"),
               "Figure 10.1", "Actual QuestaSim 2024.3 GUI waveform of tb_step4 (sim_execute_stage.do) showing ALU execution, jal redirect (C19), and final beq redirect (C24).", 6.5)
    add_questions(doc, [
        ("Q1.", "No; 11 != 3 so beq x5,x7,end is not taken in the complete processor either."),
        ("Q2.", "The ALU is busy computing rs1 - rs2 for the branch comparison in the same cycle, so branchadd computes PCE + ImmExtE in parallel."),
        ("Q3.", "In cycles 1–2 the Execute register holds reset zeros (BranchE=0, JumpE=0), so PCSrcE stays 0 regardless of ZeroE."),
        ("Q4.", "Resolving branches in Execute incurs a 2-cycle penalty per taken branch or jump."),
    ])

    # --- LAB 11 (Step 5) ---
    add_h1(doc, "Home Exercise 11", page_break=True)
    add_table(doc, "Table H11.1", "Memory-stage key events, cycles 17–24 (verified by tb_step5)",
              ["Cycle", "PCM", "MemW", "ALUResultM", "WriteDataM", "ReadDataM", "RegW", "RdM", "ResSrc"],
              [
                  ["17 (sw)", "0034", "1", "00000084 (132)", "00000070", "d00d0084", "0", "20", "00"],
                  ["18 (lw)", "0038", "0", "00000060 (96)",  "00000000", "d00d0060", "1", "2",  "01"],
                  ["19 (add)","003C", "0", "00000070",       "00000050", "d00d0070", "1", "9",  "00"],
                  ["20 (jal)","0040", "0", "00000080",       "00000080", "d00d0080", "1", "3",  "10"],
                  ["24 (sw)", "004C", "1", "00000050 (80)",  "00000020", "d00d0050", "0", "0",  "00"],
              ], font_size=8.1, mono_cols={1, 3, 4, 5})

    add_h1(doc, "Lab Exercise 11 – Step 5: Adding the Memory Stage")
    doc.add_heading("Objectives, Design & Simulation", level=2)
    add_p(doc,
          "Step 5 (steps/step5_memory.v) adds regM (101b flopr), controlregM (4b flopr), and dmem (preloaded "
          "0xD00D0000 + 4i). tb_step5 passed all 26 cycles in Icarus Verilog 12.0 and Questa 2024.3 (0 errors), "
          "writing M[132] = 0x00000070 (cycle 17) and M[80] = 0x00000020 (cycle 24) using preloaded register values.")
    add_questions(doc, [
        ("Q1.", "PCPlus4M is forwarded to Writeback as the return address for jal (ResultSrcW=10); PC itself is only needed in Execute for branchadd."),
        ("Q2.", "Loaded value D00D0060 read in cycle 18 (MEM) is written to x2 in cycle 19 (WB)."),
        ("Q3.", "Writing dmem on negedge would halve the Memory stage write setup margin without any pipeline benefit."),
    ])

    # --- LAB 12 (Step 6) ---
    add_h1(doc, "Home Exercise 12", page_break=True)
    add_table(doc, "Table H12.1", "Key register writes of riscvtest_nops on step 6 (no hazard unit)",
              ["Instruction", "WB Cycle", "Result", "Instruction", "WB Cycle", "Result"],
              [
                  ["addi x2,x0,5", "5", "x2 = 5", "or x4,x7,x2", "12", "x4 = 7"],
                  ["addi x3,x0,12", "6", "x3 = 12", "and x5,x3,x4", "15", "x5 = 4"],
                  ["addi x7,x3,-9", "9", "x7 = 3", "sw x2,0x20(x3)", "M@47", "M[100] = 25 (last event)"],
              ], font_size=8.2)

    add_h1(doc, "Lab Exercise 12 – Step 6: Adding the Writeback Stage (Datapath without Hazard Unit)")
    doc.add_heading("Objectives, Design & Simulation", level=2)
    add_p(doc,
          "Step 6 (steps/step6_writeback.v) adds regW (101b flopr), resultmux (mux3), and the WB-to-regfile writeback "
          "path, completing the datapath without any hazard unit. step6_top PASSES software-scheduled riscvtest_nops "
          "(16 events, last cycle 47, 49 total cycles), but FAILS unmodified riscvtest at cycle 7 (x7 = xxxxxxxx because "
          "x3 is read before cycle 6 writeback).")
    add_questions(doc, [
        ("Q1.", "Any RAW dependence with distance 1 or 2 is a data hazard on step 6 (distance >= 3 is safe via falling-edge register write)."),
        ("Q2.", "Unmodified riscvtest takes 28 cycles on the complete processor versus 49 cycles for riscvtest_nops."),
        ("Q3.", "Comparing exact cycle numbers catches missing stalls, duplicated pipeline registers, or shifted timing even if final memory contents appear correct."),
        ("Q4.", "Removing one nop after beq x4,x0,around lets addi x5,x0,0 execute speculatively, causing a wrong register write (x5 <- 0) in tb_top."),
    ])

    # --- LAB 13 (Step 7) ---
    add_h1(doc, "Home Exercise 13", page_break=True)
    add_table(doc, "Table H13.1", "Forwarding events of riscvtest_fwd, cycles 5–10 (completed)",
              ["Cycle", "Instruction in E", "Rs1E", "Rs2E", "RdM", "RdW", "FAE", "FBE", "SrcAE", "SrcBE"],
              [
                  ["5",  "addi x7,x3,-9", "3", "(23)", "3", "2", "10", "00", "0000000C", "FFFFFFF7"],
                  ["6",  "or x4,x7,x2",   "7", "2",    "7", "3", "10", "00", "00000003", "00000005"],
                  ["7",  "and x5,x3,x4",  "3", "4",    "4", "7", "00", "10", "0000000C", "00000007"],
                  ["8",  "add x5,x5,x4",  "5", "4",    "5", "4", "10", "01", "00000004", "00000007"],
                  ["9",  "beq x5,x7,end", "5", "7",    "5", "5", "10", "00", "0000000B", "00000003"],
                  ["10", "slt x4,x3,x4",  "3", "4",    "16","5", "00", "00", "0000000C", "00000007"],
              ], font_size=8.1, mono_cols={6, 7, 8, 9}, left_cols={1})

    add_h1(doc, "Lab Exercise 13 – Step 7: Forwarding")
    doc.add_heading("Objectives, Background & Design", level=2)
    add_p(doc,
          "Step 7 (steps/step7_forward.v & steps/forward.v) adds faemux, fbemux, and EX/MEM + MEM/WB bypass logic "
          "(Figure 13.1). Priority strictly favors Memory (10) over Writeback (01) and blocks forwarding for x0.")
    add_figure(doc, os.path.join(DIAG, "fig08_forwarding_datapath.png"),
               "Figure 13.1", "Execute-stage forwarding multiplexers (faemux, fbemux) bypassing ALUResultM and ResultW.", 6.1)
    doc.add_heading("Simulation", level=2)
    add_p(doc,
          "step7_top PASSES riscvtest_fwd (16 events, last cycle 26) and t1_forward (14 events, last cycle 18), while "
          "failing riscvtest_br because ALUResultM holds the load address 0x60 rather than ReadDataM=7. Figure 13.2 "
          "shows the actual QuestaSim GUI waveform captured from modelsim/sim_forwarding.do on t1_forward: note "
          "FAE=01/FBE=10 in cycle 5, MEM-over-WB priority (FAE=10, FBE=10) in cycle 9, x0 suppression in cycle 11, "
          "and store-data forwarding in cycles 13 and 17.")
    add_figure(doc, os.path.join(WAVE_GUI, "forwarding.png"),
               "Figure 13.2", "Actual QuestaSim 2024.3 GUI waveform of t1_forward (sim_forwarding.do) demonstrating EX/MEM (10), MEM/WB (01), and priority forwarding.", 6.5)
    add_questions(doc, [
        ("Q1.", "Memory-stage read data arrives too late for Execute; only lw (ReadDataM) and jal (PCPlus4M) produce results other than ALUResultM."),
        ("Q2.", "Because the 2 instructions after jal are flushed, instructions at the target read rd after jal has already written WB (or via WB forwarding if adjacent without flush)."),
        ("Q3.", "Forwarding supplies operands only from older instructions in Memory and Writeback, never from Execute itself."),
        ("Q4.", "Forwarding eliminated 17 of the 22 nops in riscvtest_nops (leaving 1 load-use nop + 4 branch-slot nops)."),
    ])

    # --- LAB 14 (Step 8) ---
    add_h1(doc, "Home Exercise 14", page_break=True)
    add_table(doc, "Table H14.1", "Load-use stalls observed in t2_lwstall (completed and verified)",
              ["Load Instruction", "Consumer Instruction", "Dependent Reg", "Stall Cycle", "Post-Stall Forwarding"],
              [
                  ["lw x4, 0(x1) (0x18)",   "add x5, x4, x2",  "x4 (rs1)",  "9",  "ForwardAE = 01 in cycle 11"],
                  ["lw x6, 4(x1) (0x20)",   "sub x7, x2, x6",  "x6 (rs2)",  "12", "ForwardBE = 01 in cycle 14"],
                  ["lw x8, 0(x1) (0x28)",   "sw x8, 8(x1)",    "x8 (rs2)",  "15", "ForwardBE = 01 in cycle 17"],
                  ["lw x11, 12(x1) (0x3C)", "lw x12, 4(x11)",  "x11 (rs1)", "21", "ForwardAE = 01 in cycle 23"],
                  ["lw x0, 0(x1) (0x44)",   "add x13, x0, x2", "x0 (rs1)",  "24", "None (harmless x0 stall)"],
              ], font_size=8.2, left_cols={0, 1})

    add_h1(doc, "Lab Exercise 14 – Step 8: The Load-Use Stall")
    doc.add_heading("Objectives, Background & Design", level=2)
    add_p(doc,
          "Step 8 (steps/step8_stall.v & steps/hazard_ls.v) adds lwStallD = ResultSrcE0 & ((Rs1D == RdE) | (Rs2D == RdE)) "
          "driving StallF, StallD, and FlushE. Figure 14.1 shows the cycle-level stall timing on riscvtest.s "
          "(cycles 16–23: lw x2 in EX at C18 holds add x9 in D* and jal in F*, inserts a bubble into EX at C19, "
          "and forwards x2=7 from WB to add x9 in C20).")
    add_figure(doc, os.path.join(DIAG, "fig09_load_use_stall_timing.png"),
               "Figure 14.1", "Load-use stall timing diagram on riscvtest.s (cycles 16–23: lw x2 -> add x9, bubble in C19).", 6.3)
    doc.add_heading("Simulation", level=2)
    add_p(doc,
          "step8_top PASSES riscvtest_br and t2_lwstall (19 events, last cycle 29, 5 load-use stalls), while still "
          "failing riscvtest because taken branches are not flushed. Figure 14.2 shows the actual QuestaSim GUI "
          "waveform captured from modelsim/sim_load_use_stall.do, clearly showing all five stall pulses "
          "(StallF=StallD=FlushE=1) at cycles 9, 12, 15, 21, and 24 followed by WB forwarding (01).")
    add_figure(doc, os.path.join(WAVE_GUI, "load_use_stall.png"),
               "Figure 14.2", "Actual QuestaSim 2024.3 GUI waveform of t2_lwstall (sim_load_use_stall.do) showing all five StallF=StallD=FlushE pulses and post-stall WB forwarding.", 6.5)
    add_questions(doc, [
        ("Q1.", "If Execute were held instead of cleared, lw would stay in Execute forever or execute twice; FlushE lets lw advance to Memory while inserting a harmless bubble."),
        ("Q2.", "With one independent instruction between lw x9 and add x10, lw is in WB when add reaches EX, so ForwardAE/BE=01 forwards x9 with zero stall cycles."),
        ("Q3.", "Adding & (RdE != 5'b0) eliminates the spurious lw x0 stall at minimal cost; the textbook omits it because loads targeting x0 are rare."),
        ("Q4.", "riscvtest has exactly 1 stall cycle (cycle 18), caused by lw x2,96(x0) -> add x9,x2,x5."),
    ])

    # --- LAB 15 (Step 9) ---
    add_h1(doc, "Home Exercise 15", page_break=True)
    add_table(doc, "Table H15.1", "Register writes and memory stores of riscvtest on the complete processor",
              ["Instruction", "W / M Cycle", "Event", "Instruction", "W / M Cycle", "Event"],
              [
                  ["addi x2,x0,5",   "W@5",  "x2 = 5",             "add x7,x4,x5",  "W@17", "x7 = 12 (0x0C)"],
                  ["addi x3,x0,12",  "W@6",  "x3 = 12",            "sub x7,x7,x2",  "W@18", "x7 = 7"],
                  ["addi x7,x3,-9",  "W@7",  "x7 = 3",             "sw x7,84(x3)",  "M@18", "M[96] = 7"],
                  ["or x4,x7,x2",    "W@8",  "x4 = 7",             "lw x2,96(x0)",  "W@20", "x2 = 7"],
                  ["and x5,x3,x4",   "W@9",  "x5 = 4",             "add x9,x2,x5",  "W@22", "x9 = 18 (post-stall)"],
                  ["add x5,x5,x4",   "W@10", "x5 = 11",            "jal x3,end",    "W@23", "x3 = 0x44, -> 0x48"],
                  ["slt x4,x3,x4",   "W@12", "x4 = 0",             "add x2,x2,x9",  "W@26", "x2 = 25 (0x19)"],
                  ["slt x4,x7,x2",   "W@16", "x4 = 1 (post-flush)","sw x2,0x20(x3)","M@26", "M[100] = 25 (0x19)"],
              ], font_size=8.0, mono_cols={1, 4})

    add_h1(doc, "Lab Exercise 15 – Step 9: Branches and Jumps – the Complete Processor")
    doc.add_heading("Objectives, Background & Design", level=2)
    add_p(doc,
          "Step 9 (src/top.v = riscv + imem + dmem) completes the processor by driving FlushD = PCSrcE and "
          "FlushE = lwStallD | PCSrcE. Figure 15.1 illustrates the two-cycle branch flush timing on riscvtest.s "
          "(taken beq x4,x0,around at cycle 11).")
    add_figure(doc, os.path.join(DIAG, "fig10_branch_flush_timing.png"),
               "Figure 15.1", "Branch control hazard and two-cycle flush timing diagram on riscvtest.s (cycles 9–16: taken beq).", 6.3)

    doc.add_heading("Simulation – Real QuestaSim GUI Waveforms & Performance", level=2)
    add_p(doc,
          "The complete processor passes ALL 7 directed programs (including riscvtest: 16 events, last cycle 26; "
          "t3_branch: 18 events, last cycle 50; textbook testbench: 'Simulation succeeded (cycle 25)'). Figures 15.2, "
          "15.3, and 15.4 present the three actual QuestaSim GUI captures covering Memory/Writeback, Branch/Jump "
          "flushing on t3_branch, and the full wave.do capture of riscvtest.s (Cursor 1 = 120 ns [C11 beq flush], "
          "Cursor 2 = 190 ns [C18 stall & M[96]=7], Cursor 3 = 270 ns [C26 M[100]=0x19=25]). Table 15.1 compares "
          "measured cycle counts and CPI across the test programs.")
    add_figure(doc, os.path.join(WAVE_GUI, "memory_writeback.png"),
               "Figure 15.2", "Actual QuestaSim 2024.3 GUI waveform of Memory and Writeback stages (sim_memory_writeback.do) confirming M[96]=7 (C18) and M[100]=0x19=25 (C26).", 6.5)
    add_figure(doc, os.path.join(WAVE_GUI, "branch_flush.png"),
               "Figure 15.3", "Actual QuestaSim 2024.3 GUI waveform of t3_branch (sim_branch_flush.do) showing taken branch/jump FlushD=FlushE pulses and the C35 load-use stall.", 6.5)
    add_figure(doc, os.path.join(WAVE_GUI, "complete_processor.png"),
               "Figure 15.4", "Actual QuestaSim 2024.3 GUI complete wave.do capture on riscvtest.s (cycles 0–29) with cursors at 120 ns (C11 beq), 190 ns (C18 stall/M[96]=7), and 270 ns (C26 M[100]=0x19).", 6.55)
    add_table(doc, "Table 15.1", "Measured cycle count and CPI (actual run_all.sh / rvgold.py output)",
              ["Program", "Instructions (N)", "Total Cycles", "Stalls", "Flushed Bubbles", "CPI = (C-4)/N"],
              [
                  ["riscvtest_nops (step 6)", "41", "49", "0", "4", "1.098 (2.37 eff.)"],
                  ["riscvtest_fwd",  "20", "28", "0", "4", "1.200"],
                  ["riscvtest",      "19", "28", "1", "4", "1.263"],
                  ["t1_forward",     "16", "20", "0", "0", "1.000"],
                  ["t2_lwstall",     "22", "31", "5", "0", "1.227"],
                  ["t3_branch",      "31", "52", "1", "16", "1.548"],
                  ["200 random tests", "11,294", "13,364", "206", "1,064", "1.112 avg"],
              ], font_size=8.2, mono_cols={1, 2, 3, 4, 5}, left_cols={0})
    add_questions(doc, [
        ("Q1.", "Resolving branches in Decode cuts taken-branch penalty from 2 cycles to 1, but adds a Decode comparator and new Decode forwarding/stall hazards."),
        ("Q2.", "Each iteration of done: beq x2,x2,done takes 3 cycles (1 execute + 2 flush cycles), yielding CPI = 3.0."),
        ("Q3.", "Unconditional flushing avoids decoding InstrD inside the hazard unit, keeping FlushD = PCSrcE fast and simple."),
        ("Q4.", "jal at 0x40 is fetched in cycle 18 and held in cycle 19 (F*) because lw x2 -> add x9 stalls Fetch/Decode in cycle 18."),
        ("Q5.", "Speedup of complete processor over step-6 with nops = 49 / 28 = 1.75x (effective CPI per useful instruction drops from 2.37 to 1.263)."),
    ])


# =====================================================================
# PART C – VERIFICATION, FPGA & EXTENSION (LAB EXERCISES 16–18)
# =====================================================================
def build_part_c(doc):
    # --- LAB 16 ---
    add_h1(doc, "Home Exercise 16", page_break=True)
    add_p(doc,
          "Verification compares every architectural side effect (register write rd/value/cycle and memory store "
          "address/data/cycle) between the Verilog RTL and an independent Python golden model (tools/rvgold.py). "
          "Table 16.1 contrasts the two system testbenches used in this laboratory.")
    add_table(doc, "Table 16.1", "The two system testbenches of the project",
              ["Testbench", "What It Checks", "Result in This Project"],
              [
                  ["tb/testbench.v (textbook)", "Final store only: Mem[100] == 25", "Simulation succeeded (cycle 25)"],
                  ["tb/tb_top.v (self-checking)", "Every reg write & store (rd/addr, value, exact cycle) vs rvgold.py", "PASS on all 7 directed + 200/200 random tests"],
              ], font_size=8.3, left_cols={0, 1, 2})

    add_h1(doc, "Lab Exercise 16 – Verification of the Complete Processor")
    doc.add_heading("Objectives, Design & Simulation", level=2)
    add_p(doc,
          "Execute 200 constrained-random programs generated by tools/rand_test.py (forward-only branches guarantee "
          "termination) and inject 18 single-line RTL faults using tools/mutate.py to quantify verification strength. "
          "Actual measured results: random: 200 PASS, 0 FAIL | 11,294 instructions, 13,364 cycles, 206 stalls, 1,064 "
          "flush bubbles, avg CPI 1.112. Table 16.2 shows the complete mutation kill matrix: 15/18 (83.3%) killed by "
          "unit tests, 16/18 (88.9%) killed by system tests, and 18/18 (100.0%) combined.")
    mut_rows = [
        ["M1",  "No forwarding from Memory (SrcA)", "hazard.v", "tb_hazard", "riscvtest"],
        ["M2",  "Forwarding priority W before M", "hazard.v", "tb_hazard", "t1_forward"],
        ["M3",  "Forwarding ignores x0 check", "hazard.v", "tb_hazard", "t1_forward"],
        ["M4",  "No forwarding on SrcB / WriteData", "hazard.v", "tb_hazard", "riscvtest"],
        ["M5",  "No load-use stall", "hazard.v", "tb_hazard", "riscvtest"],
        ["M6",  "Stall checks only Rs1D", "hazard.v", "tb_hazard", "t2_lwstall"],
        ["M7",  "FlushD missing", "hazard.v", "tb_hazard", "riscvtest"],
        ["M8",  "FlushE missing on branch", "hazard.v", "tb_hazard", "riscvtest"],
        ["M9",  "FlushE missing on stall", "hazard.v", "tb_hazard", "riscvtest"],
        ["M10", "StallF missing", "hazard.v", "tb_hazard", "riscvtest"],
        ["M11", "Decode register not stalled", "datapath.v", "-- alive --", "riscvtest"],
        ["M12", "Execute control register never cleared", "controller.v", "tb_controller", "t2_lwstall"],
        ["M13", "Branch taken without Zero", "controller.v", "-- alive --", "riscvtest"],
        ["M14", "Register file written on rising edge", "regfile.v", "tb_regfile", "riscvtest"],
        ["M15", "slt without overflow correction", "alu.v", "tb_alu", "-- alive --"],
        ["M16", "B-type immediate bit 11 lost", "extend.v", "tb_extend", "-- alive --"],
        ["M17", "jal writes ALU result, not PC+4", "datapath.v", "-- alive --", "riscvtest"],
        ["M18", "sub decoded for I-type", "aludec.v", "tb_decoders", "riscvtest"],
    ]
    add_table(doc, "Table 16.2", "Mutants and the first test that kills each of them (actual tools/mutate.py output)",
              ["ID", "Injected Fault", "File", "Killed by Unit Test", "Killed by System Test"],
              mut_rows, font_size=7.9, mono_cols={0, 2, 3, 4}, left_cols={1})
    add_p(doc,
          "M11, M13, and M17 survive unit tests because they represent integration bugs (or ZeroE held high in "
          "tb_controller), yet all three are caught immediately by riscvtest. M15 (SLT overflow) and M16 (B-type "
          "bit 11 >= 2048 B) survive system programs due to the 64-word imem size and small operands, yet both are "
          "killed by tb_alu and tb_extend.", bold_prefix="Surviving Mutant Analysis: ", size=10.3)
    add_questions(doc, [
        ("Q1.", "If rvgold.py shared the same bug as the RTL, both would produce matching wrong traces (false pass), violating verification independence."),
        ("Q2.", "Forward-only branches guarantee acyclic control flow so every random program terminates cleanly."),
        ("Q3.", "Unit tests alone = 15/18 (83.3%); system tests alone = 16/18 (88.9%); combined = 18/18 (100.0%)."),
        ("Q4.", "Unaligned memory accesses, memory wrap-around beyond 64 words, and unsupported opcodes/funct3 are not exhaustively tested."),
    ])

    # --- LAB 17 ---
    add_h1(doc, "Home Exercise 17", page_break=True)
    add_p(doc,
          "Table H17.1 summarizes the expected Terasic DE2-115 board displays and LEDs across riscvtest execution "
          "(verified completely by tb_board.v and tb_de2_115.v).")
    add_table(doc, "Table H17.1", "Expected DE2-115 board displays and hardware test checklist (riscvtest)",
              ["Press (Cycle)", "Switch Setup", "Expected Display & LEDs (Sim-Verified)", "Physical Board"],
              [
                  ["Reset (C1)",   "KEY[0], sel=000", "PCF=0000, done=0 (LEDR9=0, LEDG0=0)", "Pending board"],
                  ["Press 1 (C2)", "sel=001, SW8=0/1","InstrD=00500113 (lower 0113, upper 0050)", "Pending board"],
                  ["Press 4 (C5)", "sel=000",         "PCF=0010, ForwardAE=10 (LEDR6..5=10, HEX4=8)", "Pending board"],
                  ["Press 10 (C11)","sel=001",        "PCF=0028, InstrD=00000293, FlushD=FlushE=1", "Pending board"],
                  ["Press 17 (C18)","sel=000",        "PCF=0040, StallD=1, FlushE=1, MemWriteM=1", "Pending board"],
                  ["Press 20 (C21)","sel=000",        "PCF=0048, FlushD=FlushE=1 (jal flush)", "Pending board"],
                  ["Press 25 (C26)","sel=010 / 111",  "ALUResultM=0064 (100), WriteDataM=0019 (25)", "Pending board"],
                  ["Press 26 (C27)","sel=101",        "cycles=001A (26), done=1 (LEDR9=1, LEDG0=1)", "Pending board"],
                  ["Inspect Regs", "sel=011, addr=2,9","x2=00000019 (25), x9=00000012 (18)", "Pending board"],
                  ["Inspect Mem",  "sel=100, addr=24,25","Mem[96]=00000007 (7), Mem[100]=00000019 (25)", "Pending board"],
                  ["Run Mode",     "SW[9]=1, sel=000","PCF loops 0050 -> 0054 -> 0058 at ~2.98 Hz", "Pending board"],
              ], font_size=8.0, left_cols={2})

    add_h1(doc, "Lab Exercise 17 – The Pipelined Processor on the FPGA Kit (Terasic DE2-115)")
    doc.add_heading("Objectives, Background & Design", level=2)
    add_p(doc,
          "Adapt the board-independent cpu_board.v wrapper (unmodified datapath) from the manual's Basys 3 / DE10-Lite "
          "examples to the Terasic DE2-115 (Cyclone IV E EP4CE115F29C7, 50 MHz CLOCK_50 on PIN_Y2). Figures 17.1 and "
          "17.2 illustrate the system architecture and verified DE2-115 pin map; Tables 17.1 and 17.2 detail controls, "
          "displays, and sel[2:0] multiplexing. All 106 pin locations and I/O standards were extracted directly from "
          "Terasic's official DE2_115_pin_assignments.csv (including mixed-bank HEX3[1:0] = 2.5 V, HEX3[6:2] = 3.3-V LVTTL). "
          "At 50 MHz, cpu_board uses DIV=23 (~2.98 Hz auto-run) and DB=19 (~10.5 ms debounce).")
    add_figure(doc, os.path.join(DIAG, "fig12_fpga_de2_115_architecture.png"),
               "Figure 17.1", "Terasic DE2-115 FPGA system architecture wrapping unmodified cpu_board.v and riscv_dbg.", 6.3)
    add_figure(doc, os.path.join(DIAG, "fig13_fpga_de2_115_io_mapping.png"),
               "Figure 17.2", "Terasic DE2-115 board I/O and verified pin assignment map (EP4CE115F29C7).", 6.3)
    add_table(doc, "Table 17.1", "DE2-115 controls and displays (fpga/de2_115/top_de2_115.v — LAB17 mode)",
              ["Board Signal", "Verified Pin(s)", "I/O Std", "Function"],
              [
                  ["CLOCK_50",   "PIN_Y2", "3.3-V LVTTL", "50 MHz board oscillator"],
                  ["KEY[0]",     "PIN_M23", "2.5 V", "Active-low Reset (~KEY[0], debounced)"],
                  ["KEY[1]",     "PIN_M21", "2.5 V", "Active-low STEP clock (1 press = 1 CPU cycle)"],
                  ["SW[4:0]",    "AB28..AB27", "2.5 V", "addr[4:0] for register x[addr] or Mem[addr*4]"],
                  ["SW[7:5]",    "AC26, AD26, AB26", "2.5 V", "Display select sel[2:0] (Table 17.2)"],
                  ["SW[8]",      "PIN_AC25", "2.5 V", "Lower/upper 16-bit half on HEX3..0 (SW[10]=0)"],
                  ["SW[9]",      "PIN_AB25", "2.5 V", "Run mode: 0=STEP, 1=~2.98 Hz auto clock"],
                  ["SW[10]",     "PIN_AC24", "2.5 V", "0=Manual Table 17.1 layout; 1=full 32b HEX7..0"],
                  ["LEDR[9:0]",  "G17..G19", "2.5 V", "{done, MemW, cclk, FAE[1:0], FBE[1:0], FlE, FlD, StD}"],
                  ["LEDG[8:0]",  "F17..E21", "2.5 V", "{sel[2:0], FlE, FlD, StD, MemW, cclk, done}"],
                  ["HEX7..HEX0", "56 pins (CSV)", "2.5 V / 3.3-V LVTTL", "Eight active-low 7-segment hex displays"],
              ], font_size=7.9, mono_cols={0, 1}, left_cols={3})
    add_table(doc, "Table 17.2", "Display select sel[2:0] on SW[7:5]",
              ["SW[7:5]", "Displayed 32-bit Signal", "SW[7:5]", "Displayed 32-bit Signal"],
              [
                  ["000", "PCF (Program Counter)", "100", "Mem[addr*4] (Data Memory word)"],
                  ["001", "InstrD (Instruction in Decode)", "101", "cycles (CPU cycle counter)"],
                  ["010", "ALUResultM (Memory address / ALU)", "110", "ResultW (Writeback value)"],
                  ["011", "reg x[addr] (Register File read)", "111", "WriteDataM (Store data)"],
              ], font_size=8.1, mono_cols={0, 2}, left_cols={1, 3})

    doc.add_heading("Simulation & Quartus Prime Lite 24.1std Compilation Results", level=2)
    add_p(doc,
          "tb_board and tb_de2_115 passed with 0 errors in both Icarus Verilog 12.0 and Questa 2024.3, and all 6 macro "
          "modes (LAB0–LAB5, LAB17) compiled cleanly under iverilog -g2005 -Wall. Full Quartus compilation "
          "(quartus_sh --flow compile de2_115) succeeded with 0 errors, 0 Timing Analyzer warnings, and produced "
          "fpga/de2_115/output_files/de2_115.sof (3,541,736 bytes). AUTO_RAM_RECOGNITION OFF keeps regfile_dbg and "
          "dmem_dbg in deterministic logic flip-flops, eliminating Warning 276027 dual-clock M9K hazards. Tables 17.3 "
          "and 17.4 record the exact Fitter utilization and multi-corner Static Timing Analysis results. Physical "
          "DE2-115 board execution remains pending hardware availability.")
    add_table(doc, "Table 17.3", "Quartus Prime Lite 24.1std.0 Fitter utilization on Cyclone IV E EP4CE115F29C7",
              ["Resource Metric", "Used", "Available", "Utilization"],
              [
                  ["Total Logic Elements", "5,737", "114,480", "5 %"],
                  ["  Total Combinational Functions", "4,856", "114,480", "4 %"],
                  ["  Dedicated Logic Registers", "3,687", "114,480", "3 %"],
                  ["Total Pins (all verified from CSV)", "106", "529", "20 %"],
                  ["Total Memory Bits (AUTO_RAM_RECOGNITION OFF)", "0", "3,981,312", "0 %"],
                  ["Embedded Multiplier 9-bit Elements / PLLs", "0 / 0", "532 / 4", "0 %"],
              ], font_size=8.2, left_cols={0})
    add_table(doc, "Table 17.4", "Quartus multi-corner Static Timing Analysis summary (zero violations, zero warnings)",
              ["Timing Corner / Clock", "Fmax (MHz)", "Setup Slack (ns)", "Hold Slack (ns)", "TNS (ns)"],
              [
                  ["Slow 1200mV 85C — cpu_clk (40 ns)",  "46.76 MHz",  "+10.857", "+0.403", "0.000"],
                  ["Slow 1200mV 85C — CLOCK_50 (20 ns)", "210.17 MHz", "+15.242", "+0.402", "0.000"],
                  ["Slow 1200mV 0C  — cpu_clk (40 ns)",  "50.79 MHz",  "+11.458", "+0.353", "0.000"],
                  ["Slow 1200mV 0C  — CLOCK_50 (20 ns)", "229.20 MHz", "+15.637", "+0.354", "0.000"],
                  ["Fast 1200mV 0C  — cpu_clk (40 ns)",  "—",          "+15.168", "+0.182", "0.000"],
                  ["Fast 1200mV 0C  — CLOCK_50 (20 ns)", "—",          "+17.627", "+0.182", "0.000"],
              ], font_size=8.1, mono_cols={1, 2, 3, 4}, left_cols={0})
    add_p(doc,
          "Worst Slow 85 °C setup path in cpu_clk: controller:c|flopr:controlregW|q[0] (posedge cpu_clk) through "
          "resultmux to regfile_dbg:rf|regs[7][18] (negedge cpu_clk), arrival 12.088 ns vs required 22.945 ns "
          "(+10.857 ns slack, 46.76 MHz Fmax), balanced with regs[2][15] -> regE|q[126] (+10.888 ns).",
          bold_prefix="Measured Critical Path: ", size=10.3)
    add_questions(doc, [
        ("Q1.", "Sharing reset and cpu_clk ensures cycles counts exact processor cycles starting at 0 upon reset rather than 50 MHz wall-clock ticks."),
        ("Q2.", "Without power-up initialization, x9 would hold arbitrary power-up state on FPGA (and xxxxxxxx in simulation) until written at press 22."),
        ("Q3.", "Quartus STA confirms the true critical path on Cyclone IV E is the half-cycle Writeback path from controlregW|q[0] to regfile_dbg (negedge cpu_clk), bounding Slow 85 °C Fmax to 46.76 MHz."),
        ("Q4.", "Replace cpu_clk with CLOCK_50 everywhere and gate all flip-flops with a single-cycle edge-detected tick enable from the debouncer/divider."),
    ])

    # --- LAB 18 ---
    add_h1(doc, "Home Exercise 18 & Lab Exercise 18 – Extension: bne and jalr (optional)", page_break=True)
    doc.add_heading("Objectives, Design & Simulation", level=2)
    add_p(doc,
          "Kept cleanly isolated in ext/ (maindec.v, controller.v, datapath.v, riscv.v), Lab 18 adds jalr (opcode "
          "7'b1100111: RegWrite=1, ImmSrc=00, ALUSrc=1, ResultSrc=10, Jump=1) and bne (funct3=001). controlregE expands "
          "to 12 bits (carrying BneE, JalrE), PCSrcE = (BranchE & (ZeroE ^ BneE)) | JumpE, and jalrmux selects "
          "{ALUResultE[31:1], 1'b0} (clearing bit 0 per RV32I). Table 18.1 summarizes all 6 passing tests.")
    add_table(doc, "Table 18.1", "Lab 18 extension verification results (Icarus Verilog 12.0 + rvgold.py --ext)",
              ["Test Program", "Events Checked", "Last Cycle", "Result", "Key Feature Exercised"],
              [
                  ["ext_riscvtest",  "16", "26", "PASS", "Full base regression parity"],
                  ["ext_t1_forward", "14", "18", "PASS", "Forwarding parity"],
                  ["ext_t2_lwstall", "19", "29", "PASS", "Load-use stall parity"],
                  ["ext_t3_branch",  "18", "50", "PASS", "Branch/jump flush parity"],
                  ["ext_t4_bne",     "25", "60", "PASS", "bne taken/not-taken loops"],
                  ["ext_t5_call",    "33", "71", "PASS", "jal/jalr call-return + lw->jalr stall"],
              ], font_size=8.2, mono_cols={0, 3}, left_cols={4})
    add_questions(doc, [
        ("Q1.", "--ext enables bne/jalr decoding in rvgold.py (without it, rvgold raises ValueError on bne/jalr)."),
        ("Q2.", "blt/bge would reuse the ALU's signed less-than output (sum[31] ^ v) with funct3 decoding in Execute."),
        ("Q3.", "Extending tb_decoders and tb_controller for op=1100111 (jalr) and funct3=001 (bne) with both ZeroE=0 and ZeroE=1 catches mutants removing ^ BneE or dropping & ~1 masking on jalr targets."),
    ])


# =====================================================================
# REFERENCES & APPENDICES (MATCHING MANUAL APPENDICES A–C + DE2-115 D)
# =====================================================================
def build_refs_and_appendices(doc):
    add_h1(doc, "References", page_break=True)
    for ref in [
        "[1] V. M. Thanh, Digital System Design Laboratory – Lab 8 Manual: Design of a Pipelined RISC-V Processor on an FPGA Kit, School of Electrical Engineering, International University – VNU-HCM, Academic Year 2026–2027.",
        "[2] S. L. Harris and D. M. Harris, Digital Design and Computer Architecture: RISC-V Edition, 1st ed. Cambridge, MA, USA: Morgan Kaufmann, 2021, ch. 7, sec. 7.5.",
        "[3] Terasic Technologies Inc., DE2-115 User Manual and Official Pin Assignment CSV (DE2_115_pin_assignments.csv, Cyclone IV E EP4CE115F29C7N), Hsinchu, Taiwan.",
        "[4] Altera / Intel Corporation, Quartus Prime Lite Edition Version 24.1std.0 User Guide: Design Compilation and Timing Analyzer, 2025.",
        "[5] Siemens EDA / Intel Corporation, Questa Intel Starter FPGA Edition-64 Version 2024.3 User Manual and Command Reference, 2024.",
        "[6] S. Williams, Icarus Verilog 12.0 Simulation and Synthesis Tool Documentation.",
    ]:
        add_p(doc, ref, space_after=3.5, size=10.5)

    add_h1(doc, "Appendix A – Complete Regression Output", page_break=True)
    add_p(doc, "Complete actual output of sh run_all.sh (Icarus Verilog 12.0 + Python 3.14) confirming 26 PASS, 0 FAIL:", size=10.3)
    add_code(doc, "results/simulation/regression_summary.log",
             read_txt(os.path.join(SIML, "regression_summary.log")), font_size=7.4)
    add_p(doc, "Questa Intel Starter FPGA Edition 2024.3 full batch regression (modelsim/run_all.do) additionally achieved 22/22 testbenches PASS with 0 compile errors and 0 compile warnings (saved in results/modelsim/transcripts/run_all_transcript.log).", size=10.0)

    add_h1(doc, "Appendix B – Troubleshooting & Environment Notes")
    add_table(doc, "Table B.1", "Key issues encountered and resolved during project execution",
              ["Issue / Symptom", "Confirmed Cause", "Verified Fix"],
              [
                  ["Questa blank gray screen & '_clients()' Tcl error", "Stale LayoutV5.NoDesign registry state (-hide 1 on all panes)", "Delete HKCU\\Software\\Model Technology Incorporated\\ModelSim & relaunch"],
                  ["Questa exit=12 license checkout disallowed", "Single-session nodelocked license held by open GUI (vish.exe)", "Run scripts inside open GUI Transcript or close GUI before batch run"],
                  ["Quartus Warning 276027 on regfile_dbg", "Dual-clock M9K inferred for negedge-write/async-read regfile", "Set AUTO_RAM_RECOGNITION OFF & AUTO_SHIFT_REGISTER_RECOGNITION OFF"],
                  ["run_all.sh failed python3 on Windows", "Windows Store stub intercepted hardcoded python3", "Added cross-platform python3/python detection in run_all.sh & asm.sh"],
                  ["riscv64-unknown-elf-as absent on host", "GNU RISC-V binutils not installed on Windows", "Added pure-Python tools/rv32asm.py fallback (21/21 words match)"],
                  ["top_de2_115.v blocked LAB0–LAB5 macros", "Unconditional `define LAB17 without `ifndef guards", "Guarded default `define LAB17 for clean -DLAB0..-DLAB5 selection"],
              ], font_size=8.0, left_cols={0, 1, 2})

    add_h1(doc, "Appendix C – Signal Glossary")
    add_table(doc, "Table C.1", "Signal glossary of the pipelined RISC-V processor (stage suffixes F, D, E, M, W)",
              ["Signal(s)", "Stage", "Width", "Description"],
              [
                  ["PCF, InstrF, PCPlus4F, PCNextF", "F", "32", "Current PC, fetched instruction, PC+4, selected next PC"],
                  ["InstrD, PCD, PCPlus4D", "D", "32", "Instruction, PC, PC+4 held in Decode register regD"],
                  ["Rs1D, Rs2D, RdD; RD1D, RD2D", "D", "5 / 32", "Source/dest register indices and register-file read data"],
                  ["ImmSrcD, ImmExtD", "D", "2 / 32", "Immediate format select (I/S/B/J) and sign-extended value"],
                  ["SrcAE, SrcBE, WriteDataE", "E", "32", "Forwarded ALU operands and forwarded store data"],
                  ["ALUControlE, ALUResultE, ZeroE", "E", "3 / 32 / 1", "ALU operation, computed result, and zero flag"],
                  ["PCTargetE, PCSrcE, ResultSrcE0", "E", "32 / 1 / 1", "Branch/jump target, redirect decision, load-in-EX flag"],
                  ["ALUResultM, WriteDataM, ReadDataM, MemWriteM", "M", "32 / 1", "Memory address, store word, loaded word, write enable"],
                  ["ResultW, RdW, RegWriteW, ResultSrcW", "W", "32 / 5 / 1 / 2", "Writeback data, destination register, enable, result mux select"],
                  ["ForwardAE, ForwardBE", "E", "2", "Bypass selects: 00=regfile, 01=ResultW, 10=ALUResultM"],
                  ["StallF, StallD, FlushD, FlushE", "F, D, E", "1", "Hazard-unit hold/clear controls for PC, regD, regE, controlregE"],
              ], font_size=8.0, mono_cols={0}, left_cols={3})

    add_h1(doc, "Appendix D – DE2-115 Wrapper, Constraints, ModelSim Scripts & Pin Extract", page_break=True)
    add_code(doc, "fpga/de2_115/top_de2_115.v",
             read_txt(os.path.join(ROOT, "fpga", "de2_115", "top_de2_115.v")), font_size=7.0)
    add_code(doc, "fpga/de2_115/de2_115.sdc",
             read_txt(os.path.join(ROOT, "fpga", "de2_115", "de2_115.sdc")), font_size=7.4)
    add_code(doc, "modelsim/compile.do",
             read_txt(os.path.join(ROOT, "modelsim", "compile.do")), font_size=7.2)
    add_code(doc, "modelsim/wave.do",
             read_txt(os.path.join(ROOT, "modelsim", "wave.do")), font_size=7.0)

    csv_path = os.path.join(ROOT, "fpga", "de2_115", "DE2_115_pin_assignments.csv")
    wanted = ("CLOCK_50", "KEY[0]", "KEY[1]", "SW[0]", "SW[1]", "SW[2]", "SW[3]", "SW[4]",
              "SW[5]", "SW[6]", "SW[7]", "SW[8]", "SW[9]", "SW[10]",
              "LEDR[0]", "LEDR[1]", "LEDR[2]", "LEDR[3]", "LEDR[4]", "LEDR[5]", "LEDR[6]", "LEDR[7]", "LEDR[8]", "LEDR[9]",
              "LEDG[0]", "LEDG[1]", "LEDG[2]", "LEDG[3]", "LEDG[4]", "LEDG[5]", "LEDG[6]", "LEDG[7]", "LEDG[8]")
    pin_map = {}
    with open(csv_path, encoding="utf-8") as f:
        hdr = None
        for line in f:
            if line.startswith("To,"):
                hdr = line.strip().split(",")
                break
        for row in csv.DictReader(f, fieldnames=hdr):
            pin_map[row["To"].strip()] = (row["Location"].strip(), row["I/O Standard"].strip())
    pin_rows = []
    half = (len(wanted) + 1) // 2
    for i in range(half):
        s1 = wanted[i]
        l1, io1 = pin_map[s1]
        if i + half < len(wanted):
            s2 = wanted[i + half]
            l2, io2 = pin_map[s2]
        else:
            s2 = l2 = io2 = ""
        pin_rows.append([s1, l1, io1, s2, l2, io2])
    add_table(doc, "Table D.1", "Verified DE2-115 Clock, Button, Switch, and LED Pin Assignments (plus 56 HEX7..0 pins in de2_115.qsf)",
              ["Signal", "Pin", "I/O Std", "Signal", "Pin", "I/O Std"],
              pin_rows, font_size=7.8, mono_cols={0, 1, 3, 4})


def main():
    doc = setup_document()
    build_cover_and_frontmatter(doc)
    build_overview(doc)
    build_part_a(doc)
    build_part_b(doc)
    build_part_c(doc)
    build_refs_and_appendices(doc)
    doc.save(OUT_DOCX)
    print(f"Generated {OUT_DOCX} ({os.path.getsize(OUT_DOCX):,} bytes) with {fig_counter} figures and {tbl_counter} tables.")


if __name__ == "__main__":
    main()
