"""
Convert DISTRIBUTOR_RISK_POLICY.md and DISTRIBUTOR_RISK_REGISTER.md to .docx
"""

import re
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

# ── helpers ──────────────────────────────────────────────────────────────────

BRAND_DARK  = RGBColor(0x1A, 0x3A, 0x5C)   # navy
BRAND_MID   = RGBColor(0x21, 0x6B, 0xAE)   # blue
BRAND_LIGHT = RGBColor(0xE8, 0xF2, 0xFA)   # pale blue fill
GRAY_TEXT   = RGBColor(0x55, 0x55, 0x55)

def set_cell_bg(cell, hex_color: str):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)

def set_cell_border(cell):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for side in ('top', 'left', 'bottom', 'right'):
        border = OxmlElement(f'w:{side}')
        border.set(qn('w:val'), 'single')
        border.set(qn('w:sz'), '4')
        border.set(qn('w:space'), '0')
        border.set(qn('w:color'), 'CCCCCC')
        tcBorders.append(border)
    tcPr.append(tcBorders)

def add_page_break(doc):
    doc.add_page_break()

def style_heading(para, level: int):
    run = para.runs[0] if para.runs else para.add_run(para.text)
    if level == 1:
        run.font.size  = Pt(20)
        run.font.color.rgb = BRAND_DARK
        run.font.bold  = True
    elif level == 2:
        run.font.size  = Pt(14)
        run.font.color.rgb = BRAND_MID
        run.font.bold  = True
    elif level == 3:
        run.font.size  = Pt(12)
        run.font.color.rgb = BRAND_DARK
        run.font.bold  = True
    else:
        run.font.size  = Pt(11)
        run.font.color.rgb = BRAND_DARK
        run.font.bold  = True
    para.paragraph_format.space_before = Pt(10 if level <= 2 else 6)
    para.paragraph_format.space_after  = Pt(4)

def add_cover_page(doc, title: str, subtitle: str, meta: dict):
    """Add a styled cover page."""
    # Title block
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(title)
    run.font.size  = Pt(28)
    run.font.color.rgb = BRAND_DARK
    run.font.bold  = True
    p.paragraph_format.space_before = Pt(80)
    p.paragraph_format.space_after  = Pt(8)

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run2 = p2.add_run(subtitle)
    run2.font.size  = Pt(14)
    run2.font.color.rgb = BRAND_MID
    p2.paragraph_format.space_after = Pt(40)

    # Horizontal rule
    hr = doc.add_paragraph()
    hr.paragraph_format.space_after = Pt(20)
    hr_run = hr.add_run('─' * 60)
    hr_run.font.color.rgb = BRAND_MID

    # Meta table
    tbl = doc.add_table(rows=0, cols=2)
    tbl.style = 'Table Grid'
    for k, v in meta.items():
        row = tbl.add_row()
        row.cells[0].text = k
        row.cells[1].text = v
        set_cell_bg(row.cells[0], 'E8F2FA')
        for cell in row.cells:
            set_cell_border(cell)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after  = Pt(3)
            if cell == row.cells[0]:
                p.runs[0].font.bold = True
                p.runs[0].font.color.rgb = BRAND_DARK

    doc.add_page_break()


def parse_inline(text: str):
    """Return list of (text, bold, italic) tuples from inline markdown."""
    parts = []
    # handle **bold** and *italic*
    pattern = re.compile(r'(\*\*(.+?)\*\*|\*(.+?)\*|`(.+?)`)')
    last = 0
    for m in pattern.finditer(text):
        if m.start() > last:
            parts.append((text[last:m.start()], False, False))
        raw = m.group(0)
        if raw.startswith('**'):
            parts.append((m.group(2), True, False))
        elif raw.startswith('*'):
            parts.append((m.group(3), False, True))
        else:
            parts.append((m.group(4), True, False))  # code as bold
        last = m.end()
    if last < len(text):
        parts.append((text[last:], False, False))
    return parts

def add_inline_para(doc, text: str, style='Normal', indent=0):
    p = doc.add_paragraph(style=style)
    if indent:
        p.paragraph_format.left_indent = Inches(indent)
    for seg, bold, italic in parse_inline(text.strip()):
        run = p.add_run(seg)
        run.bold   = bold
        run.italic = italic
        run.font.size = Pt(10)
    p.paragraph_format.space_after = Pt(3)
    return p


def md_to_docx(md_path: str, docx_path: str, doc_title: str,
               doc_subtitle: str, meta: dict):
    doc = Document()

    # Page margins
    for section in doc.sections:
        section.top_margin    = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin   = Cm(2.5)
        section.right_margin  = Cm(2.5)

    # Default style
    style = doc.styles['Normal']
    style.font.name = 'Calibri'
    style.font.size = Pt(10)

    add_cover_page(doc, doc_title, doc_subtitle, meta)

    with open(md_path, encoding='utf-8') as f:
        lines = f.readlines()

    in_table   = False
    table_rows = []
    in_bullet  = False

    def flush_table():
        nonlocal in_table, table_rows
        if not table_rows:
            in_table = False
            table_rows = []
            return
        # Filter separator rows
        data = [r for r in table_rows if not re.match(r'^\s*\|[-| :]+\|\s*$', r)]
        if not data:
            in_table = False
            table_rows = []
            return

        parsed = []
        for row in data:
            cells = [c.strip() for c in row.strip().strip('|').split('|')]
            parsed.append(cells)

        max_cols = max(len(r) for r in parsed)
        tbl = doc.add_table(rows=0, cols=max_cols)
        tbl.style = 'Table Grid'

        for ri, row in enumerate(parsed):
            tr = tbl.add_row()
            is_header = (ri == 0)
            for ci, cell_text in enumerate(row):
                if ci >= max_cols:
                    break
                cell = tr.cells[ci]
                set_cell_border(cell)
                if is_header:
                    set_cell_bg(cell, '1A3A5C')
                elif ri % 2 == 0:
                    set_cell_bg(cell, 'F5F9FC')

                cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
                p = cell.paragraphs[0]
                p.paragraph_format.space_before = Pt(3)
                p.paragraph_format.space_after  = Pt(3)

                # Strip markdown bold from cell
                clean = re.sub(r'\*\*(.+?)\*\*', r'\1', cell_text)
                run = p.add_run(clean)
                run.font.size = Pt(8.5)
                if is_header:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                else:
                    run.font.color.rgb = RGBColor(0x22, 0x22, 0x22)

        doc.add_paragraph().paragraph_format.space_after = Pt(6)
        in_table   = False
        table_rows = []

    i = 0
    while i < len(lines):
        raw = lines[i].rstrip('\n')
        stripped = raw.strip()

        # Table row
        if stripped.startswith('|'):
            if not in_table:
                in_table = True
                table_rows = []
            table_rows.append(stripped)
            i += 1
            continue
        elif in_table:
            flush_table()

        # Blank line
        if not stripped:
            i += 1
            continue

        # HR
        if re.match(r'^---+$', stripped):
            i += 1
            continue

        # Headings
        m = re.match(r'^(#{1,4})\s+(.*)', stripped)
        if m:
            level = len(m.group(1))
            text  = m.group(2)
            # Strip anchor links
            text = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', text)
            p = doc.add_paragraph()
            run = p.add_run(text)
            style_heading(p, level)
            i += 1
            continue

        # Bullet
        m = re.match(r'^(\s*)[-*]\s+(.*)', raw)
        if m:
            indent_level = len(m.group(1)) // 2
            content = m.group(2)
            p = doc.add_paragraph(style='List Bullet')
            p.paragraph_format.left_indent  = Inches(0.25 + indent_level * 0.25)
            p.paragraph_format.space_after  = Pt(2)
            for seg, bold, italic in parse_inline(content):
                run = p.add_run(seg)
                run.bold   = bold
                run.italic = italic
                run.font.size = Pt(10)
            i += 1
            continue

        # Numbered list
        m = re.match(r'^\d+\.\s+(.*)', stripped)
        if m:
            content = m.group(1)
            p = doc.add_paragraph(style='List Number')
            p.paragraph_format.space_after = Pt(2)
            for seg, bold, italic in parse_inline(content):
                run = p.add_run(seg)
                run.bold   = bold
                run.italic = italic
                run.font.size = Pt(10)
            i += 1
            continue

        # Bold-only line (acts like a sub-header)
        if re.match(r'^\*\*[^*]+\*\*$', stripped):
            text = stripped.strip('*')
            p = doc.add_paragraph()
            run = p.add_run(text)
            run.font.bold = True
            run.font.size = Pt(11)
            run.font.color.rgb = BRAND_DARK
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after  = Pt(2)
            i += 1
            continue

        # Normal paragraph
        add_inline_para(doc, stripped)
        i += 1

    if in_table:
        flush_table()

    doc.save(docx_path)
    print(f"Saved: {docx_path}")


# ── Run conversions ───────────────────────────────────────────────────────────

POLICY_META = {
    'Document ID':       'DRP-001',
    'Version':           '2.1',
    'Effective Date':    '2026-03-13',
    'Policy Owner':      'Chief Risk Officer',
    'Classification':    'Internal — Restricted',
    'Next Review Date':  '2027-03-13',
}

REGISTER_META = {
    'Document ID':       'DRR-001',
    'Version':           '2.1',
    'Effective Date':    '2026-03-13',
    'Policy Owner':      'Chief Risk Officer',
    'Parent Policy':     'Distributor Risk Policy (DRP-001)',
    'Classification':    'Internal — Restricted',
    'Next Review Date':  '2027-03-13',
}

md_to_docx(
    '/home/user/Claude-Agents/DISTRIBUTOR_RISK_POLICY.md',
    '/home/user/Claude-Agents/DISTRIBUTOR_RISK_POLICY.docx',
    'Distributor Risk Policy',
    'Retail Finance, Payments & Auto Lending Programs',
    POLICY_META,
)

md_to_docx(
    '/home/user/Claude-Agents/DISTRIBUTOR_RISK_REGISTER.md',
    '/home/user/Claude-Agents/DISTRIBUTOR_RISK_REGISTER.docx',
    'Distributor Risk Register',
    'Enterprise Risk Register — DRR-001',
    REGISTER_META,
)
