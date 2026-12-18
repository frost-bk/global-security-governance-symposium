# -*- coding: utf-8 -*-
"""会议逐字稿 Word 生成器（与既有体例一致：宋体 + Times New Roman，先中文后英文）。"""
import copy
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x1F, 0x38, 0x64)
GRAY = RGBColor(0x59, 0x5F, 0x69)
LIGHT = RGBColor(0x8B, 0x91, 0x99)

PPR_ORDER = ['pStyle', 'keepNext', 'keepLines', 'pageBreakBefore', 'framePr', 'widowControl',
             'numPr', 'suppressLineNumbers', 'pBdr', 'shd', 'tabs', 'suppressAutoHyphens', 'kinsoku',
             'wordWrap', 'overflowPunct', 'topLinePunct', 'autoSpaceDE', 'autoSpaceDN', 'bidi',
             'adjustRightInd', 'snapToGrid', 'spacing', 'ind', 'contextualSpacing', 'mirrorIndents',
             'suppressOverlap', 'jc', 'textDirection', 'textAlignment', 'textboxTightWrap',
             'outlineLvl', 'divId', 'cnfStyle', 'rPr', 'sectPr', 'pPrChange']
TCPR_ORDER = ['cnfStyle', 'tcW', 'gridSpan', 'hMerge', 'vMerge', 'tcBorders', 'shd', 'noWrap',
              'tcMar', 'textDirection', 'tcFitText', 'vAlign', 'hideMark']
TBLPR_ORDER = ['tblStyle', 'tblpPr', 'tblOverlap', 'bidiVisual', 'tblStyleRowBandSize',
               'tblStyleColBandSize', 'tblW', 'jc', 'tblCellSpacing', 'tblInd', 'tblBorders',
               'shd', 'tblLayout', 'tblCellMar', 'tblLook']


def _insert_ordered(parent, el, order):
    tag = el.tag.split('}')[1]
    idx = order.index(tag)
    for child in parent:
        ctag = child.tag.split('}')[1]
        if ctag in order and order.index(ctag) > idx:
            child.addprevious(el)
            return el
    parent.append(el)
    return el


def set_run(run, size, bold=False, italic=False, color=None, cn_font='宋体', en_font='Times New Roman'):
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color is not None:
        run.font.color.rgb = color
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.insert(0, rFonts)
    rFonts.set(qn('w:ascii'), en_font)
    rFonts.set(qn('w:hAnsi'), en_font)
    rFonts.set(qn('w:cs'), en_font)
    rFonts.set(qn('w:eastAsia'), cn_font)
    return run


def para(container, text='', size=12, bold=False, italic=False, color=None, align='left',
         first_indent=None, space_before=0, space_after=0, line=1.5, keep_next=False):
    p = container.add_paragraph()
    pf = p.paragraph_format
    pf.alignment = {'left': WD_ALIGN_PARAGRAPH.LEFT, 'center': WD_ALIGN_PARAGRAPH.CENTER,
                    'justify': WD_ALIGN_PARAGRAPH.JUSTIFY, 'right': WD_ALIGN_PARAGRAPH.RIGHT}[align]
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = line
    if first_indent:
        pf.first_line_indent = Pt(first_indent)
    if keep_next:
        pf.keep_with_next = True
    if text:
        set_run(p.add_run(text), size, bold, italic, color)
    return p


def add_border(p, edge='bottom', sz=6, color='BFBFBF', space=2):
    pPr = p._p.get_or_add_pPr()
    pBdr = pPr.find(qn('w:pBdr'))
    if pBdr is None:
        pBdr = OxmlElement('w:pBdr')
        _insert_ordered(pPr, pBdr, PPR_ORDER)
    el = OxmlElement('w:' + edge)
    el.set(qn('w:val'), 'single')
    el.set(qn('w:sz'), str(sz))
    el.set(qn('w:space'), str(space))
    el.set(qn('w:color'), color)
    pBdr.append(el)


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hexcolor)
    _insert_ordered(tcPr, shd, TCPR_ORDER)


def table_borders(table, color='DCE1E8', sz=4):
    tblPr = table._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        el = OxmlElement('w:' + edge)
        el.set(qn('w:val'), 'single')
        el.set(qn('w:sz'), str(sz))
        el.set(qn('w:space'), '0')
        el.set(qn('w:color'), color)
        borders.append(el)
    _insert_ordered(tblPr, borders, TBLPR_ORDER)


def cell_margins(table, top=60, bottom=60, left=100, right=100):
    tblPr = table._tbl.tblPr
    mar = OxmlElement('w:tblCellMar')
    for k, v in (('top', top), ('left', left), ('bottom', bottom), ('right', right)):
        el = OxmlElement('w:' + k)
        el.set(qn('w:w'), str(v))
        el.set(qn('w:type'), 'dxa')
        mar.append(el)
    _insert_ordered(tblPr, mar, TBLPR_ORDER)


def row_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement('w:cantSplit')
    trPr.append(el)


def page_field(paragraph, size=9):
    run = paragraph.add_run()
    set_run(run, size, color=LIGHT)
    fld = OxmlElement('w:fldSimple')
    fld.set(qn('w:instr'), ' PAGE ')
    r = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    sz = OxmlElement('w:sz'); sz.set(qn('w:val'), str(size * 2)); rPr.append(sz)
    r.append(rPr)
    t = OxmlElement('w:t'); t.text = '1'; r.append(t)
    fld.append(r)
    run._element.addnext(fld)


def setup_document(header_text):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.3)
    sec.bottom_margin = Cm(2.2)
    sec.left_margin = Cm(2.5)
    sec.right_margin = Cm(2.5)
    sec.header_distance = Cm(1.3)
    sec.footer_distance = Cm(1.4)
    sec.different_first_page_header_footer = True

    normal = doc.styles['Normal']
    normal.font.name = 'Times New Roman'
    normal.font.size = Pt(12)
    normal.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(0)

    h = sec.header.paragraphs[0]
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_run(h.add_run(header_text), 8.5, color=LIGHT)
    add_border(h, 'bottom', 4, 'D9D9D9')

    f = sec.footer.paragraphs[0]
    f.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = f.add_run('— ')
    set_run(r, 9, color=LIGHT)
    page_field(f, 9)
    r2 = f.add_run(' —')
    set_run(r2, 9, color=LIGHT)
    return doc


def meta_table(container, rows, widths=(3.5, 12.5)):
    t = container.add_table(rows=len(rows), cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    table_borders(t)
    cell_margins(t)
    for i, (kc, ke, vc, ve) in enumerate(rows):
        row = t.rows[i]
        row_cant_split(row)
        c0, c1 = row.cells
        c0.width = Cm(widths[0])
        c1.width = Cm(widths[1])
        shade(c0, 'F2F4F7')
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_before = Pt(0)
        p0.paragraph_format.space_after = Pt(0)
        p0.paragraph_format.line_spacing = 1.2
        set_run(p0.add_run(kc), 9, True, color=NAVY)
        if ke:
            p0b = c0.add_paragraph()
            p0b.paragraph_format.space_before = Pt(1)
            p0b.paragraph_format.space_after = Pt(0)
            p0b.paragraph_format.line_spacing = 1.0
            set_run(p0b.add_run(ke), 7.5, color=LIGHT)

        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_before = Pt(0)
        p1.paragraph_format.space_after = Pt(0)
        p1.paragraph_format.line_spacing = 1.35
        set_run(p1.add_run(vc), 9.5, color=RGBColor(0x39, 0x41, 0x4C))
        if ve:
            p1b = c1.add_paragraph()
            p1b.paragraph_format.space_before = Pt(2)
            p1b.paragraph_format.space_after = Pt(0)
            p1b.paragraph_format.line_spacing = 1.3
            set_run(p1b.add_run(ve), 8.5, color=LIGHT)
    return t


def chapter_heading(doc, cn, en, page_break=True):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.page_break_before = page_break
    pf.space_before = Pt(0)
    pf.space_after = Pt(14)
    pf.line_spacing = 1.2
    set_run(p.add_run(cn), 16, True, color=NAVY)
    if en:
        set_run(p.add_run('　' + en), 13, False, color=NAVY)
    add_border(p, 'bottom', 6, '1F3864', 6)
    return p


def speaker_heading(doc, cn, en, topic_en):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(22)
    pf.space_after = Pt(2)
    pf.line_spacing = 1.3
    pf.keep_with_next = True
    set_run(p.add_run(cn), 13.5, True, color=RGBColor(0x16, 0x1C, 0x26))
    if en:
        set_run(p.add_run('　' + en), 12, False, color=GRAY)
    if topic_en:
        p2 = doc.add_paragraph()
        pf2 = p2.paragraph_format
        pf2.space_before = Pt(0)
        pf2.space_after = Pt(6)
        pf2.line_spacing = 1.25
        pf2.keep_with_next = True
        set_run(p2.add_run(topic_en), 10.5, False, True, LIGHT)
    return p


def block_label(doc, cn, en):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(16)
    pf.space_after = Pt(8)
    pf.keep_with_next = True
    set_run(p.add_run(cn), 10.5, True, color=NAVY)
    set_run(p.add_run('　/　' + en), 9.5, False, color=LIGHT)
    add_border(p, 'bottom', 4, 'BFBFBF', 4)
    return p


def body_paragraph(doc, lead, text, lang='cn'):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if lang == 'cn':
        pf.first_line_indent = Pt(24)
        pf.line_spacing = 1.5
        pf.space_after = Pt(6)
        size = 12
    else:
        pf.first_line_indent = Pt(0)
        pf.line_spacing = 1.4
        pf.space_after = Pt(8)
        size = 11
    if lead:
        ltxt = lead if lang == 'cn' else lead + ' '
        set_run(p.add_run(ltxt), size, True, color=NAVY if lang == 'cn' else None)
    set_run(p.add_run(text), size)
    return p
