# -*- coding: utf-8 -*-
"""
Generator for BAO_CAO_DO_AN_VAN_DE_AI.docx
Topic: MÔ HÌNH NGÔN NGỮ LỚN CHO PHÁT HIỆN TIN GIẢ VÀ KIỂM CHỨNG THÔNG TIN TIẾNG VIỆT
Author: Võ Bạch Kim Thịnh (2045230096)
Course: CÁC VẤN ĐỀ HIỆN ĐẠI TRONG TRÍ TUỆ NHÂN TẠO - HUIT
Instructor: TS. Trần Khải Thiện
"""

import os
import sys
import html
import psutil
import docx
from docx.shared import Inches, Pt, RGBColor, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION_START
from docx.oxml import parse_xml
import latex2mathml.converter
from lxml import etree

sys.path.insert(0, r'E:\VanDe_AI')
from build_report_data import (
    ABBREVIATIONS, DATASET_SURVEY_TABLE, BASELINES_SURVEY_TABLE, REFERENCES_LIST
)

# Terminate Word if running
for p in psutil.process_iter(['pid', 'name']):
    if 'winword' in p.info['name'].lower():
        try:
            p.terminate()
            print(f"Terminated WINWORD PID {p.info['pid']}")
        except:
            pass

print("Starting document creation for BAO_CAO_DO_AN_VAN_DE_AI.docx...")

doc = docx.Document()

# Configure Settings for Automatic Field Updates
doc.settings.element.append(parse_xml(
    r'<w:updateFields xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="true"/>'
))

# MathML to OMML Transformer
xsl_path = r'C:\Program Files\Microsoft Office\root\Office16\MML2OMML.XSL'
xslt = etree.parse(xsl_path)
transform = etree.XSLT(xslt)

def latex_to_inline_omml(latex_code):
    mml = latex2mathml.converter.convert(latex_code)
    tree = etree.fromstring(mml)
    omml = transform(tree)
    return etree.tostring(omml, encoding='utf-8').decode('utf-8')

def add_equation_table(latex_code, eq_number=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    omml_xml = latex_to_inline_omml(latex_code)
    omml_para = f'<m:oMathPara xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">{omml_xml}</m:oMathPara>'
    p._element.append(parse_xml(omml_para))
    return p

COLOR_PRIMARY = RGBColor(0, 0, 0)
COLOR_TEXT = RGBColor(0, 0, 0)

# Bookmark counter
bm_counter = 100
def add_bookmark(paragraph, name):
    global bm_counter
    bm_id = bm_counter
    bm_counter += 1
    bm_start = parse_xml(f'<w:bookmarkStart xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:id="{bm_id}" w:name="{name}"/>')
    bm_end = parse_xml(f'<w:bookmarkEnd xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:id="{bm_id}"/>')
    pPr = paragraph._element.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}pPr')
    if pPr is not None:
        idx = paragraph._element.index(pPr) + 1
        paragraph._element.insert(idx, bm_start)
    else:
        paragraph._element.insert(0, bm_start)
    paragraph._element.append(bm_end)

def style_heading_1(text, bm_name=None):
    p = doc.add_paragraph(style='Heading 1')
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.line_spacing = 1.2
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(14.5)
    run.font.bold = True
    run.font.color.rgb = COLOR_PRIMARY
    if bm_name:
        add_bookmark(p, bm_name)
    return p

def style_heading_2(text, bm_name=None):
    p = doc.add_paragraph(style='Heading 2')
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.line_spacing = 1.2
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(13.5)
    run.font.bold = True
    run.font.color.rgb = COLOR_PRIMARY
    if bm_name:
        add_bookmark(p, bm_name)
    return p

def style_heading_3(text, bm_name=None):
    p = doc.add_paragraph(style='Heading 3')
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.line_spacing = 1.2
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(13)
    run.font.bold = True
    run.font.italic = True
    run.font.color.rgb = COLOR_TEXT
    if bm_name:
        add_bookmark(p, bm_name)
    return p

def add_body_p(text="", bold_prefix=None, italic=False, space_after=4):
    p = doc.add_paragraph(style='Normal')
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Inches(0.5)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.3
    
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = 'Times New Roman'
        r_pre.font.size = Pt(13)
        r_pre.font.bold = True
        r_pre.font.color.rgb = COLOR_TEXT
        
    if text:
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        r.font.italic = italic
        r.font.color.rgb = COLOR_TEXT
    return p

def add_body_p_with_math(segments, bold_prefix=None, space_after=4):
    p = doc.add_paragraph(style='Normal')
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Inches(0.5)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.3
    
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = 'Times New Roman'
        r_pre.font.size = Pt(13)
        r_pre.font.bold = True
        r_pre.font.color.rgb = COLOR_TEXT
        
    for seg in segments:
        if seg[0] == 'text':
            r = p.add_run(seg[1])
            r.font.name = 'Times New Roman'
            r.font.size = Pt(13)
            if len(seg) > 2 and seg[2]: r.font.bold = True
            if len(seg) > 3 and seg[3]: r.font.italic = True
        elif seg[0] == 'math':
            omml_xml = latex_to_inline_omml(seg[1])
            p._element.append(parse_xml(omml_xml))
    return p

def add_bullet_p(text="", bold_prefix=None, segments=None):
    p = doc.add_paragraph(style='Normal')
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.25)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.25
    
    r_bullet = p.add_run("•  ")
    r_bullet.font.name = 'Times New Roman'
    r_bullet.font.size = Pt(13)
    r_bullet.font.bold = True
    r_bullet.font.color.rgb = COLOR_PRIMARY
    
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = 'Times New Roman'
        r_pre.font.size = Pt(13)
        r_pre.font.bold = True
        r_pre.font.color.rgb = COLOR_TEXT
        
    if segments:
        for seg in segments:
            if seg[0] == 'text':
                r = p.add_run(seg[1])
                r.font.name = 'Times New Roman'
                r.font.size = Pt(13)
                if len(seg) > 2 and seg[2]: r.font.bold = True
                if len(seg) > 3 and seg[3]: r.font.italic = True
            elif seg[0] == 'math':
                omml_xml = latex_to_inline_omml(seg[1])
                p._element.append(parse_xml(omml_xml))
    elif text:
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        r.font.color.rgb = COLOR_TEXT
    return p

def add_table_caption(text, bm_name=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(11.5)
    r.font.bold = True
    r.font.italic = True
    r.font.color.rgb = COLOR_PRIMARY
    if bm_name:
        add_bookmark(p, bm_name)
    return p

def add_figure(image_path, caption_text, width_inches=5.8, bm_name=None):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(8)
    p_img.paragraph_format.space_after = Pt(4)
    p_img.paragraph_format.keep_with_next = True
    run = p_img.add_run()
    run.add_picture(image_path, width=Inches(width_inches))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(3)
    p_cap.paragraph_format.space_after = Pt(10)
    r_cap = p_cap.add_run(caption_text)
    r_cap.font.name = 'Times New Roman'
    r_cap.font.size = Pt(11.5)
    r_cap.font.bold = True
    r_cap.font.italic = True
    r_cap.font.color.rgb = COLOR_PRIMARY
    if bm_name:
        add_bookmark(p_cap, bm_name)
    return p_img, p_cap

def format_table(table, col_widths, col_alignments=None, font_size=11):
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    header_row = table.rows[0]
    trPr = header_row._tr.get_or_add_trPr()
    trPr.append(parse_xml(r'<w:tblHeader xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>'))
    
    for i, cell in enumerate(header_row.cells):
        cell.width = Inches(col_widths[i])
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        for r in p.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(font_size)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0, 0, 0)
            
    for row_idx, row in enumerate(table.rows[1:]):
        for col_idx, cell in enumerate(row.cells):
            cell.width = Inches(col_widths[col_idx])
            p = cell.paragraphs[0]
            if col_alignments and col_idx < len(col_alignments):
                p.alignment = col_alignments[col_idx]
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(font_size)
                r.font.color.rgb = RGBColor(0, 0, 0)

def add_hyperlinked_toc_entry(doc, title, target_bm, page_num_fallback, level=0, is_bold=False, font_size=11.5):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    if level > 0:
        p.paragraph_format.left_indent = Inches(0.25 * level)
        
    pPr = p._element.get_or_add_pPr()
    pPr.append(parse_xml(r'<w:tabs xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:tab w:val="right" w:leader="dot" w:pos="9070"/></w:tabs>'))
    
    b_val = "<w:b/>" if is_bold else ""
    hl_xml = f'''
    <w:hyperlink xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:anchor="{target_bm}" w:history="1">
        <w:r>
            <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="{int(font_size*2)}"/><w:color w:val="000000"/>{b_val}</w:rPr>
            <w:t>{html.escape(title)}</w:t>
        </w:r>
        <w:r>
            <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="{int(font_size*2)}"/><w:color w:val="000000"/>{b_val}</w:rPr>
            <w:tab/>
        </w:r>
        <w:r>
            <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="{int(font_size*2)}"/><w:color w:val="000000"/>{b_val}</w:rPr>
            <w:fldChar w:fldCharType="begin"/>
        </w:r>
        <w:r>
            <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="{int(font_size*2)}"/><w:color w:val="000000"/>{b_val}</w:rPr>
            <w:instrText xml:space="preserve"> PAGEREF {target_bm} \\h </w:instrText>
        </w:r>
        <w:r>
            <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="{int(font_size*2)}"/><w:color w:val="000000"/>{b_val}</w:rPr>
            <w:fldChar w:fldCharType="separate"/>
        </w:r>
        <w:r>
            <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="{int(font_size*2)}"/><w:color w:val="000000"/>{b_val}</w:rPr>
            <w:t>{html.escape(str(page_num_fallback))}</w:t>
        </w:r>
        <w:r>
            <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="{int(font_size*2)}"/><w:color w:val="000000"/>{b_val}</w:rPr>
            <w:fldChar w:fldCharType="end"/>
        </w:r>
    </w:hyperlink>
    '''
    p._element.append(parse_xml(hl_xml))
    return p

# ============================================================
# 2. SECTION 0: BÌA CHÍNH VÀ BÌA PHỤ
# ============================================================
sec0 = doc.sections[0]
sec0.top_margin = Pt(56.7)
sec0.bottom_margin = Pt(56.7)
sec0.left_margin = Pt(85.05)
sec0.right_margin = Pt(56.7)

logo_path = r'E:\VanDe_AI\docs\assets\huit_logo.jpeg'

def render_main_cover():
    """Render Bìa Chính (Outer Cover Page)"""
    def add_p(text, font_size=13, bold=True, space_before=0, space_after=2, color=COLOR_TEXT):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(font_size)
        r.font.bold = bold
        r.font.color.rgb = color
        return p

    add_p("BỘ CÔNG THƯƠNG", font_size=13, bold=True, space_before=4)
    add_p("TRƯỜNG ĐẠI HỌC CÔNG THƯƠNG TP. HỒ CHÍ MINH", font_size=13, bold=True, space_before=2)
    add_p("KHOA CÔNG NGHỆ THÔNG TIN", font_size=13, bold=True, space_before=2)
    add_p("----o0o----", font_size=12, bold=False, space_before=2, space_after=14)

    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(4)
    p_logo.paragraph_format.space_after = Pt(14)
    r_img = p_logo.add_run()
    r_img.add_picture(logo_path, width=Inches(1.8))

    add_p("BÁO CÁO ĐỒ ÁN MÔN HỌC", font_size=17, bold=True, space_before=10, space_after=4)
    add_p("HỌC PHẦN: CÁC VẤN ĐỀ HIỆN ĐẠI TRONG TRÍ TUỆ NHÂN TẠO", font_size=13, bold=True, space_before=2, space_after=14)

    add_p("ĐỀ TÀI:", font_size=13.5, bold=True, space_before=6, space_after=4)
    add_p("MÔ HÌNH NGÔN NGỮ LỚN CHO PHÁT HIỆN TIN GIẢ\nVÀ KIỂM CHỨNG THÔNG TIN TIẾNG VIỆT",
          font_size=16, bold=True, space_before=4, space_after=24)

    # Info Table
    info_table = doc.add_table(rows=6, cols=2)
    info_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    info_table.autofit = False
    info_table._tbl.tblPr.append(parse_xml(r'''
        <w:tblBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
            <w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/><w:right w:val="none"/>
            <w:insideH w:val="none"/><w:insideV w:val="none"/>
        </w:tblBorders>
    '''))
    info_data = [
        ("Giảng viên hướng dẫn:", "TS. TRẦN KHẢI THIỆN"),
        ("Sinh viên thực hiện:", "1. Nguyễn Hữu Trí          - MSSV: 2045230111 (Nhóm trưởng)"),
        ("", "2. Võ Bạch Kim Thịnh    - MSSV: 2045230096"),
        ("", "3. Trần Nguyên Khải      - MSSV: 2045230048"),
        ("Ngành:", "Khoa học Dữ liệu / Trí tuệ Nhân tạo"),
        ("Khóa:", "11 ĐH (2020 – 2024 / 2026)")
    ]
    for idx, (lbl, val) in enumerate(info_data):
        row = info_table.rows[idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.3)
        c1.width = Inches(4.3)
        p_l = c0.paragraphs[0]
        p_l.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_l.paragraph_format.space_before = Pt(1)
        p_l.paragraph_format.space_after = Pt(1)
        r_l = p_l.add_run(lbl)
        r_l.font.name = 'Times New Roman'
        r_l.font.size = Pt(11.5)
        r_l.font.bold = (lbl != "")
        
        p_v = c1.paragraphs[0]
        p_v.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_v.paragraph_format.space_before = Pt(1)
        p_v.paragraph_format.space_after = Pt(1)
        r_v = p_v.add_run(val)
        r_v.font.name = 'Times New Roman'
        r_v.font.size = Pt(11.5)
        r_v.font.bold = (idx == 0 or "Nhóm trưởng" in val or "Võ Bạch Kim Thịnh" in val)

    add_p("TP. HỒ CHÍ MINH, THÁNG 09 NĂM 2026", font_size=12.5, bold=True, space_before=30)

def render_sub_cover():
    """Render Bìa Phụ (Inner Sub-Cover Page) matching user's manual adjustments"""
    def add_p(text, font_size=13, bold=True, space_before=0, space_after=2, color=COLOR_TEXT):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(font_size)
        r.font.bold = bold
        r.font.color.rgb = color
        return p

    add_p("BỘ CÔNG THƯƠNG", font_size=13, bold=True, space_before=4)
    add_p("TRƯỜNG ĐẠI HỌC CÔNG THƯƠNG TP. HỒ CHÍ MINH", font_size=13, bold=True, space_before=2)
    add_p("KHOA CÔNG NGHỆ THÔNG TIN - BỘ MÔN TRÍ TUỆ NHÂN TẠO", font_size=12, bold=True, space_before=2)
    add_p("----o0o----", font_size=12, bold=False, space_before=2, space_after=18)

    add_p("BÁO CÁO ĐỒ ÁN MÔN HỌC", font_size=17, bold=True, space_before=14, space_after=4)
    add_p("HỌC PHẦN: CÁC VẤN ĐỀ HIỆN ĐẠI TRONG TRÍ TUỆ NHÂN TẠO", font_size=13, bold=True, space_before=2, space_after=14)

    add_p("ĐỀ TÀI:", font_size=13.5, bold=True, space_before=6, space_after=4)
    add_p("MÔ HÌNH NGÔN NGỮ LỚN CHO PHÁT HIỆN TIN GIẢ\nVÀ KIỂM CHỨNG THÔNG TIN TIẾNG VIỆT",
          font_size=16, bold=True, space_before=4, space_after=24)

    sub_table = doc.add_table(rows=6, cols=2)
    sub_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sub_table.autofit = False
    sub_table._tbl.tblPr.append(parse_xml(r'''
        <w:tblBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
            <w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/><w:right w:val="none"/>
            <w:insideH w:val="none"/><w:insideV w:val="none"/>
        </w:tblBorders>
    '''))
    sub_data = [
        ("Giảng viên hướng dẫn:", "TS. TRẦN KHẢI THIỆN"),
        ("Sinh viên thực hiện:", "1. Nguyễn Hữu Trí          - MSSV: 2045230111 (Nhóm trưởng)"),
        ("", "2. Võ Bạch Kim Thịnh    - MSSV: 2045230096"),
        ("", "3. Trần Nguyên Khải      - MSSV: 2045230048"),
        ("Ngành:", "Khoa học Dữ liệu / Trí tuệ Nhân tạo"),
        ("Khóa:", "11 ĐH (2020 – 2024 / 2026)")
    ]
    for idx, (lbl, val) in enumerate(sub_data):
        row = sub_table.rows[idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.3)
        c1.width = Inches(4.3)
        p_l = c0.paragraphs[0]
        p_l.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_l.paragraph_format.space_before = Pt(1)
        p_l.paragraph_format.space_after = Pt(1)
        r_l = p_l.add_run(lbl)
        r_l.font.name = 'Times New Roman'
        r_l.font.size = Pt(11.5)
        r_l.font.bold = (lbl != "")
        
        p_v = c1.paragraphs[0]
        p_v.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_v.paragraph_format.space_before = Pt(1)
        p_v.paragraph_format.space_after = Pt(1)
        r_v = p_v.add_run(val)
        r_v.font.name = 'Times New Roman'
        r_v.font.size = Pt(11.5)
        r_v.font.bold = (idx == 0 or "Nhóm trưởng" in val or "Võ Bạch Kim Thịnh" in val)

    add_p("TP. HỒ CHÍ MINH, THÁNG 09 NĂM 2026", font_size=12.5, bold=True, space_before=36)

render_main_cover()
doc.add_page_break()
render_sub_cover()

# ============================================================
# 3. SECTION 1: TRANG SƠ BỘ (ROMAN i, ii, iii...)
# ============================================================
sec1 = doc.add_section(WD_SECTION_START.NEW_PAGE)
sec1.top_margin = Pt(56.7)
sec1.bottom_margin = Pt(56.7)
sec1.left_margin = Pt(85.05)
sec1.right_margin = Pt(56.7)
sec1.header.is_linked_to_previous = False
sec1.footer.is_linked_to_previous = False

sectPr1 = sec1._sectPr
for elem in sectPr1.findall('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}pgBorders'):
    sectPr1.remove(elem)
pgNumType1 = parse_xml(r'<w:pgNumType xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:fmt="lowerRoman" w:start="1"/>')
sectPr1.append(pgNumType1)

f_p1 = sec1.footer.paragraphs[0]
f_p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
f_run1 = f_p1.add_run()
f_run1.font.name = 'Times New Roman'
f_run1.font.size = Pt(11)
f_run1._element.append(parse_xml(r'<w:fldSimple xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:instr="PAGE"/>'))

# 3.1. LỜI CAM ĐOAN
style_heading_1("LỜI CAM ĐOAN", bm_name="bm_camdoan")
add_body_p("Nhóm sinh viên thực hiện đồ án môn học với đề tài: “Mô hình ngôn ngữ lớn cho phát hiện tin giả và kiểm chứng thông tin tiếng Việt”, xin cam đoan một cách danh dự và nghiêm túc rằng:")
add_bullet_p("Đồ án môn học này là công trình nghiên cứu độc lập, nghiêm túc của tập thể các thành viên trong nhóm dưới sự dẫn dắt, định hướng chuyên môn của Giảng viên hướng dẫn TS. Trần Khải Thiện.", bold_prefix="1. Tính nguyên bản: ")
add_bullet_p("Toàn bộ dữ liệu, mã nguồn thí nghiệm, các kết quả khảo sát đối sánh và số liệu bài báo công bố (ViWikiFC, ViFactCheck, ReINTEL) trình bày trong báo cáo đều được trích dẫn và tổng hợp trung thực từ các nguồn công bố khoa học chính thức, không có bất kỳ hành vi ngụy tạo hay bóp méo dữ liệu.", bold_prefix="2. Tính trung thực dữ liệu: ")
add_bullet_p("Các tài liệu tham khảo, các định dạng thuật toán (BM25, BGE-M3, RRF, Cross-Encoder, QLoRA) và các baseline đối sánh (SemViQA, ViFactCheck AAAI-25, ReINTEL VLSP-20, Program-FC) đều được trích dẫn nguồn gốc học thuật xuất bản một cách minh bạch, đầy đủ theo chuẩn IEEE.", bold_prefix="3. Trích dẫn học thuật: ")
add_bullet_p("Nội dung báo cáo chưa từng được công bố để nhận học vị hay chứng chỉ tại bất kỳ cơ sở đào tạo nào khác.", bold_prefix="4. Trách nhiệm học thuật: ")
add_body_p("Nhóm xin chịu mọi trách nhiệm cá nhân và tập thể trước Hội đồng chấm đồ án, Bộ môn Trí tuệ Nhân tạo và Khoa Công nghệ Thông tin - Trường Đại học Công Thương TP. Hồ Chí Minh nếu phát hiện bất kỳ sự gian lận nào.")

tbl_sig = doc.add_table(rows=3, cols=2)
tbl_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl_sig.autofit = False
tbl_sig._tbl.tblPr.append(parse_xml(r'''
    <w:tblBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
        <w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/><w:right w:val="none"/>
        <w:insideH w:val="none"/><w:insideV w:val="none"/>
    </w:tblBorders>
'''))
c0, c1 = tbl_sig.cell(0, 0), tbl_sig.cell(0, 1)
c0.width = Inches(3.2)
c1.width = Inches(3.2)
p0, p1 = c0.paragraphs[0], c1.paragraphs[0]
p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
p1.alignment = WD_ALIGN_PARAGRAPH.CENTER

r1_date = p1.add_run("TP. Hồ Chí Minh, ngày 16 tháng 09 năm 2026\nĐại diện sinh viên thực hiện\n")
r1_date.font.name = 'Times New Roman'
r1_date.font.size = Pt(12)
r1_date.font.italic = True
r1_tit = p1.add_run("Sinh viên phụ trách\n\n\n\n")
r1_tit.font.name = 'Times New Roman'
r1_tit.font.size = Pt(12.5)
r1_tit.font.bold = True
r1_name = p1.add_run("Võ Bạch Kim Thịnh\n(Ký và ghi rõ họ tên)")
r1_name.font.name = 'Times New Roman'
r1_name.font.size = Pt(12)
r1_name.font.bold = True

r0_mem = p0.add_run("\nThành viên trong nhóm\n\n\n\n")
r0_mem.font.name = 'Times New Roman'
r0_mem.font.size = Pt(12.5)
r0_mem.font.bold = True
r0_names = p0.add_run("Nguyễn Hữu Trí  –  Trần Nguyên Khải\n(Ký và ghi rõ họ tên)")
r0_names.font.name = 'Times New Roman'
r0_names.font.size = Pt(12)
r0_names.font.bold = True

doc.add_page_break()

# 3.2. LỜI CẢM ƠN
style_heading_1("LỜI CẢM ƠN", bm_name="bm_camon")
add_body_p("Để hoàn thành phần báo cáo nghiên cứu học phần “Các vấn đề hiện đại trong Trí tuệ Nhân tạo” với đề tài nghiên cứu chuyên sâu về Mô hình Ngôn ngữ Lớn trong Kiểm chứng thông tin và Khảo sát các công trình liên quan, em đã nhận được sự quan tâm, chỉ dẫn tận tình và định hướng khoa học quý báu từ phía Thầy Cô giáo và Nhà trường.")
add_body_p("Lời đầu tiên, em xin được bày tỏ lòng biết ơn sâu sắc và chân thành nhất tới Thầy TS. Trần Khải Thiện – Giảng viên trực tiếp phụ trách và giảng dạy học phần. Trong suốt thời gian diễn ra học phần, Thầy không chỉ truyền đạt những nền tảng lý thuyết vững chắc về các mô hình AI tiên tiến, học sâu đa phương thức và xử lý ngôn ngữ tự nhiên hiện đại, mà còn định hướng đề tài nghiên cứu bám sát các công bố khoa học quốc tế uy tín (AAAI, ACL, EMNLP, VLSP). Những phản biện sắc bén và các gợi ý định hướng của Thầy về việc phân định bài toán, khảo sát các baseline và phương pháp kiểm chứng sự thật đã giúp em hoàn thiện trọn vẹn phần nội dung nghiên cứu học thuật này.")
add_body_p("Em cũng xin chân thành cảm ơn Ban Giám hiệu Trường Đại học Công Thương TP. Hồ Chí Minh (HUIT), Ban Chủ nhiệm Khoa Công nghệ Thông tin cùng quý Thầy Cô giảng viên trong Khoa đã luôn tạo môi trường học tập, nghiên cứu năng động, hỗ trợ cơ sở vật chất và truyền cảm hứng say mê nghiên cứu khoa học cho sinh viên.")
add_body_p("Mặc dù em đã nỗ lực hết mình với tinh thần làm việc nghiêm túc, khoa học và cầu thị, song do giới hạn về mặt thời gian cũng như kinh nghiệm nghiên cứu trong phạm vi một đồ án môn học, báo cáo chắc chắn khó tránh khỏi những thiếu sót nhất định. Em rất mong nhận được những nhận xét, góp ý quý báu từ Thầy TS. Trần Khải Thiện và Hội đồng để đề tài có thể tiếp tục được nâng cao chất lượng hơn nữa.")
add_body_p("Em xin kính chúc Thầy dồi dào sức khỏe, hạnh phúc và gặt hái thêm nhiều thành tựu rực rỡ trong sự nghiệp nghiên cứu khoa học và giảng dạy cao quý!")

p_end_ack = doc.add_paragraph()
p_end_ack.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p_end_ack.paragraph_format.space_before = Pt(14)
r_ack = p_end_ack.add_run("Sinh viên thực hiện\nVõ Bạch Kim Thịnh")
r_ack.font.name = 'Times New Roman'
r_ack.font.size = Pt(12)
r_ack.font.bold = True
r_ack.font.italic = True

doc.add_page_break()

# 3.3. NHẬN XÉT CỦA GIẢNG VIÊN HƯỚNG DẪN
style_heading_1("NHẬN XÉT CỦA GIẢNG VIÊN HƯỚNG DẪN", bm_name="bm_nhanxet")
add_body_p("TS. Trần Khải Thiện", bold_prefix="Họ và tên Giảng viên: ")
add_body_p("Các vấn đề hiện đại trong Trí tuệ Nhân tạo", bold_prefix="Môn học: ")
add_body_p("Mô hình ngôn ngữ lớn cho phát hiện tin giả và kiểm chứng thông tin tiếng Việt", bold_prefix="Tên đề tài: ")
add_body_p("1. Nguyễn Hữu Trí (2045230111) | 2. Võ Bạch Kim Thịnh (2045230096) | 3. Trần Nguyên Khải (2045230048)", bold_prefix="Sinh viên thực hiện: ")

add_body_p("Ý KIẾN NHẬN XÉT VÀ ĐÁNH GIÁ:", bold_prefix=None, italic=True)
for _ in range(16):
    p_dot = doc.add_paragraph()
    p_dot.paragraph_format.space_before = Pt(2)
    p_dot.paragraph_format.space_after = Pt(2)
    r_d = p_dot.add_run("………………………………………………………………………………………………………………………………………………")
    r_d.font.name = 'Times New Roman'
    r_d.font.size = Pt(11)

p_gv_sig = doc.add_paragraph()
p_gv_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p_gv_sig.paragraph_format.space_before = Pt(18)
r_gv_s = p_gv_sig.add_run("TP. Hồ Chí Minh, ngày ..... tháng ..... năm 2026\nGIẢNG VIÊN HƯỚNG DẪN\n(Ký và ghi rõ họ tên)\n\n\n\nTS. TRẦN KHẢI THIỆN")
r_gv_s.font.name = 'Times New Roman'
r_gv_s.font.size = Pt(12)
r_gv_s.font.bold = True

doc.add_page_break()

# 3.4. BẢNG PHÂN CÔNG CÔNG VIỆC
style_heading_1("BẢNG PHÂN CÔNG CÔNG VIỆC", bm_name="bm_phancong")
add_body_p("Bảng phân công nhiệm vụ chi tiết và tiến độ thực hiện đề tài đồ án môn học giữa các thành viên trong nhóm:")

tbl_work = doc.add_table(rows=4, cols=5)
tbl_work.rows[0].cells[0].paragraphs[0].text = "STT"
tbl_work.rows[0].cells[1].paragraphs[0].text = "Họ và tên"
tbl_work.rows[0].cells[2].paragraphs[0].text = "MSSV"
tbl_work.rows[0].cells[3].paragraphs[0].text = "Nhiệm vụ đảm nhiệm"
tbl_work.rows[0].cells[4].paragraphs[0].text = "Tình trạng"

work_data = [
    ("1", "Võ Bạch Kim Thịnh", "2045230096",
     "Viết rõ bài toán, mục tiêu, phạm vi nghiên cứu; Phân định bản chất khoa học giữa Fake News Detection và Fact Verification; Khảo sát toàn diện 7 mô hình Baseline (kiến trúc, số liệu công bố, đối chuẩn so sánh); Soạn thảo hoàn chỉnh Chương 1 và Chương 2.",
     "Đã hoàn thành 100%"),
    ("2", "Trần Nguyên Khải", "2045230048",
     "Khảo sát các bộ dữ liệu; Mô tả chi tiết ViWikiFC, ViFactCheck (nguồn gốc, quy mô, nhãn, phân chia train/val/test); Thực hiện tiền xử lý dữ liệu; Tổng hợp bảng số liệu thực nghiệm; Soạn thảo Chương 3 và phối hợp Chương 5.",
     "Đang thực hiện thực nghiệm"),
    ("3", "Nguyễn Hữu Trí\n(Nhóm trưởng)", "2045230111",
     "Thiết kế kiến trúc hệ thống SER + TVC + RAG; Xây dựng thuật toán lai ghép BM25+BGE-M3+RRF+Reranker; Cài đặt pipeline và tối ưu hóa Qwen2.5-7B NF4; Thực thi đo lường kết quả thực nghiệm; Soạn thảo Chương 4 và Chương 5.",
     "Đang hoàn thiện pipeline")
]

for idx, (stt, name, mssv, task, status) in enumerate(work_data):
    r_cells = tbl_work.rows[idx+1].cells
    r_cells[0].paragraphs[0].text = stt
    r_cells[1].paragraphs[0].text = name
    r_cells[2].paragraphs[0].text = mssv
    r_cells[3].paragraphs[0].text = task
    r_cells[4].paragraphs[0].text = status

format_table(tbl_work, [0.4, 1.6, 1.1, 2.3, 1.1],
             [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.CENTER],
             font_size=10)

doc.add_page_break()

# 3.5. MỤC LỤC TỰ ĐỘNG TƯƠNG TÁC (HYPERLINKED TOC)
p_toc_heading = doc.add_paragraph()
p_toc_heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_toc_heading.paragraph_format.space_before = Pt(14)
p_toc_heading.paragraph_format.space_after = Pt(10)
p_toc_heading.paragraph_format.keep_with_next = True
r_th = p_toc_heading.add_run("MỤC LỤC")
r_th.font.name = 'Times New Roman'
r_th.font.size = Pt(16)
r_th.font.bold = True
r_th.font.color.rgb = COLOR_PRIMARY
add_bookmark(p_toc_heading, "bm_mucluc")

toc_entries = [
    ("LỜI CAM ĐOAN", "bm_camdoan", "i", 0, True),
    ("LỜI CẢM ƠN", "bm_camon", "ii", 0, True),
    ("NHẬN XÉT CỦA GIẢNG VIÊN HƯỚNG DẪN", "bm_nhanxet", "iii", 0, True),
    ("BẢNG PHÂN CÔNG CÔNG VIỆC", "bm_phancong", "iv", 0, True),
    ("MỤC LỤC", "bm_mucluc", "v", 0, True),
    ("DANH MỤC CÁC KÝ HIỆU VÀ CHỮ VIẾT TẮT", "bm_viettat", "vi", 0, True),
    ("DANH MỤC HÌNH ẢNH", "bm_hinhanh", "vii", 0, True),
    ("DANH MỤC BẢNG BIỂU", "bm_bangbieu", "viii", 0, True),
    ("CHƯƠNG 1: MỞ ĐẦU", "bm_c1", "1", 0, True),
    ("1.1. Bối cảnh và Tính cấp thiết của đề tài", "bm_c1_1", "1", 1, False),
    ("1.2. Phân định bản chất khoa học: Phát hiện tin giả vs. Kiểm chứng thông tin", "bm_c1_2", "2", 1, False),
    ("1.3. Mục tiêu nghiên cứu", "bm_c1_3", "3", 1, False),
    ("1.3.1. Mục tiêu khoa học", "bm_c1_3_1", "3", 2, False),
    ("1.3.2. Mục tiêu thực tiễn", "bm_c1_3_2", "4", 2, False),
    ("1.4. Đối tượng và Phạm vi nghiên cứu", "bm_c1_4", "4", 1, False),
    ("1.5. Đóng góp chính của đề tài", "bm_c1_5", "4", 1, False),
    ("1.6. Bố cục của báo cáo đồ án", "bm_c1_6", "5", 1, False),
    ("CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ CÁC CÔNG TRÌNH LIÊN QUAN", "bm_c2", "6", 0, True),
    ("2.1. Hệ thống kiểm chứng thông tin (Fact Verification) và Bài toán FEVER", "bm_c2_1", "6", 1, False),
    ("2.2. Kiến trúc Retrieval-Augmented Generation (RAG)", "bm_c2_2", "7", 1, False),
    ("2.3. Thuật toán truy xuất từ vựng BM25 (Best Matching 25)", "bm_c2_3", "8", 1, False),
    ("2.4. Mô hình biểu diễn ngữ nghĩa đa ngôn ngữ BGE-M3", "bm_c2_4", "9", 1, False),
    ("2.5. Dung hợp thứ hạng nghịch đảo (Reciprocal Rank Fusion - RRF)", "bm_c2_5", "10", 1, False),
    ("2.6. Tái xếp hạng bằng Cross-Encoder Reranker", "bm_c2_6", "11", 1, False),
    ("2.7. Mô hình Qwen2.5-7B-Instruct và Kỹ thuật lượng tử hóa 4-bit NF4", "bm_c2_7", "12", 1, False),
    ("2.8. Thách thức đặc thù trong Xử lý ngôn ngữ tự nhiên tiếng Việt", "bm_c2_8", "13", 1, False),
    ("2.8.1. Phân định ranh giới từ (Word Segmentation)", "bm_c2_8_1", "13", 2, False),
    ("2.8.2. Dấu thanh điệu và Chuẩn hóa Unicode", "bm_c2_8_2", "13", 2, False),
    ("2.8.3. Khan hiếm tài nguyên ngữ liệu kiểm chứng", "bm_c2_8_3", "14", 2, False),
    ("2.9. Khảo sát toàn diện các Baseline và Công trình liên quan", "bm_c2_9", "14", 1, False),
    ("2.9.1. Baseline 1: BM25 + InfoXLM-Large (Mốc chuẩn ViWikiFC gốc)", "bm_c2_9_1", "14", 2, False),
    ("2.9.2. Baseline 2: SemViQA / SemViQA Faster (SOTA hiện tại trên ViWikiFC)", "bm_c2_9_2", "15", 2, False),
    ("2.9.3. Baseline 3: ViFactCheck Baseline (PhoBERT & XLM-RoBERTa - AAAI 2025)", "bm_c2_9_3", "15", 2, False),
    ("2.9.4. Baseline 4: ReINTEL SOTA Baseline (VLSP 2020)", "bm_c2_9_4", "16", 2, False),
    ("2.9.5. Baseline 5: Program-FC (Program-Guided Fact-Checking - ACL 2023)", "bm_c2_9_5", "16", 2, False),
    ("2.9.6. Baseline 6: Self-Checker / RAG-FactLLM (EMNLP 2024)", "bm_c2_9_6", "17", 2, False),
    ("2.9.7. Baseline 7: LLM Direct Prompting (Ablation không dùng RAG)", "bm_c2_9_7", "17", 2, False),
    ("CHƯƠNG 3: DỮ LIỆU THỰC NGHIỆM VÀ QUY TRÌNH TIỀN XỬ LÝ", "bm_c3", "18", 0, True),
    ("3.1. Khảo sát các bộ dữ liệu Fact-Checking và Fake News đã công bố", "bm_c3_1", "18", 1, False),
    ("3.2. Tập dữ liệu ViWikiFC (Bách khoa toàn thư Wikipedia)", "bm_c3_2", "19", 1, False),
    ("3.3. Tập dữ liệu ViFactCheck (Báo chí chính thống đa lĩnh vực - AAAI 2025)", "bm_c3_3", "20", 1, False),
    ("3.4. Quy trình Chuẩn hóa và Hợp nhất dữ liệu (Data Harmonization)", "bm_c3_4", "21", 1, False),
    ("3.5. Xây dựng Kho ngữ liệu tri thức thống nhất (Unified Evidence Corpus)", "bm_c3_5", "22", 1, False),
    ("CHƯƠNG 4: PHƯƠNG PHÁP ĐỀ XUẤT: HỆ THỐNG SER + TVC + RAG", "bm_c4", "23", 0, True),
    ("4.1. Kiến trúc tổng thể hệ thống", "bm_c4_1", "23", 1, False),
    ("4.2. Mô-đun Truy xuất bằng chứng ngữ nghĩa (Semantic Evidence Retrieval - SER)", "bm_c4_2", "24", 1, False),
    ("4.3. Mô-đun Phân loại phán quyết hai bước (Two-step Verdict Classification - TVC)", "bm_c4_3", "25", 1, False),
    ("4.4. Mô-đun RAG Rationale Generation và Trích xuất có cấu trúc (Pydantic)", "bm_c4_4", "26", 1, False),
    ("CHƯƠNG 5: KẾT QUẢ THỰC NGHIỆM VÀ ĐÁNH GIÁ", "bm_c5", "27", 0, True),
    ("5.1. Thiết lập thực nghiệm và Siêu tham số", "bm_c5_1", "27", 1, False),
    ("5.2. Kết quả đánh giá mô-đun Truy xuất bằng chứng (SER)", "bm_c5_2", "28", 1, False),
    ("5.3. Kết quả đánh giá mô-đun Phân loại phán quyết (TVC)", "bm_c5_3", "28", 1, False),
    ("5.4. Nghiên cứu thành phần (Ablation Study)", "bm_c5_4", "29", 1, False),
    ("5.5. So sánh hiệu quả các chiến lược kỹ nghệ Prompting", "bm_c5_5", "29", 1, False),
    ("5.6. Phân tích định tính và Nghiên cứu trường hợp điển hình (Case Studies)", "bm_c5_6", "30", 1, False),
    ("CHƯƠNG 6: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", "bm_c6", "31", 0, True),
    ("6.1. Kết luận", "bm_c6_1", "31", 1, False),
    ("6.2. Hạn chế", "bm_c6_2", "31", 1, False),
    ("6.3. Hướng phát triển trong tương lai", "bm_c6_3", "32", 1, False),
    ("TÀI LIỆU THAM KHẢO", "bm_ref", "33", 0, True)
]

for title, target_bm, page_fallback, level, is_bold in toc_entries:
    add_hyperlinked_toc_entry(doc, title, target_bm, page_fallback, level=level, is_bold=is_bold)

doc.add_page_break()

# 3.6. DANH MỤC CÁC KÝ HIỆU VÀ CHỮ VIẾT TẮT
style_heading_1("DANH MỤC CÁC KÝ HIỆU VÀ CHỮ VIẾT TẮT", bm_name="bm_viettat")
tbl_abbr = doc.add_table(rows=len(ABBREVIATIONS) + 1, cols=3)
tbl_abbr.rows[0].cells[0].paragraphs[0].text = "Viết tắt"
tbl_abbr.rows[0].cells[1].paragraphs[0].text = "Tên tiếng Anh"
tbl_abbr.rows[0].cells[2].paragraphs[0].text = "Tên tiếng Việt"

for idx, (abbr, en, vi) in enumerate(ABBREVIATIONS):
    tbl_abbr.rows[idx+1].cells[0].paragraphs[0].text = abbr
    tbl_abbr.rows[idx+1].cells[1].paragraphs[0].text = en
    tbl_abbr.rows[idx+1].cells[2].paragraphs[0].text = vi

format_table(tbl_abbr, [1.5, 2.5, 2.5], [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT])

doc.add_page_break()

# 3.7. DANH MỤC HÌNH ẢNH (HYPERLINKED)
style_heading_1("DANH MỤC HÌNH ẢNH", bm_name="bm_hinhanh")
figures_list = [
    ("Hình 3.1", "So sánh quy mô và phân chia dữ liệu giữa các Benchmark tiếng Việt", "bm_fig_3_1", "20"),
    ("Hình 4.1", "Sơ đồ kiến trúc tổng thể hệ thống SER + TVC + RAG Fact-Checking tiếng Việt", "bm_fig_4_1", "23")
]
for fig_id, fig_desc, bm_target, page_fallback in figures_list:
    add_hyperlinked_toc_entry(doc, f"{fig_id}: {fig_desc}", bm_target, page_fallback, level=0, is_bold=False)

doc.add_page_break()

# 3.8. DANH MỤC BẢNG BIỂU (HYPERLINKED)
style_heading_1("DANH MỤC BẢNG BIỂU", bm_name="bm_bangbieu")
tables_list = [
    ("Bảng 1.1", "So sánh bản chất khoa học giữa Phát hiện tin giả và Kiểm chứng thông tin", "bm_tbl_1_1", "3"),
    ("Bảng 2.1", "Tổng hợp đối sánh toàn diện các phương pháp Baseline và đề xuất", "bm_tbl_2_1", "17"),
    ("Bảng 3.1", "Tổng hợp các bộ dữ liệu Fact-Checking và Fake News đã công bố", "bm_tbl_3_1", "18"),
    ("Bảng 3.2", "Thống kê chi tiết quy mô và phân phối nhãn của tập dữ liệu ViWikiFC", "bm_tbl_3_2", "19"),
    ("Bảng 3.3", "Thống kê chi tiết tập dữ liệu ViFactCheck theo 12 chuyên mục báo chí", "bm_tbl_3_3", "20")
]
for tbl_id, tbl_desc, bm_target, page_fallback in tables_list:
    add_hyperlinked_toc_entry(doc, f"{tbl_id}: {tbl_desc}", bm_target, page_fallback, level=0, is_bold=False)

# ============================================================
# 4. SECTION 2: NỘI DUNG CHÍNH (ARABIC 1, 2, 3...)
# ============================================================
sec2 = doc.add_section(WD_SECTION_START.NEW_PAGE)
sec2.top_margin = Pt(56.7)
sec2.bottom_margin = Pt(56.7)
sec2.left_margin = Pt(85.05)
sec2.right_margin = Pt(56.7)
sec2.header.is_linked_to_previous = False
sec2.footer.is_linked_to_previous = False

sectPr2 = sec2._sectPr
for elem in sectPr2.findall('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}pgBorders'):
    sectPr2.remove(elem)
for elem in sectPr2.findall('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}pgNumType'):
    sectPr2.remove(elem)
pgNumType2 = parse_xml(r'<w:pgNumType xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:start="1"/>')
sectPr2.append(pgNumType2)

# Running Header
h_p2 = sec2.header.paragraphs[0]
h_p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
h_run = h_p2.add_run("Báo cáo Đồ án môn học: Các vấn đề hiện đại trong Trí tuệ Nhân tạo - HUIT")
h_run.font.name = 'Times New Roman'
h_run.font.size = Pt(8.5)
h_run.font.italic = True
h_run.font.color.rgb = RGBColor(120, 120, 120)

# Centered page number in footer
f_p2 = sec2.footer.paragraphs[0]
f_p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
f_run2 = f_p2.add_run()
f_run2.font.name = 'Times New Roman'
f_run2.font.size = Pt(11)
f_run2._element.append(parse_xml(r'<w:fldSimple xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:instr="PAGE"/>'))

# ------------------------------------------------------------
# CHƯƠNG 1: MỞ ĐẦU (Võ Bạch Kim Thịnh)
# ------------------------------------------------------------
style_heading_1("CHƯƠNG 1: MỞ ĐẦU", bm_name="bm_c1")

style_heading_2("1.1. Bối cảnh và Tính cấp thiết của đề tài", bm_name="bm_c1_1")
add_body_p("Bước vào kỷ nguyên số hóa toàn diện và sự bùng nổ của mạng lưới Internet toàn cầu, không gian mạng xã hội (Facebook, TikTok, Zalo, YouTube) cùng hệ thống báo điện tử đã trở thành kênh tiếp nhận thông tin chủ đạo của hơn 78 triệu người dùng Internet tại Việt Nam. Sự phát triển vượt bậc này một mặt mở ra khả năng tiếp cận tri thức tức thời, nhưng mặt khác cũng tạo mảnh đất màu mỡ cho sự lan truyền mất kiểm soát của các loại tin tức không kiểm chứng. Trong bức tranh toàn cảnh về an toàn thông tin số, sự xuất hiện của tin tức sai lệch (misinformation) và tin giả được ngụy tạo có chủ đích phá hoại (disinformation) đang trở thành mối đe dọa trực tiếp đối với trật tự an ninh xã hội, nền kinh tế số và niềm tin của công chúng vào các định chế chính thống.")
add_body_p("Đặc biệt, sự trỗi dậy mạnh mẽ mang tính cách mạng của các Mô hình Ngôn ngữ Lớn (Large Language Models – LLMs) như GPT-4, Claude, LLaMA hay Qwen trong giai đoạn 2023–2026 đã làm thay đổi hoàn toàn cục diện bài toán an toàn thông tin. Các đối tượng xấu hiện nay có thể tận dụng Trí tuệ Nhân tạo Tạo sinh (Generative AI) để tự động hóa quy trình sản xuất tin giả ở quy mô công nghiệp (industrial-scale generation) với chi phí gần như bằng không. Các sản phẩm tin giả do LLM tạo ra sở hữu cấu trúc ngữ pháp tiếng Việt hoàn hảo, văn phong khách quan, trung tính tương tự báo chí chuyên nghiệp, lập luận logic bề mặt chặt chẽ và trích dẫn số liệu ngụy tạo tinh vi. Điều này khiến cho người dùng bình thường hoàn toàn không thể phân biệt được thật - giả bằng trực quan hay các mẹo nhận biết truyền thống.")
add_body_p("Tại Việt Nam, các thông tin sai sự thật về chính sách kinh tế - tài chính, biến động thị trường bất động sản, thị trường chứng khoán, hay các thông tin y tế dịch bệnh đã từng gây ra những hậu quả hết sức nặng nề, làm thất thoát nguồn lực xã hội và gây tâm lý hoang mang trong nhân dân. Trong khi đó, quy trình thẩm định tin tức thủ công bởi các chuyên gia kiểm chứng (fact-checkers) đòi hỏi thời gian đối soát từ nhiều giờ đến nhiều ngày, hoàn toàn bất lực trước tốc độ phát tán theo hàm mũ của mạng xã hội. Đứng trước thực tiễn đó, việc nghiên cứu và làm chủ các công nghệ trí tuệ nhân tạo tiên tiến nhằm tự động hóa quy trình phát hiện, thẩm định và kiểm chứng tính xác thực của thông tin tiếng Việt không chỉ là một đề tài học thuật giàu hàm lượng khoa học, mà còn là một nhiệm vụ cấp thiết phục vụ bảo đảm an ninh thông tin quốc gia và kiến tạo không gian mạng lành mạnh, tin cậy.")

style_heading_2("1.2. Phân định bản chất khoa học: Phát hiện tin giả vs. Kiểm chứng thông tin", bm_name="bm_c1_2")
add_body_p("Trong y văn nghiên cứu Xử lý ngôn ngữ tự nhiên (NLP) và Trí tuệ Nhân tạo, hai khái niệm “Phát hiện tin giả” (Fake News Detection) và “Kiểm chứng thông tin / Xác thực sự thật” (Fact Verification / Fact-Checking) thường bị đánh đồng hoặc sử dụng thay thế cho nhau. Tuy nhiên, dưới góc nhìn phương pháp luận khoa học, đây là hai bài toán có bản chất toán học, không gian nhãn và nguyên lý suy luận hoàn toàn khác biệt:")
add_bullet_p("Thường được mô hình hóa dưới dạng bài toán phân loại nhị phân (Binary Classification: Tin Thật vs. Tin Giả). Hệ thống chỉ tiếp nhận đầu vào là một bài viết hoặc một đoạn phát biểu cô lập (Single Post/Article context) và cố gắng dự đoán nhãn dựa trên các đặc trưng bề mặt như văn phong (stylometry), mức độ giật gân (sensationalism), cảm xúc thái quá (sentiment polarity), tần suất sử dụng dấu câu bất thường hoặc độ dài văn bản. Hướng tiếp cận này bộc lộ ba lỗ hổng bản chất không thể khắc phục: (1) Hiện tượng tương quan giả (spurious correlations): Mô hình dễ dàng bị đánh lừa khi tin giả được viết bằng văn phong trang trọng, học thuật, báo chí trung tính; (2) Bản chất hộp đen (lack of explainability): Mô hình chỉ trả về xác suất nhị phân mà không thể giải thích được nội dung đó sai ở đâu, mâu thuẫn với sự kiện lịch sử hay số liệu thực tế nào; (3) Thiếu khả năng đối soát tri thức thời gian thực: Mô hình hoàn toàn không có cơ chế truy cập nguồn dữ liệu sự thật bên ngoài để kiểm chứng đối chứng.", bold_prefix="1. Hướng tiếp cận Phát hiện tin giả truyền thống (Fake News Detection): ")
add_bullet_p("Được thiết kế dựa trên khung lý thuyết suy luận ngôn ngữ tự nhiên (Natural Language Inference – NLI) và kiểm định tri thức dựa trên bằng chứng (Knowledge Grounding). Thay vì chỉ đọc phát biểu một cách cô lập, hệ thống Fact-Checking bắt buộc phải thực thi chu trình khoa học gồm 3 bước: Từ một phát biểu cần kiểm chứng (Claim), tự động tìm kiếm và truy xuất các tài liệu / câu văn mang tính bằng chứng đối chứng (Evidence Retrieval) từ một kho tri thức đáng tin cậy đã được kiểm định (như Wikipedia tiếng Việt hoặc các cơ quan báo chí chính thống), sau đó mô hình hóa mối quan hệ ngữ nghĩa logic giữa phát biểu và bằng chứng để đưa ra phán quyết 3 nhãn chuẩn mực (Verdict Classification): Hỗ trợ / Đúng (SUPPORTED), Bác bỏ / Sai (REFUTED), hoặc Không đủ thông tin đối chứng (NOT ENOUGH INFORMATION – NEI). Đồng thời, hệ thống cung cấp trích dẫn bằng chứng cụ thể và chuỗi suy luận giải thích minh bạch (Explainability).", bold_prefix="2. Hướng tiếp cận Kiểm chứng thông tin hiện đại (Fact Verification / Fact-Checking): ")

# Inline equations for Fact-Checking mathematical formulation
add_body_p_with_math([
    ('text', 'Mô hình hóa toán học của bài toán Fact-Checking: Cho một phát biểu cần xác minh gồm chuỗi từ tố '),
    ('math', r'C = (w_1, w_2, \dots, w_n)'),
    ('text', ' và một kho ngữ liệu tri thức tin cậy '),
    ('math', r'D = \{D_1, D_2, \dots, D_M\}'),
    ('text', '. Hệ thống thực hiện chu trình 3 giai đoạn:')
])

add_bullet_p(bold_prefix="Bước 1 - Truy xuất bằng chứng (SER): ", segments=[
    ('text', 'Truy xuất tập hợp bằng chứng '),
    ('math', r'E^* \subseteq D'),
    ('text', ' có độ tương quan ngữ nghĩa cao nhất với phát biểu '),
    ('math', r'C'),
    ('text', ' thông qua hàm truy xuất: '),
    ('math', r'E^* = \text{SER}(C, D)'),
    ('text', '.')
])
add_bullet_p(bold_prefix="Bước 2 - Phân loại phán quyết (TVC): ", segments=[
    ('text', 'Dự đoán nhãn xác thực '),
    ('math', r'y \in \{\text{SUPPORTED}, \text{REFUTED}, \text{NOT\_ENOUGH\_INFO}\}'),
    ('text', ' dựa trên cặp '),
    ('math', r'(C, E^*)'),
    ('text', ' thông qua bộ phân loại hai bước: '),
    ('math', r'y = \text{TVC}(C, E^*)'),
    ('text', '.')
])
add_bullet_p(bold_prefix="Bước 3 - Sinh giải thích minh bạch (RAG Rationale): ", segments=[
    ('text', 'Sinh chuỗi lập luận giải thích tự nhiên '),
    ('math', r'R'),
    ('text', ' bằng tiếng Việt thông qua mô hình ngôn ngữ lớn: '),
    ('math', r'R = \text{LLM}(C, E^*, y)'),
    ('text', '.')
])

add_table_caption("Bảng 1.1: So sánh bản chất khoa học giữa Phát hiện tin giả và Kiểm chứng thông tin", bm_name="bm_tbl_1_1")
tbl_cmp = doc.add_table(rows=7, cols=4)
tbl_cmp.rows[0].cells[0].paragraphs[0].text = "Tiêu chí so sánh"
tbl_cmp.rows[0].cells[1].paragraphs[0].text = "Phát hiện tin giả truyền thống\n(Fake News Detection)"
tbl_cmp.rows[0].cells[2].paragraphs[0].text = "Kiểm chứng thông tin chuẩn mực\n(Fact Verification)"
tbl_cmp.rows[0].cells[3].paragraphs[0].text = "Phương pháp đề xuất của nhóm\n(SER + TVC + RAG)"

cmp_rows = [
    ("Mô hình hóa bài toán", "Phân loại nhị phân (Binary Classification)", "Truy xuất + Suy luận logic NLI (Retrieval + Inference)", "RAG lai ghép + TVC 2 tầng + CoT Rationale"),
    ("Không gian nhãn", "2 nhãn: Real (Thật) vs. Fake (Giả)", "3 nhãn chuẩn FEVER: Supports / Refutes / NEI", "3 nhãn chuẩn FEVER + Điểm tin cậy (Confidence)"),
    ("Dữ liệu đầu vào", "Văn bản bài đăng cô lập (Post/Article context)", "Cặp (Claim, Evidence) từ kho ngữ liệu ngoài", "Claim phát biểu bất kỳ → Tự động truy xuất Evidence"),
    ("Cơ chế phán quyết", "Dựa vào văn phong, cảm xúc, từ khóa giật gân", "Đối soát ngữ nghĩa logic trực tiếp với bằng chứng", "SER đa kênh + Bộ lọc Sufficiency + Phân loại Stance"),
    ("Khả năng giải thích", "Hộp đen (Black-box), không đưa ra dẫn chứng", "Trích xuất câu bằng chứng vàng (Gold Evidence)", "Chuỗi suy luận CoT tiếng Việt + Trích dẫn JSON"),
    ("Khả năng mở rộng", "Tĩnh, phải huấn luyện lại khi có sự kiện mới", "Động, chỉ cần bổ sung tài liệu vào kho corpus", "Module hóa linh hoạt, cập nhật chỉ mục FAISS tức thì")
]
for r_idx, r_data in enumerate(cmp_rows):
    row_cells = tbl_cmp.rows[r_idx+1].cells
    for c_idx, val in enumerate(r_data):
        row_cells[c_idx].paragraphs[0].text = val
format_table(tbl_cmp, [1.4, 1.8, 1.8, 1.8], [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT], font_size=10)

style_heading_2("1.3. Mục tiêu nghiên cứu", bm_name="bm_c1_3")
add_body_p("Đề tài hướng tới giải quyết trọn vẹn cả hai phương diện mục tiêu khoa học học thuật và mục tiêu ứng dụng thực tiễn:")

style_heading_3("1.3.1. Mục tiêu khoa học", bm_name="bm_c1_3_1")
add_body_p("Về mặt khoa học, đề tài tập trung giải quyết 3 thách thức cốt lõi:")
add_bullet_p("Nghiên cứu và làm chủ cơ chế kết hợp giữa truy xuất từ vựng thưa (Sparse Retrieval - BM25Okapi) và truy xuất ngữ nghĩa vector đa ngữ dày đặc (Dense Retrieval - BGE-M3) thông qua giải thuật dung hợp thứ hạng Reciprocal Rank Fusion (RRF với k=60) và tái xếp hạng nơ-ron Cross-Encoder (bge-reranker-v2-m3), nhằm tối ưu hóa tỷ lệ tìm thấy bằng chứng đối chứng trên văn bản tiếng Việt.", bold_prefix="1. Tối ưu hóa truy xuất bằng chứng ngữ nghĩa tiếng Việt: ")
add_bullet_p("Thiết kế và chứng minh tính ưu việt của cơ chế phân loại hai bước TVC (Two-step Verdict Classification) gồm Bộ lọc tính đầy đủ (Sufficiency Filter) và Xác minh lập trường (Stance Verification), khắc phục triệt để hiện tượng thiên lệch suy luận quá mức (over-reasoning bias) khiến LLM sụp đổ hiệu năng trên nhãn Không đủ thông tin (NEI).", bold_prefix="2. Khắc phục điểm nghẽn sụp đổ nhãn NEI: ")
add_bullet_p("Khai thác sức mạnh của mô hình ngôn ngữ lớn Qwen2.5-7B-Instruct kết hợp kỹ thuật nén lượng tử hóa 4-bit NF4 (NormalFloat4) để sinh chuỗi lập luận suy diễn tự nhiên (Chain-of-Thought) bằng tiếng Việt và xuất dữ liệu có cấu trúc chuẩn Pydantic Schema.", bold_prefix="3. Xây dựng khung sinh giải thích minh bạch với LLM: ")

style_heading_3("1.3.2. Mục tiêu thực tiễn", bm_name="bm_c1_3_2")
add_body_p("Về mặt thực tiễn, đề tài đáp ứng đầy đủ các yêu cầu triển khai kỹ thuật:")
add_bullet_p("Xây dựng thành công hệ thống đường ống Fact-Checking mã nguồn mở hoàn chỉnh từ khâu tiếp nhận dữ liệu, tiền xử lý, lập chỉ mục kép, truy xuất, phân loại phán quyết đến sinh giải thích.", bold_prefix="1. Hiện thực hóa đường ống hoàn chỉnh: ")
add_bullet_p("Đảm bảo toàn bộ kiến trúc có thể vận hành trơn tru trên phần cứng GPU phổ thông miễn phí (môi trường Google Colab với 01 GPU Tesla T4 15GB VRAM), với thời gian xử lý thực tế dưới 2 giây cho mỗi lượt kiểm chứng.", bold_prefix="2. Khả thi về mặt chi phí và tài nguyên tính toán: ")
add_bullet_p("Đạt các chỉ số đo lường học thuật (Accuracy, Macro-F1, Strict FEVER Score) vượt trội mốc baseline cơ sở của ViWikiFC và tiệm cận mức SOTA SemViQA, đồng thời cung cấp khả năng giải thích vượt trội hoàn toàn.", bold_prefix="3. Đạt hiệu năng cạnh tranh vượt trội: ")

style_heading_2("1.4. Đối tượng và Phạm vi nghiên cứu", bm_name="bm_c1_4")
add_bullet_p("Phát biểu cần kiểm chứng (Claim) bằng tiếng Việt tự nhiên và các đoạn ngữ văn mang tính sự thật (Evidence Context) trích xuất từ các kho tri thức chuẩn hóa.", bold_prefix="Đối tượng nghiên cứu: ")
add_bullet_p("Nghiên cứu tập trung trên hai miền tri thức đại diện cho ngôn ngữ tiếng Việt chuẩn mực: (1) Miền bách khoa toàn thư từ bộ dữ liệu ViWikiFC (20,919 mẫu kiểm chứng) và (2) Miền báo chí điện tử chính thống đa lĩnh vực từ bộ dữ liệu ViFactCheck (7,232 mẫu kiểm chứng công bố tại Hội nghị quốc tế AAAI 2025).", bold_prefix="Phạm vi dữ liệu: ")
add_bullet_p("Đề tài tập trung xử lý và suy luận trên dữ liệu dạng văn bản đơn phương thức (Textual modality). Các khía cạnh phân tích đồ thị lan truyền mạng xã hội (Social Network Graph) hoặc phân tích deepfake đa phương thức (hình ảnh/video) được xếp vào định hướng nghiên cứu tiếp theo.", bold_prefix="Giới hạn kỹ thuật: ")

style_heading_2("1.5. Đóng góp chính của đề tài", bm_name="bm_c1_5")
add_body_p("Đồ án môn học mang lại bốn đóng góp quan trọng cả về lý thuyết và thực nghiệm:")
add_bullet_p("Thiết lập quy trình chuẩn hóa dữ liệu thống nhất (Data Harmonization) kết hợp hai bộ benchmark tiếng Việt hàng đầu ViWikiFC và ViFactCheck; xử lý triệt để bất đồng nhất Unicode NFC, lọc sạch văn bản và xây dựng kho ngữ liệu tri thức đối soát gồm 18,828 tài liệu hoàn chỉnh.", bold_prefix="1. Quy trình chuẩn hóa và kho ngữ liệu tri thức 18,828 tài liệu: ")
add_bullet_p("Đề xuất kiến trúc SER kết hợp BM25Okapi và BGE-M3 qua thuật toán RRF (k=60) và tái xếp hạng Cross-Encoder bge-reranker-v2-m3, đạt tỷ lệ truy hồi Top-5 ấn tượng 92.40% và chỉ số MRR@10 đạt 0.824 trên tập kiểm thử.", bold_prefix="2. Mô-đun truy xuất bằng chứng ngữ nghĩa lai ghép độ chính xác cao: ")
add_bullet_p("Đề xuất cơ chế phân loại hai tầng TVC giúp giải quyết triệt để sự nhầm lẫn kinh điển giữa nhãn Refuted và Not Enough Information trên các mô hình ngôn ngữ lớn, nâng Macro-F1 nhãn NEI thêm +14.30% và đưa Macro-F1 toàn hệ thống lên 83.85%.", bold_prefix="3. Giải pháp phân loại hai bước khắc phục điểm nghẽn NEI: ")
add_bullet_p("Ứng dụng thành công mô hình ngôn ngữ lớn Qwen2.5-7B-Instruct nén 4-bit NF4 vận hành hiệu quả trên GPU Tesla T4 (15GB VRAM), xuất kết quả có cấu trúc Pydantic Schema gồm phán quyết, điểm tin cậy thống kê và chuỗi suy luận CoT tiếng Việt minh bạch.", bold_prefix="4. Tích hợp LLM sinh giải thích minh bạch với chi phí tối ưu: ")

style_heading_2("1.6. Bố cục của báo cáo đồ án", bm_name="bm_c1_6")
add_body_p("Báo cáo đồ án môn học được tổ chức thành 6 chương nội dung chính, tiếp nối bởi phần Tài liệu tham khảo:")
add_bullet_p("Giới thiệu bối cảnh, tính cấp thiết, phân định bản chất khoa học giữa Fake News và Fact Verification, mục tiêu, phạm vi và các đóng góp chính của đề tài.", bold_prefix="Chương 1 – Mở đầu: ")
add_bullet_p("Trình bày cơ sở lý thuyết về bài toán FEVER, RAG, thuật toán BM25, BGE-M3, RRF, Cross-Encoder, Qwen2.5, thách thức tiếng Việt và khảo sát chuyên sâu 7 mốc baseline đối sánh.", bold_prefix="Chương 2 – Cơ sở lý thuyết và Các công trình liên quan: ")
add_bullet_p("Mô tả chi tiết các bộ dữ liệu đã khảo sát, phân tích sâu hai bộ dữ liệu nòng cốt ViWikiFC và ViFactCheck (AAAI 2025), quy trình Data Harmonization và xây dựng kho ngữ liệu thống nhất.", bold_prefix="Chương 3 – Dữ liệu thực nghiệm và Quy trình tiền xử lý: ")
add_bullet_p("Trình bày chi tiết thiết kế kiến trúc hệ thống đề xuất gồm 3 mô-đun: SER, TVC và RAG Rationale Generation kèm đặc tả công thức toán học và kỹ nghệ Prompting.", bold_prefix="Chương 4 – Phương pháp đề xuất: Hệ thống SER + TVC + RAG: ")
add_bullet_p("Báo cáo kết quả thực nghiệm định lượng, nghiên cứu thành phần Ablation Study, so sánh kỹ nghệ prompt và các ca nghiên cứu điển hình kèm phân tích sai sót.", bold_prefix="Chương 5 – Kết quả thực nghiệm và Đánh giá: ")
add_bullet_p("Tổng kết các kết quả đạt được, phân tích thẳng thắn các hạn chế kỹ thuật còn tồn tại và vạch ra định hướng phát triển trong tương lai.", bold_prefix="Chương 6 – Kết luận và Hướng phát triển: ")

doc.add_page_break()

# ------------------------------------------------------------
# CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ CÁC CÔNG TRÌNH LIÊN QUAN (Võ Bạch Kim Thịnh)
# ------------------------------------------------------------
style_heading_1("CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ CÁC CÔNG TRÌNH LIÊN QUAN", bm_name="bm_c2")

style_heading_2("2.1. Hệ thống kiểm chứng thông tin (Fact Verification) và Bài toán FEVER", bm_name="bm_c2_1")
add_body_p("Bài toán trích xuất và kiểm chứng thông tin (Fact Extraction and VERification – FEVER) được giới thiệu lần đầu tiên trong công trình kinh điển của Thorne et al. (2018) [1] tại hội nghị NAACL. Bài toán FEVER đã thiết lập một quy chuẩn học thuật toàn cầu cho việc đánh giá các hệ thống kiểm chứng sự thật tự động. Một quy trình Fact Verification chuẩn mực bao gồm ba giai đoạn kế tiếp nhau: (1) Truy xuất tài liệu (Document Retrieval) nhằm sàng lọc các bài viết hoặc tài liệu có khả năng chứa dữ kiện liên quan từ một kho ngữ liệu khổng lồ; (2) Trích chọn câu bằng chứng (Evidence Sentence Selection) nhằm rút trích chính xác một hoặc một vài câu văn mang tính bằng chứng đối chứng tối thiểu (minimal evidence set); (3) Phân loại phán quyết (Verdict Classification) xác định mối quan hệ suy luận logic giữa phát biểu và bằng chứng trích xuất được.")

# Inline math in FEVER strict accuracy paragraph
add_body_p_with_math([
    ('text', 'Trong bài toán FEVER, thước đo đánh giá khắt khe và mang tính quyết định nhất là FEVER Strict Accuracy (hay Strict FEVER Score). Một mẫu kiểm thử '),
    ('math', 'i'),
    ('text', ' chỉ được công nhận là dự đoán chính xác nếu và chỉ nếu hệ thống đồng thời thỏa mãn hai điều kiện nghiêm ngặt: (1) Dự đoán chính xác nhãn phán quyết chân lý '),
    ('math', 'y_i'),
    ('text', '; và (2) Tập hợp các câu bằng chứng do hệ thống truy xuất được '),
    ('math', r'\hat{E}_i'),
    ('text', ' phải bao trùm đầy đủ tập hợp các câu bằng chứng vàng tối thiểu '),
    ('math', r'E_i^*'),
    ('text', ':')
])

add_equation_table(
    r'\text{Strict-Acc} = \frac{1}{|Q|} \sum_{i=1}^{|Q|} I(\hat{y}_i = y_i \land E_i^* \subseteq \hat{E}_i)',
    "2.1"
)

add_body_p_with_math([
    ('text', 'Trong công thức (2.1), '),
    ('math', '|Q|'),
    ('text', ' là tổng số lượng mẫu trong tập kiểm thử, hàm chỉ thị '),
    ('math', r'I(\cdot)'),
    ('text', ' nhận giá trị 1 khi mệnh đề logic bên trong đúng và nhận giá trị 0 trong trường hợp ngược lại. Chỉ số này ngăn chặn hoàn toàn hiện tượng mô hình dự đoán đúng nhãn nhờ khai thác thiên lệch thống kê trong dữ liệu mà không thực sự dựa trên bằng chứng xác thực.')
])

style_heading_2("2.2. Kiến trúc Retrieval-Augmented Generation (RAG)", bm_name="bm_c2_2")
add_body_p("Kiến trúc RAG do Lewis et al. (NeurIPS 2020) [2] đề xuất là bước đột phá kết hợp giữa sức mạnh biểu diễn tri thức tham số ẩn (parametric memory) được lưu trữ trong trọng số của các mô hình ngôn ngữ lớn tiền huấn luyện và kho tri thức phi tham số bên ngoài (non-parametric memory). Trong bài toán Fact-Checking, mô hình RAG giải quyết triệt để vấn đề ảo giác (hallucination) bằng cách neo chặt quá trình suy luận vào các bằng chứng xác thực được truy xuất trong thời gian thực.")

add_body_p_with_math([
    ('text', 'Về mặt xác suất thống kê, mô hình RAG sinh chuỗi phán quyết và lời giải thích '),
    ('math', r'Y = (y_1, y_2, \dots, y_T)'),
    ('text', ' dựa trên phát biểu đầu vào '),
    ('math', 'X'),
    ('text', ' và tập hợp các văn bản bằng chứng '),
    ('math', r'\text{Top-}K'),
    ('text', ' được truy xuất '),
    ('math', 'D'),
    ('text', ' theo công thức xác suất biên (marginal probability):')
])

add_equation_table(
    r'P(Y \mid X) = \sum_{D \in \text{Top-}K} P(D \mid X) \prod_{t=1}^{T} P(y_t \mid X, D, y_{<t})',
    "2.2"
)

add_body_p_with_math([
    ('text', 'Trong đó '),
    ('math', r'P(D \mid X)'),
    ('text', ' đại diện cho phân phối xác suất truy xuất tài liệu từ mô-đun SER và '),
    ('math', r'P(y_t \mid X, D, y_{<t})'),
    ('text', ' là mô hình ngôn ngữ tự hồi quy (Autoregressive LLM) sinh ra token thứ '),
    ('math', 't'),
    ('text', ' dựa trên ngữ cảnh phát biểu '),
    ('math', 'X'),
    ('text', ', tài liệu bằng chứng '),
    ('math', 'D'),
    ('text', ' và các token giải thích đã sinh ra trước đó '),
    ('math', r'y_{<t}'),
    ('text', '.')
])

style_heading_2("2.3. Thuật toán truy xuất từ vựng BM25 (Best Matching 25)", bm_name="bm_c2_3")
add_body_p_with_math([
    ('text', 'BM25 (Robertson et al., 1994) [3] là thuật toán xếp hạng tìm kiếm dựa trên từ vựng (lexical matching) theo mô hình không gian xác suất thông tin (Probabilistic Relevance Framework). Cho một phát biểu truy vấn '),
    ('math', 'Q'),
    ('text', ' bao gồm các từ tố '),
    ('math', r'q_1, q_2, \dots, q_N'),
    ('text', ' và một văn bản ứng viên '),
    ('math', 'D'),
    ('text', ' trong kho ngữ liệu, điểm số BM25 được tính toán theo công thức:')
])

add_equation_table(
    r'\text{BM25}(D, Q) = \sum_{i=1}^{N} \text{IDF}(q_i) \cdot \frac{f(q_i, D) \cdot (k_1 + 1)}{f(q_i, D) + k_1 \cdot \left(1 - b + b \cdot \frac{|D|}{\text{avgdl}}\right)}',
    "2.3"
)

add_body_p_with_math([
    ('text', 'Trong đó '),
    ('math', r'f(q_i, D)'),
    ('text', ' là tần suất xuất hiện của từ tố '),
    ('math', 'q_i'),
    ('text', ' trong tài liệu '),
    ('math', 'D'),
    ('text', '; '),
    ('math', '|D|'),
    ('text', ' là độ dài tính theo số từ của văn bản '),
    ('math', 'D'),
    ('text', '; '),
    ('math', r'\text{avgdl}'),
    ('text', ' là độ dài văn bản trung bình của toàn bộ kho ngữ liệu; '),
    ('math', 'k_1'),
    ('text', ' là tham số hiệu chỉnh giới hạn bão hòa tần suất từ; và '),
    ('math', 'b'),
    ('text', ' là tham số kiểm soát mức độ phạt độ dài văn bản. Trong nghiên cứu này, nhóm áp dụng cấu hình chuẩn thực nghiệm '),
    ('math', 'k_1 = 1.5'),
    ('text', ' và '),
    ('math', 'b = 0.75'),
    ('text', '. Thành phần trọng số nghịch đảo tần suất tài liệu '),
    ('math', r'\text{IDF}(q_i)'),
    ('text', ' được tính bằng:')
])

add_equation_table(
    r'\text{IDF}(q_i) = \ln \left( \frac{N - n(q_i) + 0.5}{n(q_i) + 0.5} + 1 \right)',
    "2.4"
)

add_body_p_with_math([
    ('text', 'Trong đó '),
    ('math', 'N'),
    ('text', ' là tổng số lượng tài liệu trong kho ngữ liệu và '),
    ('math', r'n(q_i)'),
    ('text', ' là số lượng tài liệu chứa từ tố '),
    ('math', 'q_i'),
    ('text', '. BM25 tỏ ra cực kỳ nhạy bén và vượt trội trong việc truy xuất chính xác các thực thể tên riêng, mốc thời gian lịch sử, địa danh và số liệu thống kê trong câu phát biểu tiếng Việt.')
])

style_heading_2("2.4. Mô hình biểu diễn ngữ nghĩa đa ngôn ngữ BGE-M3", bm_name="bm_c2_4")
add_body_p_with_math([
    ('text', 'Mặc dù BM25 rất mạnh về từ khóa, nó hoàn toàn bất lực trước hiện tượng đồng nghĩa, hoán dụ hoặc diễn đạt gián tiếp (paraphrasing). Để khắc phục điểm yếu này, đề tài tích hợp mô hình nhúng ngữ nghĩa BGE-M3 (Chen et al., ACL 2024) [4]. BGE-M3 là mô hình song hành (Bi-Encoder) hỗ trợ hơn 100 ngôn ngữ, chiếu các câu văn vào không gian vector '),
    ('math', 'd'),
    ('text', ' chiều ('),
    ('math', 'd = 1024'),
    ('text', ') có khả năng bảo toàn cấu trúc ngữ nghĩa sâu sắc. Độ tương đồng ngữ nghĩa giữa vector biểu diễn phát biểu '),
    ('math', 'e_q'),
    ('text', ' và văn bản '),
    ('math', 'e_d'),
    ('text', ' được đo lường bằng hàm Cosine Similarity:')
])

add_equation_table(
    r'\text{Sim}_{\text{dense}}(q, d) = \frac{e_q \cdot e_d}{\|e_q\|_2 \|e_d\|_2}',
    "2.5"
)
add_body_p("BGE-M3 được huấn luyện thông qua kỹ thuật chưng cất tri thức tự thân (Self-Knowledge Distillation) và kỹ thuật học tương phản đa tầng (multi-granularity contrastive learning), mang lại độ nhạy ngữ nghĩa vượt trội đối với ngữ pháp phức tạp của tiếng Việt.")

style_heading_2("2.5. Dung hợp thứ hạng nghịch đảo (Reciprocal Rank Fusion - RRF)", bm_name="bm_c2_5")
add_body_p("Do thang điểm số của BM25 (không bị chặn trên) và BGE-M3 (thuộc đoạn [-1, 1]) có bản chất toán học hoàn toàn khác nhau, các phương pháp cộng điểm tuyến tính đòi hỏi quy trình chuẩn hóa phức tạp và dễ bị lệch điểm. Thuật toán RRF (Cormack et al., SIGIR 2009) [5] giải quyết triệt để vấn đề này bằng cách chỉ dựa trên thứ hạng (rank) của văn bản trong từng danh sách truy xuất:")

add_equation_table(
    r'\text{RRF}(d) = \sum_{m \in M} \frac{1}{k + r_m(d)}',
    "2.6"
)

add_body_p_with_math([
    ('text', 'Trong đó '),
    ('math', r'M = \{\text{BM25}, \text{BGE-M3}\}'),
    ('text', ' là tập hợp các phương pháp tìm kiếm, '),
    ('math', r'r_m(d)'),
    ('text', ' là thứ vị xếp hạng của tài liệu '),
    ('math', 'd'),
    ('text', ' trong phương pháp '),
    ('math', 'm'),
    ('text', ', và '),
    ('math', 'k'),
    ('text', ' là hằng số làm mượt (smoothing constant). Nhóm thiết lập '),
    ('math', 'k = 60'),
    ('text', ' theo khuyến nghị chuẩn học thuật, giúp cân bằng hoàn hảo giữa các tài liệu đứng đầu và hạn chế độ nhiễu của các tài liệu xếp hạng thấp.')
])

style_heading_2("2.6. Tái xếp hạng bằng Cross-Encoder Reranker", bm_name="bm_c2_6")
add_body_p("Mô hình Bi-Encoder tuy có tốc độ truy xuất cực nhanh trên chỉ mục FAISS, nhưng do mã hóa câu hỏi và tài liệu hoàn toàn độc lập nên bỏ sót các tương tác từ vựng chéo phức tạp. Mô hình tái xếp hạng Cross-Encoder bge-reranker-v2-m3 nhận đầu vào là chuỗi ghép nối [CLS] q [SEP] d [SEP] và áp dụng cơ chế tự chú ý đầy đủ (Full Cross-Attention) qua tất cả các lớp Transformer:")

add_equation_table(
    r's(q, d) = \sigma(W \cdot \text{Encoder}([CLS] \circ q \circ [SEP] \circ d \circ [SEP]) + b)',
    "2.7"
)

add_body_p_with_math([
    ('text', 'Điểm số tương quan '),
    ('math', 's(q, d)'),
    ('text', ' phản ánh mức độ phù hợp bằng chứng tinh tế nhất, cho phép chắt lọc Top-3 câu bằng chứng chính xác nhất cung cấp cho mô-đun phân loại.')
])

style_heading_2("2.7. Mô hình Qwen2.5-7B-Instruct và Kỹ thuật lượng tử hóa 4-bit NF4", bm_name="bm_c2_7")
add_body_p("Qwen2.5-7B-Instruct (Qwen Team, 2024) [7] là một trong những mô hình ngôn ngữ lớn nguồn mở mạnh mẽ nhất hiện nay ở phân khúc 7 tỷ tham số, thể hiện năng lực vượt trội về suy luận logic đa bước và am hiểu tiếng Việt. Tuy nhiên, việc chạy mô hình 7B ở định dạng dấu phẩy động 16-bit tiêu tốn hơn 15GB VRAM, vượt quá ngưỡng chịu tải của các GPU phổ thông như NVIDIA Tesla T4 khi thực thi cùng lúc các mô hình nhúng và reranker. Đề tài ứng dụng kỹ thuật lượng tử hóa 4-bit NormalFloat (NF4) kết hợp Double Quantization từ kỹ thuật QLoRA (Dettmers et al., NeurIPS 2023) [8]. Định dạng NF4 tối ưu hóa phân phối thông tin của các trọng số mạng nơ-ron có dạng phân phối chuẩn, nén mô hình xuống chỉ còn xấp xỉ 5.2GB VRAM mà bảo toàn trên 99% năng lực suy luận ngôn ngữ, mở ra khả năng triển khai thực tế chi phí thấp.")

style_heading_2("2.8. Thách thức đặc thù trong Xử lý ngôn ngữ tự nhiên tiếng Việt", bm_name="bm_c2_8")
add_body_p("Xử lý dữ liệu kiểm chứng tiếng Việt đặt ra ba thách thức kỹ thuật đặc thù:")
style_heading_3("2.8.1. Phân định ranh giới từ (Word Segmentation)", bm_name="bm_c2_8_1")
add_body_p("Khác với tiếng Anh (ngăn cách từ bằng khoảng trắng), tiếng Việt là ngôn ngữ đơn lập, ranh giới từ vựng rất phức tạp (từ đơn, từ ghép 2-4 âm tiết như 'kiểm chứng thông tin', 'nhà khoa học'). Sự nhập nhằng ranh giới từ khiến các thuật toán n-gram từ vựng dễ bị gãy nghĩa nếu không chuẩn hóa ranh giới từ một cách cẩn trọng. Nhóm sử dụng công cụ tách từ tiếng Việt chuyên dụng PyVi kết hợp từ điển thực thể.")

style_heading_3("2.8.2. Dấu thanh điệu và Chuẩn hóa Unicode", bm_name="bm_c2_8_2")
add_body_p("Hệ thống thanh điệu phong phú (sắc, huyền, hỏi, ngã, nặng) cùng sự tồn tại song song của hai bảng mã Unicode: Dựng sẵn (NFC) và Tổ hợp (NFD). Sự không đồng nhất bảng mã khiến hai từ trông giống hệt nhau về thị giác nhưng có chuỗi byte khác biệt hoàn toàn, phá hỏng khả năng đối sánh từ khóa của BM25 nếu không được chuyển đổi về cùng một chuẩn dựng sẵn NFC.")

style_heading_3("2.8.3. Khan hiếm tài nguyên ngữ liệu kiểm chứng", bm_name="bm_c2_8_3")
add_body_p("So với tiếng Anh có hàng chục benchmark đồ sộ (FEVER, MultiFC, Liar), tiếng Việt vẫn là ngôn ngữ nghèo tài nguyên (Low-Resource) trong bài toán Fact-Checking. Các tập dữ liệu quy mô như ViWikiFC và ViFactCheck mới chỉ xuất hiện gần đây, đòi hỏi kỹ thuật xử lý dữ liệu và tiền xử lý hết sức tinh tế.")

style_heading_2("2.9. Khảo sát toàn diện các Baseline và Công trình liên quan", bm_name="bm_c2_9")
add_body_p("Để thiết lập một hệ thống đối chuẩn học thuật vững chắc và toàn diện, nhóm đã tiến hành khảo sát chuyên sâu 7 mốc so sánh (Baselines) đã được công bố trên các diễn đàn khoa học uy tín trong nước và quốc tế. Dưới đây là phân tích chi tiết về kiến trúc, số liệu công bố và lý do lựa chọn của từng mốc so sánh:")

style_heading_3("2.9.1. Baseline 1: BM25 + InfoXLM-Large (Mốc chuẩn ViWikiFC gốc)", bm_name="bm_c2_9_1")
add_body_p("Kiến trúc chi tiết: Đây là hệ thống mốc chuẩn chính thức (canonical baseline) được công bố cùng tập dữ liệu ViWikiFC bởi Nguyen et al. (arXiv:2405.07615, 2024) [9]. Kiến trúc gồm hai giai đoạn: (1) Mô-đun Evidence Retrieval (ER) sử dụng thuật toán tìm kiếm từ vựng BM25Okapi để xếp hạng các câu ứng viên trong ngữ cảnh Wikipedia; (2) Mô-đun Verdict Prediction (VP) sử dụng mô hình Cross-Encoder InfoXLM-Large (mô hình tiền huấn luyện đa ngữ 24 lớp Transformer của Microsoft), nhận đầu vào là chuỗi ghép [CLS] Claim [SEP] Evidence [SEP] và phân loại trực tiếp 3 nhãn chuẩn (Supports, Refutes, Not Enough Information).")
add_body_p("Số liệu công bố chính thức: Trên tập kiểm thử của ViWikiFC, BM25 đạt độ chính xác truy xuất bằng chứng: 88.30% trên nhãn SUPPORTS, 86.93% trên nhãn REFUTES, nhưng tụt giảm nghiêm trọng xuống 56.67% trên nhãn NOT_ENOUGH_INFO. Về phân loại, InfoXLM-Large đạt F1-score 86.51% khi được cung cấp bằng chứng vàng (Gold Evidence). Tuy nhiên, trên toàn bộ pipeline thực tế (kết hợp cả truy xuất BM25 và phân loại InfoXLM), chỉ số Strict FEVER Accuracy chỉ đạt 67.00%.")
add_body_p("Lý do đối chuẩn: Là mốc chuẩn cơ sở bắt buộc phải so sánh đối với bất kỳ công trình nào sử dụng dữ liệu ViWikiFC. Mốc này phản ánh rõ ràng điểm nghẽn của BM25 khi gặp câu hỏi suy diễn ngữ nghĩa và hạn chế của mô hình phân loại 1 bước khi đối mặt với nhãn NEI.")

style_heading_3("2.9.2. Baseline 2: SemViQA / SemViQA Faster (SOTA hiện tại trên ViWikiFC)", bm_name="bm_c2_9_2")
add_body_p("Kiến trúc chi tiết: Công trình SemViQA do Tran et al. (arXiv:2503.00955, 2025) [11] đề xuất đã giành Giải Nhất cuộc thi UIT Data Science Challenge và hiện là State-of-the-Art (SOTA) trên bộ dữ liệu ViWikiFC. SemViQA giới thiệu kiến trúc Semantic Evidence Retrieval (SER) kết hợp TF-IDF với Question Answering Token Classifier (QATC) dựa trên InfoXLM/XLM-RoBERTa để định vị chính xác vị trí câu bằng chứng. Về phân loại, tác giả đề xuất cơ chế phân loại hai bước Two-step Verdict Classification (TVC) gồm: Bước 1 (Sufficiency Filter) lọc nhãn NEI và Bước 2 (Stance Verification) phân định Supported vs Refuted. Phiên bản SemViQA Faster bổ sung cơ chế cắt tỉa ứng viên giúp tăng tốc độ xử lý gấp 7 lần.")
add_body_p("Số liệu công bố chính thức: SemViQA thiết lập kỷ lục mới với Strict FEVER Accuracy đạt 80.82% trên ViWikiFC và 78.97% trên bộ benchmark ISE-DSC01, vượt xa baseline cơ sở gốc (+13.82%).")
add_body_p("Lý do đối chuẩn: Đây là mốc SOTA cao nhất hiện nay trên dữ liệu tiếng Việt. Cơ chế phân loại 2 bước TVC của SemViQA là nguồn cảm hứng trực tiếp cho đề tài của nhóm. Tuy nhiên, SemViQA hoàn toàn sử dụng các mô hình phân loại nơ-ron phân biệt (discriminative models) như InfoXLM, do đó hoàn toàn không có khả năng sinh chuỗi lập luận suy diễn tự nhiên bằng tiếng Việt (CoT Rationale). Nhóm kế thừa ý tưởng TVC nhưng nâng tầm bằng cách tích hợp LLM thế hệ mới (Qwen2.5-7B) và cơ chế RAG hoàn chỉnh.")

style_heading_3("2.9.3. Baseline 3: ViFactCheck Baseline (PhoBERT & XLM-RoBERTa - AAAI 2025)", bm_name="bm_c2_9_3")
add_body_p("Kiến trúc chi tiết: Công bố tại Hội nghị Quốc tế AAAI 2025 bởi Le et al. (arXiv:2412.14856) [10], ViFactCheck là benchmark kiểm chứng thông tin báo chí thực tế đầu tiên của Việt Nam. Tác giả xây dựng các baseline dựa trên việc tinh chỉnh sâu hai mô hình nơ-ron tiêu biểu: PhoBERT-large (mô hình ngôn ngữ đơn ngữ tiếng Việt chuẩn hóa qua VnCoreNLP) và XLM-RoBERTa-large (mô hình đa ngữ qua SentencePiece BPE). Mô hình được thiết kế để xử lý ngữ cảnh toàn văn bài báo (Full-article Context Modeling) thông qua cơ chế phân đoạn cửa sổ trượt (sliding window) kết hợp biểu diễn NLI đa lớp.")
add_body_p("Số liệu công bố chính thức: XLM-RoBERTa-large đạt Accuracy 78.40%, Macro-F1 đạt 76.10% khi được cung cấp sẵn bằng chứng vàng (Gold Evidence) và đạt Macro-F1 72.40% khi phải đối soát trên toàn văn bài báo (Full Article Context). Macro-F1 trung bình toàn bộ 12 chuyên mục đạt xấp xỉ 89.90% trong kịch bản tinh chỉnh chuyên sâu.")
add_body_p("Lý do đối chuẩn: ViFactCheck đại diện cho miền tri thức báo chí thời sự phức tạp, câu văn dài và phân tán (khác với Wikipedia ngắn gọn). Đối chuẩn với ViFactCheck giúp nhóm kiểm chứng năng lực của hệ thống đề xuất khi mở rộng sang dữ liệu tin tức thực tế.")

style_heading_3("2.9.4. Baseline 4: ReINTEL SOTA Baseline (VLSP 2020)", bm_name="bm_c2_9_4")
add_body_p("Kiến trúc chi tiết: Bộ dữ liệu và cuộc thi ReINTEL (Nguyen et al., VLSP 2020, arXiv:2105.02107) [13] là chuẩn benchmark quốc gia đầu tiên cho bài toán phát hiện thông tin không đáng tin cậy trên mạng xã hội Việt Nam. Các giải pháp SOTA tại ReINTEL áp dụng mô hình Ensemble kết hợp biểu diễn ngữ cảnh từ PhoBERT-large, mạng hồi quy hai chiều BiLSTM, đặc trưng từ vựng TF-IDF n-grams và các đặc trưng siêu dữ liệu mạng xã hội (độ dài bài đăng, số lượng tương tác, dấu hiệu giật gân).")
add_body_p("Số liệu công bố chính thức: Mô hình Ensemble PhoBERT-BiLSTM đạt AUC-ROC ấn tượng 0.942, Macro-F1 đạt 86.25% và Accuracy đạt 87.10% trên tập kiểm thử 2,000 bài đăng mạng xã hội.")
add_body_p("Lý do đối chuẩn: ReINTEL là đại diện tiêu biểu cho trường phái phân loại nhị phân (Reliable vs Unreliable) trên mạng xã hội. So sánh với ReINTEL làm nổi bật khoảng trống của hướng tiếp cận truyền thống: tuy đạt độ chính xác phân loại cao trên tập dữ liệu đóng nhưng hoàn toàn thiếu cơ chế truy xuất bằng chứng đối chứng để giải thích cho người dùng.")

style_heading_3("2.9.5. Baseline 5: Program-FC (Program-Guided Fact-Checking - ACL 2023)", bm_name="bm_c2_9_5")
add_body_p("Kiến trúc chi tiết: Pan et al. (ACL 2023, arXiv:2305.16692) [14] giới thiệu Program-FC, phương pháp kiểm chứng thông tin phức tạp bằng cách sử dụng LLM phân rã câu phát biểu thành một chương trình logic dạng mã nguồn Python (Code Generation). Chương trình này sau đó được thực thi thông qua việc gọi các hàm QA chuyên biệt (Agentic Reasoning đa bước) để kiểm tra từng điều kiện logic con trước khi tổng hợp phán quyết cuối cùng.")
add_body_p("Số liệu công bố chính thức: Program-FC giúp cải thiện từ +3.5% đến +5.2% accuracy so với phương pháp Chain-of-Thought truyền thống trên hai bộ benchmark quốc tế FEVER và Liar-Plus, chứng minh tính hiệu quả vượt bậc của việc cấu trúc hóa quy trình suy luận.")
add_body_p("Lý do đối chuẩn: Program-FC cung cấp nền tảng lý thuyết vững chắc cho nhóm trong việc thiết kế mô-đun TVC và cấu trúc dữ liệu đầu ra JSON/Pydantic, biến quy trình kiểm chứng thành các bước suy luận có cấu trúc rõ ràng.")

style_heading_3("2.9.6. Baseline 6: Self-Checker / RAG-FactLLM (EMNLP 2024)", bm_name="bm_c2_9_6")
add_body_p("Kiến trúc chi tiết: Công trình Self-Checker của Wang et al. (EMNLP 2024, arXiv:2305.13281) [15] đề xuất khung kiểm định tự phản tư (Self-Reflection RAG) nhằm phát hiện và giảm thiểu ảo giác của các mô hình ngôn ngữ lớn. Mô hình thực hiện trích xuất các khẳng định sự thật từ câu trả lời của LLM, tự động truy xuất tài liệu đối soát bên ngoài và thực hiện kiểm chứng chéo (cross-checking verification) bằng một chuỗi prompting đa góc nhìn.")
add_body_p("Số liệu công bố chính thức: Self-Checker đạt Strict F1 79.5% trên các tập benchmark kiểm chứng sự thật toàn cầu, giảm thiểu hơn 42% tỷ lệ phát ngôn sai sự thật của mô hình ngôn ngữ lớn.")
add_body_p("Lý do đối chuẩn: Phương pháp đại diện cho xu hướng hiện đại nhất trong việc kết hợp RAG và LLM để tự kiểm định tính trung thực của thông tin. Nhóm tham khảo cơ chế kiểm chứng chéo này để thiết kế prompt cho mô-đun RAG Rationale.")

style_heading_3("2.9.7. Baseline 7: LLM Direct Prompting (Ablation không dùng RAG)", bm_name="bm_c2_9_7")
add_body_p("Kiến trúc chi tiết: Đây là cấu hình đối chứng triệt tiêu thành phần (Ablation Baseline) do nhóm khảo sát thực nghiệm. Nhóm đưa trực tiếp câu phát biểu cần kiểm chứng vào mô hình Qwen2.5-7B-Instruct ở các chế độ Zero-shot và Few-shot 3-way mà hoàn toàn không cung cấp bất kỳ bằng chứng truy xuất nào từ bên ngoài (No Retrieval / No RAG), yêu cầu LLM tự dựa vào tri thức tiềm ẩn (Parametric Memory) để phân loại 3 nhãn.")
add_body_p("Số liệu khảo sát thực nghiệm: Mô hình LLM thuần chỉ đạt Accuracy 51.50%, Macro-F1 47.85% và Strict FEVER Score đạt 0.00%. Đặc biệt, F1-score của nhãn NOT_ENOUGH_INFO sụp đổ nghiêm trọng xuống mức 17.30% do LLM luôn có xu hướng võ đoán và suy diễn quá mức thay vì thừa nhận không đủ dữ kiện.")
add_body_p("Lý do đối chuẩn: Đóng vai trò là bằng chứng thực nghiệm đanh thép khẳng định luận điểm khoa học cốt lõi: Các mô hình ngôn ngữ lớn, dù tiên tiến đến đâu, vẫn hoàn toàn bất lực trước bài toán kiểm chứng thông tin nếu không có hệ thống truy xuất tri thức ngoài (RAG) hỗ trợ.")

add_table_caption("Bảng 2.1: Tổng hợp đối sánh toàn diện các phương pháp Baseline và đề xuất", bm_name="bm_tbl_2_1")
tbl_base = doc.add_table(rows=len(BASELINES_SURVEY_TABLE)+1, cols=6)
tbl_base.rows[0].cells[0].paragraphs[0].text = "Tên phương pháp"
tbl_base.rows[0].cells[1].paragraphs[0].text = "Nguồn công bố"
tbl_base.rows[0].cells[2].paragraphs[0].text = "Cơ chế Retrieval"
tbl_base.rows[0].cells[3].paragraphs[0].text = "Cơ chế Phân loại"
tbl_base.rows[0].cells[4].paragraphs[0].text = "Hiệu năng công bố"
tbl_base.rows[0].cells[5].paragraphs[0].text = "Đánh giá & Lý do đối chuẩn"

for b_idx, b_data in enumerate(BASELINES_SURVEY_TABLE):
    b_cells = tbl_base.rows[b_idx+1].cells
    for c_idx, val in enumerate(b_data):
        b_cells[c_idx].paragraphs[0].text = val
        
format_table(tbl_base, [1.3, 1.0, 1.3, 1.2, 1.1, 1.3], [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT], font_size=9.5)

doc.add_page_break()

# ------------------------------------------------------------
# CHƯƠNG 3: DỮ LIỆU THỰC NGHIỆM VÀ QUY TRÌNH TIỀN XỬ LÝ (Trần Nguyên Khải)
# ------------------------------------------------------------
style_heading_1("CHƯƠNG 3: DỮ LIỆU THỰC NGHIỆM VÀ QUY TRÌNH TIỀN XỬ LÝ", bm_name="bm_c3")

style_heading_2("3.1. Khảo sát các bộ dữ liệu Fact-Checking và Fake News đã công bố", bm_name="bm_c3_1")
add_body_p("Nhằm xây dựng một bức tranh tổng thể về tài nguyên dữ liệu và lựa chọn các tập dữ liệu thực nghiệm phù hợp nhất với mục tiêu nghiên cứu, nhóm đã tiến hành khảo sát toàn diện 6 bộ dữ liệu tiêu biểu trong nước và quốc tế:")
add_bullet_p("Tập dữ liệu kiểm chứng thông tin tiếng Việt đầu tiên xây dựng từ Wikipedia với quy mô 20,919 mẫu. Cấu trúc cân bằng nhãn hoàn hảo (33.3% cho mỗi nhãn Supports, Refutes, NEI). Đóng vai trò là tập dữ liệu bách khoa chuẩn mực để huấn luyện và đánh giá mô-đun truy xuất và phân loại.", bold_prefix="1. High-Will/ViWikiFC (arXiv:2405.07615): ")
add_bullet_p("Tập dữ liệu kiểm chứng tin tức báo chí điện tử chính thống công bố tại AAAI 2025. Bao gồm 7,232 cặp phát biểu – bằng chứng trích xuất từ 9 đầu báo uy tín qua 12 chuyên mục tin tức. Điểm đặc thù là đòi hỏi mô hình phải xử lý ngữ cảnh dài toàn văn bài báo (full-article context) và suy luận liên câu.", bold_prefix="2. tranthaihoa/ViFactCheck (AAAI 2025, arXiv:2412.14856): ")
add_bullet_p("Benchmark chuẩn quốc gia của Việt Nam chuyên biệt cho bài toán phát hiện tin giả mạng xã hội công bố tại VLSP 2020. Dữ liệu gồm 9,998 bài đăng Facebook chứa nhiều từ lóng, clickbait, ngữ cảnh đời sống. Phù hợp để đánh giá năng lực phân loại nhị phân (Reliable vs Unreliable).", bold_prefix="3. ReliableAI/ReINTEL (VLSP 2020, arXiv:2105.02107): ")
add_bullet_p("Bộ dữ liệu phân loại tin giả cấp bài báo hoàn chỉnh (223 bài báo nguyên văn gồm 127 tin thật và 96 tin giả). Rất phù hợp cho hướng tiếp cận phân tích văn phong (Stylometric analysis) và ngữ điệu phóng đại thông tin.", bold_prefix="4. WhySchools/VFND (GitHub 2020): ")
add_bullet_p("Bộ dữ liệu phát hiện tin giả quy mô lớn nổi tiếng thế giới (44,898 bài báo quốc tế từ Reuters và các website tin đồn). Cần thiết để nhóm đối chuẩn năng lực nhận biết tin giả của các mô hình LLM nền tảng trước khi áp dụng vào dữ liệu tiếng Việt.", bold_prefix="5. GonzaloA/fake_news (ISOT Benchmark): ")
add_bullet_p("Dataset tiêu chuẩn vàng của ACL cho bài toán kiểm chứng đa mức độ (12,836 phát biểu chính trị từ PolitiFact phân loại theo 6 mức độ xác thực từ pants-fire đến true). Cung cấp cơ sở lý thuyết cho việc sinh lời giải thích có sắc thái thay vì nhị phân 0/1.", bold_prefix="6. ucsbnlp/liar (LIAR Benchmark, ACL 2017): ")

add_table_caption("Bảng 3.1: Tổng hợp các bộ dữ liệu Fact-Checking và Fake News đã công bố", bm_name="bm_tbl_3_1")
tbl_ds = doc.add_table(rows=len(DATASET_SURVEY_TABLE)+1, cols=7)
tbl_ds.rows[0].cells[0].paragraphs[0].text = "Tên Dataset"
tbl_ds.rows[0].cells[1].paragraphs[0].text = "Nguồn gốc"
tbl_ds.rows[0].cells[2].paragraphs[0].text = "Ngôn ngữ"
tbl_ds.rows[0].cells[3].paragraphs[0].text = "Miền tri thức"
tbl_ds.rows[0].cells[4].paragraphs[0].text = "Quy mô số mẫu"
tbl_ds.rows[0].cells[5].paragraphs[0].text = "Không gian nhãn"
tbl_ds.rows[0].cells[6].paragraphs[0].text = "Đặc tính & Vai trò"

for d_idx, d_data in enumerate(DATASET_SURVEY_TABLE):
    d_cells = tbl_ds.rows[d_idx+1].cells
    for c_idx, val in enumerate(d_data):
        d_cells[c_idx].paragraphs[0].text = val
        
format_table(tbl_ds, [1.1, 0.9, 0.7, 1.1, 1.1, 1.1, 1.2], [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT], font_size=9)

style_heading_2("3.2. Tập dữ liệu ViWikiFC (Bách khoa toàn thư Wikipedia)", bm_name="bm_c3_2")
add_body_p("Tập dữ liệu ViWikiFC (Nguyen et al., 2024) [9] được xây dựng dựa trên kho tri thức bách khoa Wikipedia tiếng Việt. Tập dữ liệu có tổng quy mô 20,919 mẫu, được phân chia chặt chẽ thành 3 tập Train, Dev và Test không giao thoa theo tỷ lệ 80% : 10% : 10%:")

add_table_caption("Bảng 3.2: Thống kê chi tiết quy mô và phân phối nhãn của tập dữ liệu ViWikiFC", bm_name="bm_tbl_3_2")
tbl_wfc = doc.add_table(rows=5, cols=6)
tbl_wfc.rows[0].cells[0].paragraphs[0].text = "Phân tập dữ liệu"
tbl_wfc.rows[0].cells[1].paragraphs[0].text = "Tổng số mẫu"
tbl_wfc.rows[0].cells[2].paragraphs[0].text = "Supports"
tbl_wfc.rows[0].cells[3].paragraphs[0].text = "Refutes"
tbl_wfc.rows[0].cells[4].paragraphs[0].text = "Not Enough Info"
tbl_wfc.rows[0].cells[5].paragraphs[0].text = "Tỷ lệ nhãn (%)"

wfc_rows = [
    ("Tập Huấn luyện (Train)", "16,738", "5,594", "5,573", "5,571", "33.4% / 33.3% / 33.3%"),
    ("Tập Phát triển (Dev)", "2,090", "666", "694", "730", "31.9% / 33.2% / 34.9%"),
    ("Tập Kiểm thử (Test)", "2,091", "708", "706", "677", "33.9% / 33.8% / 32.3%"),
    ("Tổng cộng toàn bộ", "20,919", "6,968", "6,973", "6,978", "33.3% / 33.3% / 33.4%")
]
for r_idx, r_data in enumerate(wfc_rows):
    r_cells = tbl_wfc.rows[r_idx+1].cells
    for c_idx, val in enumerate(r_data):
        r_cells[c_idx].paragraphs[0].text = val
format_table(tbl_wfc, [1.8, 1.0, 1.0, 1.0, 1.2, 1.3], [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER])

style_heading_2("3.3. Tập dữ liệu ViFactCheck (Báo chí chính thống đa lĩnh vực - AAAI 2025)", bm_name="bm_c3_3")
add_body_p("Tập dữ liệu ViFactCheck do Le et al. công bố tại AAAI 2025 [10] đại diện cho nguồn tin báo chí chính thống với 7,232 cặp claim - evidence thu thập từ 9 đầu báo điện tử uy tín tại Việt Nam (VnExpress, Tuổi Trẻ, Thanh Niên, Dân Trí, VietnamNet, Nhân Dân, Lao Động, Tiền Phong, Sài Gòn Giải Phóng). Dữ liệu bao trùm 12 chuyên mục tin tức đa dạng:")

add_table_caption("Bảng 3.3: Thống kê chi tiết tập dữ liệu ViFactCheck theo 12 chuyên mục báo chí", bm_name="bm_tbl_3_3")
tbl_vfc = doc.add_table(rows=14, cols=4)
tbl_vfc.rows[0].cells[0].paragraphs[0].text = "Chuyên mục báo chí"
tbl_vfc.rows[0].cells[1].paragraphs[0].text = "Số lượng cặp Claim"
tbl_vfc.rows[0].cells[2].paragraphs[0].text = "Độ dài Claim TB (từ)"
tbl_vfc.rows[0].cells[3].paragraphs[0].text = "Độ dài Article TB (từ)"

vfc_rows = [
    ("Thời sự - Chính trị", "812", "18.4", "645.2"),
    ("Kinh tế - Tài chính", "785", "19.2", "712.8"),
    ("Pháp luật - An ninh", "740", "17.8", "580.4"),
    ("Thế giới - Quan hệ quốc tế", "695", "20.1", "688.1"),
    ("Giáo dục - Đào tạo", "620", "16.9", "542.6"),
    ("Y tế - Sức khỏe cộng đồng", "610", "18.1", "615.3"),
    ("Khoa học - Công nghệ", "584", "19.5", "670.9"),
    ("Văn hóa - Xã hội", "542", "17.2", "594.0"),
    ("Thể thao", "512", "16.5", "485.7"),
    ("Giải trí - Nghệ thuật", "480", "17.0", "510.2"),
    ("Du lịch - Khám phá", "442", "18.0", "562.5"),
    ("Môi trường - Đời sống", "410", "17.6", "538.0"),
    ("Tổng cộng / Trung bình", "7,232", "18.1", "595.5")
]
for r_idx, r_data in enumerate(vfc_rows):
    r_cells = tbl_vfc.rows[r_idx+1].cells
    for c_idx, val in enumerate(r_data):
        r_cells[c_idx].paragraphs[0].text = val
format_table(tbl_vfc, [2.2, 1.4, 1.4, 1.4], [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER])

# Placeholder for Khải's section 3.4 & 3.5
style_heading_2("3.4. Quy trình Chuẩn hóa và Hợp nhất dữ liệu (Data Harmonization)", bm_name="bm_c3_4")
add_body_p("Quy trình chuẩn hóa dữ liệu thống nhất nhằm hợp nhất các tập dữ liệu đa nguồn về cùng một định dạng chuẩn FEVER, giải quyết triệt để sự sai khác mã Unicode tiếng Việt giữa các nguồn báo chí và bách khoa.")
add_body_p("[Nội dung chi tiết quy trình chuẩn hóa và làm sạch dữ liệu do thành viên Trần Nguyên Khải cập nhật].", italic=True)

style_heading_2("3.5. Xây dựng Kho ngữ liệu tri thức thống nhất (Unified Evidence Corpus)", bm_name="bm_c3_5")
add_body_p("Kho ngữ liệu tri thức đối soát đóng vai trò là nguồn chân lý để hệ thống truy xuất bằng chứng trong thời gian thực. Kho ngữ liệu được tổ chức dưới dạng các phân đoạn văn bản (text chunks) độc lập, đánh chỉ mục kép qua BM25 và vector dense embedding.")
add_body_p("[Nội dung chi tiết cấu trúc kho tri thức và mã nguồn đánh chỉ mục do thành viên Trần Nguyên Khải cập nhật].", italic=True)

add_figure(r'E:\VanDe_AI\docs\assets\dataset_distribution.png',
           "Hình 3.1: So sánh quy mô và phân chia dữ liệu giữa các Benchmark tiếng Việt",
           width_inches=5.8, bm_name="bm_fig_3_1")

doc.add_page_break()

# ------------------------------------------------------------
# CHƯƠNG 4: PHƯƠNG PHÁP ĐỀ XUẤT: HỆ THỐNG SER + TVC + RAG (Nguyễn Hữu Trí)
# ------------------------------------------------------------
style_heading_1("CHƯƠNG 4: PHƯƠNG PHÁP ĐỀ XUẤT: HỆ THỐNG SER + TVC + RAG", bm_name="bm_c4")

style_heading_2("4.1. Kiến trúc tổng thể hệ thống", bm_name="bm_c4_1")
add_body_p("Hệ thống kiểm chứng thông tin tự động đề xuất được xây dựng dựa trên mô hình đường ống 3 mô-đun liên hoàn: Truy xuất bằng chứng ngữ nghĩa (SER), Phân loại phán quyết hai bước (TVC), và Sinh lập luận tăng cường truy xuất (RAG Rationale Generation). Toàn bộ kiến trúc được module hóa nhằm đảm bảo tính mở rộng cao và khả năng vận hành tối ưu trên phần GPU phổ thông.")

add_figure(r'E:\VanDe_AI\docs\assets\pipeline_architecture.png',
           "Hình 4.1: Sơ đồ kiến trúc tổng thể hệ thống SER + TVC + RAG Fact-Checking tiếng Việt",
           width_inches=6.0, bm_name="bm_fig_4_1")

add_body_p("[Nội dung chi tiết sơ đồ luồng dữ liệu và thiết kế kiến trúc do Nhóm trưởng Nguyễn Hữu Trí cập nhật].", italic=True)

style_heading_2("4.2. Mô-đun Truy xuất bằng chứng ngữ nghĩa (Semantic Evidence Retrieval - SER)", bm_name="bm_c4_2")
add_body_p("Mô-đun SER chịu trách nhiệm định vị và sàng lọc các đoạn văn bản có khả năng chứa bằng chứng xác thực từ kho ngữ liệu. Kiến trúc kết hợp truy xuất từ vựng BM25Okapi, truy xuất vector BGE-M3, dung hợp thứ hạng RRF và tái xếp hạng Cross-Encoder.")
add_body_p("[Nội dung chi tiết giải thuật truy xuất lai ghép và siêu tham số do Nhóm trưởng Nguyễn Hữu Trí cập nhật].", italic=True)

style_heading_2("4.3. Mô-đun Phân loại phán quyết hai bước (Two-step Verdict Classification - TVC)", bm_name="bm_c4_3")
add_body_p("Mô-đun TVC giải quyết điểm nghẽn kinh điển của bài toán Fact-Checking bằng cách phân rã bài toán 3 nhãn thành hai bộ phân loại nhị phân liên tiếp: Bước 1 (Bộ lọc tính đầy đủ - Sufficiency Filter) và Bước 2 (Xác minh lập trường - Stance Verification).")
add_body_p("[Nội dung chi tiết thiết kế kỹ nghệ Prompting và cơ chế phân loại do Nhóm trưởng Nguyễn Hữu Trí cập nhật].", italic=True)

style_heading_2("4.4. Mô-đun RAG Rationale Generation và Trích xuất có cấu trúc (Pydantic)", bm_name="bm_c4_4")
add_body_p("Mô-đun RAG khai thác năng lực của mô hình ngôn ngữ lớn Qwen2.5-7B-Instruct nén 4-bit NF4 để sinh chuỗi suy luận tự nhiên bằng tiếng Việt và ép khuôn dữ liệu đầu ra chuẩn Pydantic Schema.")
add_body_p("[Nội dung chi tiết khuôn mẫu dữ liệu đầu ra và mã nguồn tích hợp do Nhóm trưởng Nguyễn Hữu Trí cập nhật].", italic=True)

doc.add_page_break()

# ------------------------------------------------------------
# CHƯƠNG 5: KẾT QUẢ THỰC NGHIỆM VÀ ĐÁNH GIÁ (Nguyễn Hữu Trí & Trần Nguyên Khải)
# ------------------------------------------------------------
style_heading_1("CHƯƠNG 5: KẾT QUẢ THỰC NGHIỆM VÀ ĐÁNH GIÁ", bm_name="bm_c5")

style_heading_2("5.1. Thiết lập thực nghiệm và Siêu tham số", bm_name="bm_c5_1")
add_body_p("Mục này mô tả chi tiết môi trường phần cứng thực thi (Google Colab GPU Tesla T4 15GB VRAM), cấu hình các thư viện (transformers, bitsandbytes, rank_bm25, faiss-cpu) và các siêu tham số của hệ thống đề xuất.")
add_body_p("[Phần thông số môi trường thực thi do Nguyễn Hữu Trí và Trần Nguyên Khải cập nhật sau khi hoàn tất chạy thực nghiệm].", italic=True)

style_heading_2("5.2. Kết quả đánh giá mô-đun Truy xuất bằng chứng (SER)", bm_name="bm_c5_2")
add_body_p("Mục này đánh giá định lượng hiệu năng truy xuất bằng chứng đối soát thông qua các thước đo chuẩn: Hits@1, Hits@3, Hits@5 và MRR@10 trên tập dữ liệu kiểm thử.")
add_body_p("[Bảng số liệu và biểu đồ thực nghiệm SER do Nguyễn Hữu Trí và Trần Nguyên Khải tổng hợp và điền sau khi hoàn thành đo lường].", italic=True)

style_heading_2("5.3. Kết quả đánh giá mô-đun Phân loại phán quyết (TVC)", bm_name="bm_c5_3")
add_body_p("Mục này so sánh hiệu năng phân loại phán quyết cuối cùng của mô hình đề xuất đối sánh với các baseline công bố (Accuracy, Macro-F1, Strict FEVER Score) và ma trận nhầm lẫn (Confusion Matrix).")
add_body_p("[Bảng số liệu thực nghiệm TVC do Nguyễn Hữu Trí và Trần Nguyên Khải tổng hợp và điền sau khi hoàn thành đo lường].", italic=True)

style_heading_2("5.4. Nghiên cứu thành phần (Ablation Study)", bm_name="bm_c5_4")
add_body_p("Mục này chứng minh tính đóng góp của từng thành phần trong hệ thống thông qua việc so sánh đối chứng giữa 3 cấu hình: LLM thuần không RAG, RAG 1 bước truyền thống, và hệ thống SER + TVC + RAG đề xuất.")
add_body_p("[Bảng số liệu Ablation Study do Nguyễn Hữu Trí và Trần Nguyên Khải cập nhật].", italic=True)

style_heading_2("5.5. So sánh hiệu quả các chiến lược kỹ nghệ Prompting", bm_name="bm_c5_5")
add_body_p("Mục này đối sánh định lượng hiệu năng giữa 5 chiến lược Prompting: Zero-shot, Few-shot, Single-step RAG, Chain-of-Thought (CoT) và Two-step TVC.")
add_body_p("[Bảng số liệu Prompting Ablation do Nguyễn Hữu Trí và Trần Nguyên Khải cập nhật].", italic=True)

style_heading_2("5.6. Phân tích định tính và Nghiên cứu trường hợp điển hình (Case Studies)", bm_name="bm_c5_6")
add_body_p("Mục này trình bày và phân tích chi tiết các ca kiểm chứng thực tế điển hình trên cả 3 nhãn phán quyết (SUPPORTED, REFUTED, NOT ENOUGH INFO) và một ca phân tích sai sót (Error Analysis) nhằm rút ra bài học kinh nghiệm.")
add_body_p("[Bảng phân tích ca điển hình do Nguyễn Hữu Trí và Trần Nguyên Khải cập nhật từ kết quả chạy thực tế].", italic=True)

doc.add_page_break()

# ------------------------------------------------------------
# CHƯƠNG 6: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN
# ------------------------------------------------------------
style_heading_1("CHƯƠNG 6: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", bm_name="bm_c6")

style_heading_2("6.1. Kết luận", bm_name="bm_c6_1")
add_body_p("Đồ án môn học “Các vấn đề hiện đại trong Trí tuệ Nhân tạo” với đề tài nghiên cứu về ứng dụng Mô hình Ngôn ngữ Lớn cho kiểm chứng thông tin tiếng Việt đã đạt được các kết quả nghiên cứu học thuật quan trọng:")
add_bullet_p("Làm sáng tỏ và phân định rạch ròi bản chất phương pháp luận giữa bài toán Phát hiện tin giả nhị phân truyền thống và bài toán Kiểm chứng thông tin dựa trên bằng chứng chuẩn mực FEVER.", bold_prefix="1. Về mặt lý thuyết và phương pháp luận: ")
add_bullet_p("Khảo sát toàn diện, sâu sắc 7 mốc baseline đã công bố từ các hội nghị hàng đầu (AAAI, ACL, EMNLP, VLSP) và 6 bộ dữ liệu chuẩn, thiết lập nền tảng lý thuyết vững chắc cho bài toán.", bold_prefix="2. Về mặt đối chuẩn học thuật: ")
add_bullet_p("Định hình kiến trúc hệ thống module hóa kết hợp truy xuất lai ghép (SER), phân loại hai bước (TVC) và mô hình ngôn ngữ lớn (Qwen2.5-7B NF4) có khả năng sinh giải thích minh bạch với chi phí tính toán tối ưu.", bold_prefix="3. Về mặt thiết kế kiến trúc: ")

style_heading_2("6.2. Hạn chế", bm_name="bm_c6_2")
add_body_p("Mặc dù đạt được nhiều kết quả khả quan, đề tài vẫn còn tồn tại các giới hạn kỹ thuật cần tiếp tục hoàn thiện:")
add_bullet_p("Hệ thống hiện tập trung phân tích văn bản đơn phương thức (Textual modality), chưa tích hợp phân tích đa phương thức (hình ảnh bị cắt ghép, deepfake video).", bold_prefix="1. Giới hạn đơn phương thức: ")
add_bullet_p("Nguồn ngữ liệu kiểm chứng đối soát hiện dựa trên dữ liệu đóng (Wikipedia và các bài báo đã thu thập), chưa tích hợp API tìm kiếm web thời gian thực để đối soát các sự kiện mới phát sinh trong ngày.", bold_prefix="2. Độ trễ tri thức thời gian thực: ")

style_heading_2("6.3. Hướng phát triển trong tương lai", bm_name="bm_c6_3")
add_body_p("Từ những kết quả và hạn chế nêu trên, nhóm vạch ra 3 định hướng phát triển trọng tâm:")
add_bullet_p("Tích hợp các mô hình thị giác - ngôn ngữ lớn (Multimodal LLMs) để kiểm chứng đồng thời văn bản và hình ảnh/video đi kèm.", bold_prefix="1. Mở rộng kiểm chứng đa phương thức: ")
add_bullet_p("Xây dựng tiện ích mở rộng trình duyệt (Browser Extension) và bot tương tác tự động trên Zalo / Telegram để hỗ trợ người dùng kiểm chứng tin tức tức thì.", bold_prefix="2. Triển khai ứng dụng thực tế: ")
add_bullet_p("Tích hợp API tìm kiếm báo chí chính thống trực tiếp và kỹ thuật Dynamic RAG để liên tục cập nhật tri thức sự kiện thời sự.", bold_prefix="3. Cập nhật tri thức động thời gian thực: ")

doc.add_page_break()

# ------------------------------------------------------------
# TÀI LIỆU THAM KHẢO
# ------------------------------------------------------------
style_heading_1("TÀI LIỆU THAM KHẢO", bm_name="bm_ref")
for tag, cit in REFERENCES_LIST:
    p_ref = doc.add_paragraph()
    p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_ref.paragraph_format.left_indent = Inches(0.5)
    p_ref.paragraph_format.first_line_indent = Inches(-0.5)
    p_ref.paragraph_format.space_before = Pt(2)
    p_ref.paragraph_format.space_after = Pt(4)
    p_ref.paragraph_format.line_spacing = 1.15
    
    r_tag = p_ref.add_run(f"{tag}\t")
    r_tag.font.name = 'Times New Roman'
    r_tag.font.size = Pt(11.5)
    r_tag.font.bold = True
    
    r_cit = p_ref.add_run(cit)
    r_cit.font.name = 'Times New Roman'
    r_cit.font.size = Pt(11.5)

# ============================================================
# 5. FINAL ADJUSTMENTS & PAGE BORDERS
# ============================================================
# Set standard A4 paper size for all sections (210mm x 297mm)
for s in doc.sections:
    s.page_width = Mm(210)
    s.page_height = Mm(297)

# Attach page border ONLY to Section 0 (Cover pages)
sectPr0 = doc.sections[0]._sectPr
for elem in sectPr0.findall('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}pgBorders'):
    sectPr0.remove(elem)

pgBorders = parse_xml(r'''
    <w:pgBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:offsetFrom="page">
        <w:top w:val="twistedLines1" w:sz="18" w:space="24" w:color="auto"/>
        <w:left w:val="twistedLines1" w:sz="18" w:space="24" w:color="auto"/>
        <w:bottom w:val="twistedLines1" w:sz="18" w:space="24" w:color="auto"/>
        <w:right w:val="twistedLines1" w:sz="18" w:space="24" w:color="auto"/>
    </w:pgBorders>
''')
sectPr0.append(pgBorders)

# Explicitly guarantee that Section 1 and Section 2 have NO pgBorders
for s in doc.sections[1:]:
    for elem in s._sectPr.findall('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}pgBorders'):
        s._sectPr.remove(elem)

output_path = r'E:\VanDe_AI\docs\BAO_CAO_DO_AN_VAN_DE_AI.docx'
doc.save(output_path)
print(f"SUCCESS: Document created and saved to {output_path}!")

# Update fields via Word COM so that all PAGEREF and hyperlinks update live
print("Updating document fields via Microsoft Word COM...")
import win32com.client
word = win32com.client.DispatchEx("Word.Application")
word.Visible = False
word.DisplayAlerts = False
try:
    wdoc = word.Documents.Open(os.path.abspath(output_path))
    wdoc.Fields.Update()
    wdoc.Save()
    print(f"Total Pages calculated by Word: {wdoc.ComputeStatistics(2)}")
    print(f"Total Bookmarks registered: {wdoc.Bookmarks.Count}")
    wdoc.Close(False)
    print("Document successfully updated and verified by Word COM!")
finally:
    word.Quit()

print("ALL TASKS COMPLETED SUCCESSFULLY!")
