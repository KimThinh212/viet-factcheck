# -*- coding: utf-8 -*-
"""
Script to generate Loi_thuyet_trinh_VanDe_AI_TienDo.docx
Following the exact format and tone of E:\ComputerVision\Loi_thuyet_trinh_VisionMamba_KAN.docx
Based on HUIT_TinGiaLLM_TienDo.pptx (28 slides) and TinGiaLLM_HoanChinh.docx
Expanded by 20% to 50% with comprehensive technical depth, clear Input/Output, formulas, and empirical data.
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import PP_ALIGN
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUTPUT_PATH_DOCS = r'E:\VanDe_AI\docs\Loi_thuyet_trinh_VanDe_AI_TienDo.docx'
OUTPUT_PATH_ROOT = r'E:\VanDe_AI\Loi_thuyet_trinh_VanDe_AI_TienDo.docx'

doc = docx.Document()

# Set margins matching Loi_thuyet_trinh_VisionMamba_KAN.docx
section = doc.sections[0]
section.top_margin = Inches(0.70)
section.bottom_margin = Inches(0.70)
section.left_margin = Inches(0.85)
section.right_margin = Inches(0.85)

# Configure Styles
style_normal = doc.styles['Normal']
style_normal.font.name = 'Times New Roman'
style_normal.font.size = Pt(13)
style_normal.font.color.rgb = RGBColor(0, 0, 0)
style_normal.paragraph_format.line_spacing = 1.15
style_normal.paragraph_format.space_after = Pt(6)

style_h2 = doc.styles['Heading 2']
style_h2.font.name = 'Times New Roman'
style_h2.font.size = Pt(14)
style_h2.font.bold = True
style_h2.font.color.rgb = RGBColor(20, 35, 60) # Deep Navy
style_h2.paragraph_format.space_before = Pt(12)
style_h2.paragraph_format.space_after = Pt(4)
style_h2.paragraph_format.keep_with_next = True

# Add Header Title & Subtitle
p_title = doc.add_paragraph('Lời thuyết trình', style='Title')
p_title.runs[0].font.name = 'Times New Roman'
p_title.runs[0].font.size = Pt(23)
p_title.runs[0].font.bold = True
p_title.runs[0].font.color.rgb = RGBColor(20, 35, 60)
p_title.paragraph_format.space_after = Pt(2)

p_sub = doc.add_paragraph('Mô hình ngôn ngữ lớn cho phát hiện tin giả và kiểm chứng thông tin tiếng Việt', style='Subtitle')
p_sub.runs[0].font.name = 'Times New Roman'
p_sub.runs[0].font.size = Pt(16)
p_sub.runs[0].font.bold = True
p_sub.runs[0].font.color.rgb = RGBColor(0, 150, 180) # Teal
p_sub.paragraph_format.space_after = Pt(8)

p_intro1 = doc.add_paragraph('Thuyết trình Báo cáo tiến độ đề tài môn học Các vấn đề hiện đại trong Trí tuệ Nhân tạo.')
p_intro1.paragraph_format.space_after = Pt(4)

p_intro2 = doc.add_paragraph(
    'Nội dung đọc theo thứ tự 28 slide của bài báo cáo tiến độ (tệp HUIT_TinGiaLLM_TienDo.pptx). '
    'Lời thoại được biên soạn chi tiết và mở rộng chiều sâu kỹ thuật từ 20% đến 50% so với phần ghi chú tóm tắt trên slide, '
    'được tối ưu hóa cho thời lượng thuyết trình khoảng 25 phút. Nội dung tập trung giải thích rõ ràng bản chất khoa học của bài toán kiểm chứng thông tin, '
    'quy cách Input và Output chuẩn hóa theo lược đồ Pydantic JSON, phân tích chuyên sâu 2 bộ benchmark ViWikiFC và ViFactCheck (AAAI 2025), '
    'nguyên lý hoạt động từng bước của đường ống SER + TVC + RAG, cùng việc công bố trung thực số liệu thực nghiệm vòng 1 trên 3.538 mẫu test '
    'và các giải pháp kỹ nghệ Prompting v2 đang triển khai.'
)
p_intro2.paragraph_format.space_after = Pt(14)

def add_slide_section(slide_title, paragraphs):
    p_h = doc.add_paragraph(slide_title, style='Heading 2')
    for text in paragraphs:
        p = doc.add_paragraph(text, style='Normal')
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(6)

print("Scaffold initialized. Writing slide scripts...")
