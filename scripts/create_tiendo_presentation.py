# -*- coding: utf-8 -*-
"""
Full generation script for TinGiaLLM_TienDo.pptx
Generates 28 high-quality, comprehensive progress report slides.
"""

import os
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

OUTPUT_PPTX = r'E:\VanDe_AI\docs\TinGiaLLM_TienDo.pptx'

# Colors
NAVY = RGBColor(20, 35, 60)         # #14233c
TEAL = RGBColor(0, 150, 180)        # #0096b4
ACCENT_BLUE = RGBColor(24, 76, 120) # #184c78
DARK_GRAY = RGBColor(30, 41, 59)    # #1e293b
MUTED_GRAY = RGBColor(100, 116, 139)# #64748b
LIGHT_BG = RGBColor(248, 250, 252)  # #f8fafc
BORDER_COL = RGBColor(226, 232, 240)# #e2e8f0
WHITE = RGBColor(255, 255, 255)

# Status colors
GREEN_BG = RGBColor(236, 253, 245)
GREEN_TEXT = RGBColor(16, 149, 93)
RED_BG = RGBColor(254, 242, 242)
RED_TEXT = RGBColor(220, 38, 38)
AMBER_BG = RGBColor(254, 243, 199)
AMBER_TEXT = RGBColor(217, 119, 6)

prs = pptx.Presentation()
prs.slide_width = Inches(10.0)
prs.slide_height = Inches(5.625)
blank_layout = prs.slide_layouts[6]

def add_card(slide, left, top, width, height, bg_color=LIGHT_BG, border_color=BORDER_COL):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1.0)
    else:
        shape.line.fill.background()
    return shape

def add_header(slide, title_text, category_text=None, slide_num=None):
    if category_text:
        cat_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.20), Inches(8.5), Inches(0.28))
        tf_c = cat_box.text_frame
        tf_c.word_wrap = True
        tf_c.margin_left = tf_c.margin_top = tf_c.margin_right = tf_c.margin_bottom = 0
        p_c = tf_c.paragraphs[0]
        p_c.text = category_text.upper()
        p_c.font.size = Pt(9.5)
        p_c.font.bold = True
        p_c.font.color.rgb = TEAL
    
    t_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.45), Inches(8.8), Inches(0.55))
    tf_t = t_box.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
    p_t = tf_t.paragraphs[0]
    p_t.text = title_text
    p_t.font.name = 'Cambria'
    p_t.font.size = Pt(18)
    p_t.font.bold = True
    p_t.font.color.rgb = NAVY
    
    if slide_num is not None:
        sn_box = slide.shapes.add_textbox(Inches(9.1), Inches(5.25), Inches(0.6), Inches(0.25))
        tf_s = sn_box.text_frame
        tf_s.margin_left = tf_s.margin_top = tf_s.margin_right = tf_s.margin_bottom = 0
        p_s = tf_s.paragraphs[0]
        p_s.text = f"{slide_num}"
        p_s.alignment = PP_ALIGN.RIGHT
        p_s.font.size = Pt(10)
        p_s.font.color.rgb = MUTED_GRAY

def add_badge(slide, left, top, width, height, text, bg_color, text_color):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    shape.line.fill.background()
    tf = shape.text_frame
    tf.word_wrap = False
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = PP_ALIGN.CENTER
    p.font.size = Pt(9)
    p.font.bold = True
    p.font.color.rgb = text_color
    return shape

def add_image_fit(slide, img_path, left, top, max_w, max_h):
    if not os.path.exists(img_path):
        return None
    try:
        im = Image.open(img_path)
        w, h = im.size
        aspect = w / h
        box_aspect = max_w / max_h
        if aspect > box_aspect:
            final_w = max_w
            final_h = max_w / aspect
        else:
            final_h = max_h
            final_w = max_h * aspect
        
        final_left = left + (max_w - final_w) / 2
        final_top = top + (max_h - final_h) / 2
        pic = slide.shapes.add_picture(img_path, Inches(final_left), Inches(final_top), width=Inches(final_w), height=Inches(final_h))
        return pic
    except Exception as e:
        print(f"Error adding image {img_path}: {e}")
        return None

def create_table(slide, left, top, width, height, headers, rows_data, col_widths=None):
    num_rows = len(rows_data) + 1
    num_cols = len(headers)
    table_shape = slide.shapes.add_table(num_rows, num_cols, Inches(left), Inches(top), Inches(width), Inches(height))
    table = table_shape.table
    
    if col_widths and len(col_widths) == num_cols:
        for idx, w in enumerate(col_widths):
            table.columns[idx].width = Inches(w)
            
    for c_idx, h_text in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.alignment = PP_ALIGN.CENTER
        p.font.bold = True
        p.font.size = Pt(9.5)
        p.font.color.rgb = WHITE
        
    for r_idx, row in enumerate(rows_data):
        row_bg = LIGHT_BG if r_idx % 2 == 0 else WHITE
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = row_bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.text = str(val)
            p.font.size = Pt(9)
            p.font.color.rgb = DARK_GRAY
            if c_idx == 0:
                p.font.bold = True
            if any(term in str(val) for term in ['%', 'Acc', 'Strict']):
                p.alignment = PP_ALIGN.CENTER
    return table_shape

# ==============================================================================
# SLIDE 1: TITLE SLIDE
# ==============================================================================
s1 = prs.slides.add_slide(blank_layout)
# Background subtle banner
add_card(s1, 0.5, 0.4, 9.0, 4.8, bg_color=WHITE, border_color=BORDER_COL)
# Logo HUIT
huit_logo_path = r'E:\VanDe_AI\docs\assets\huit_logo.jpeg'
add_image_fit(s1, huit_logo_path, 7.8, 0.6, 1.4, 1.4)

# Subtitle Top
tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(0.65), Inches(6.8), Inches(0.4))
p1 = tb1.text_frame.paragraphs[0]
p1.text = "ĐỒ ÁN MÔN HỌC · CÁC VẤN ĐỀ HIỆN ĐẠI TRONG TRÍ TUỆ NHÂN TẠO"
p1.font.size = Pt(11)
p1.font.bold = True
p1.font.color.rgb = TEAL

# Main Title
tb2 = s1.shapes.add_textbox(Inches(0.8), Inches(1.15), Inches(7.0), Inches(1.5))
tf2 = tb2.text_frame
tf2.word_wrap = True
p2 = tf2.paragraphs[0]
p2.text = "Mô hình ngôn ngữ lớn cho phát hiện tin giả\nvà kiểm chứng thông tin tiếng Việt"
p2.font.name = 'Cambria'
p2.font.size = Pt(26)
p2.font.bold = True
p2.font.color.rgb = NAVY

# Progress Report Badge
add_badge(s1, 0.8, 2.75, 3.2, 0.35, "BÁO CÁO TIẾN ĐỘ THỰC HIỆN & THỰC NGHIỆM ĐỐI CHUẨN", RGBColor(238, 242, 255), ACCENT_BLUE)

# Pipeline description
tb3 = s1.shapes.add_textbox(Inches(0.8), Inches(3.2), Inches(8.0), Inches(0.4))
p3 = tb3.text_frame.paragraphs[0]
p3.text = "Kiến trúc RAG lai ghép (BM25 + BGE-M3) · TVC 2 bước giải cứu nhãn NEI · Qwen2.5 Reasoning"
p3.font.size = Pt(12)
p3.font.italic = True
p3.font.color.rgb = MUTED_GRAY

# Meta Card
add_card(s1, 0.8, 3.75, 8.4, 1.25, bg_color=LIGHT_BG, border_color=BORDER_COL)
tb4 = s1.shapes.add_textbox(Inches(1.0), Inches(3.85), Inches(8.0), Inches(1.05))
tf4 = tb4.text_frame
tf4.word_wrap = True

p4_1 = tf4.paragraphs[0]
p4_1.text = "Giảng viên hướng dẫn: TS. Trần Khải Thiện"
p4_1.font.bold = True
p4_1.font.size = Pt(11)
p4_1.font.color.rgb = DARK_GRAY

p4_2 = tf4.add_paragraph()
p4_2.text = "Sinh viên thực hiện: Nguyễn Hữu Trí (2045230111 - Trưởng nhóm) · Võ Bạch Kim Thịnh (2045230096) · Trần Nguyên Khải (2045230048)"
p4_2.font.size = Pt(10.5)
p4_2.font.color.rgb = DARK_GRAY

p4_3 = tf4.add_paragraph()
p4_3.text = "Trường Đại học Công Thương TP.HCM (HUIT) · Khoa Công nghệ Thông tin · Bộ môn Trí tuệ Nhân tạo"
p4_3.font.size = Pt(10)
p4_3.font.color.rgb = MUTED_GRAY

# ==============================================================================
# SLIDE 2: AGENDA
# ==============================================================================
s2 = prs.slides.add_slide(blank_layout)
add_header(s2, "Nội dung báo cáo tiến độ", "Tổng quan chương trình", 2)

cards_data = [
    ("1", "Bối cảnh & Bản chất bài toán", "Sự bùng nổ của tin giả thời kỳ Generative AI, sự thất bại của bộ phân loại văn phong nhị phân, và yêu cầu chuyển dịch sang kiểm chứng dựa trên bằng chứng."),
    ("2", "Đặc tả Input / Output & Ví dụ", "Quy cách dữ liệu đầu vào (Claim + Raw Context), cấu trúc đầu ra JSON Pydantic chuẩn hóa, cùng các ví dụ thực tế minh họa 3 nhãn và phân tích bẫy thời gian."),
    ("3", "Thu thập & Chuẩn hóa dữ liệu", "Phân tích 2 benchmark cốt lõi ViWikiFC và ViFactCheck (AAAI 2025), thách thức Context dài 16.403 ký tự, quy trình làm sạch Unicode NFC và hợp nhất lược đồ 4 cột."),
    ("4", "Kiến trúc & Các hoạt động pipeline", "Sơ đồ trực quan từng bước do AI thiết kế: SER đa kênh (BM25 + BGE-M3 + RRF + Reranker), TVC 2 bước giải cứu nhãn NEI, và sinh lập luận CoT tiếng Việt."),
    ("5", "Kết quả tiến độ & Phân tích lỗi", "Báo cáo trung thực số liệu chạy thực tế lần đầu trên 3.538 mẫu test (46.52%), bóc tách 2 lỗi hệ thống cốt tử: format JSON (6.5%) và Supports bias của small LLM 3B."),
    ("6", "Giải pháp Prompt v2 & Kế hoạch", "Kỹ nghệ Prompt Engineering v2 với ràng buộc chống Supports bias, cơ chế Few-shot phản chứng, lộ trình kiểm thử 150 mẫu và đóng góp khoa học dự kiến.")
]

for idx, (num, title, desc) in enumerate(cards_data):
    col = idx % 3
    row = idx // 3
    c_left = 0.6 + col * 2.95
    c_top = 1.15 + row * 2.05
    add_card(s2, c_left, c_top, 2.85, 1.95, bg_color=WHITE, border_color=BORDER_COL)
    
    # Badge number
    add_badge(s2, c_left + 0.15, c_top + 0.15, 0.35, 0.28, num, NAVY, WHITE)
    
    # Card title
    tb = s2.shapes.add_textbox(Inches(c_left + 0.55), Inches(c_top + 0.12), Inches(2.15), Inches(0.45))
    p = tb.text_frame.paragraphs[0]
    p.text = title
    p.font.name = 'Cambria'
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = NAVY
    
    # Card desc
    tb_d = s2.shapes.add_textbox(Inches(c_left + 0.15), Inches(c_top + 0.6), Inches(2.55), Inches(1.25))
    tf_d = tb_d.text_frame
    tf_d.word_wrap = True
    p_d = tf_d.paragraphs[0]
    p_d.text = desc
    p_d.font.size = Pt(9.5)
    p_d.font.color.rgb = DARK_GRAY

# ==============================================================================
# SLIDE 3: BỐI CẢNH & LÝ DO NGHIÊN CỨU
# ==============================================================================
s3 = prs.slides.add_slide(blank_layout)
add_header(s3, "Bối cảnh: Sự bùng nổ tin giả và giới hạn phát hiện truyền thống", "Phần 1: Bối cảnh & Đặt vấn đề", 3)

c1 = add_card(s3, 0.6, 1.15, 2.85, 2.7, bg_color=WHITE, border_color=BORDER_COL)
add_badge(s3, 0.8, 1.3, 2.45, 0.3, "THÁCH THỨC TỪ GENAI", RGBColor(254, 242, 242), RED_TEXT)
tb = s3.shapes.add_textbox(Inches(0.8), Inches(1.7), Inches(2.45), Inches(2.0))
tf = tb.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "• Tin giả do LLM sinh ra có văn phong trau chuốt, cấu trúc ngữ pháp hoàn hảo, không còn lỗi chính tả hay biểu cảm cực đoan thô thiển.\n• 'Hallucination' làm cho thông tin bịa đặt nghe rất khoa học và thuyết phục.\n• Lan truyền cực nhanh trên mạng xã hội Việt Nam (y tế, tài chính, thiên tai)."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

c2 = add_card(s3, 3.55, 1.15, 2.85, 2.7, bg_color=WHITE, border_color=BORDER_COL)
add_badge(s3, 3.75, 1.3, 2.45, 0.3, "THẤT BẠI CỦA CÁCH CŨ", RGBColor(254, 243, 199), AMBER_TEXT)
tb = s3.shapes.add_textbox(Inches(3.75), Inches(1.7), Inches(2.45), Inches(2.0))
tf = tb.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "• Các mô hình cổ điển (FND nhị phân: Real/Fake) chỉ dựa vào dấu hiệu bề mặt: cảm xúc, độ giật gân, từ khóa.\n• Khi văn phong tin giả giống hệt báo chí chính thống, các bộ phân loại văn phong hoàn toàn bị vô hiệu hóa.\n• Mô hình hoạt động như 'hộp đen', không giải thích được vì sao tin là giả."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

c3 = add_card(s3, 6.5, 1.15, 2.9, 2.7, bg_color=WHITE, border_color=BORDER_COL)
add_badge(s3, 6.7, 1.3, 2.5, 0.3, "HƯỚNG ĐI TẤT YẾU", RGBColor(236, 253, 245), GREEN_TEXT)
tb = s3.shapes.add_textbox(Inches(6.7), Inches(1.7), Inches(2.5), Inches(2.0))
tf = tb.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "• Cần chuyển dịch từ 'phán đoán cảm tính' sang 'kiểm chứng dựa trên bằng chứng' (Fact Verification).\n• Mọi phát biểu phải được đối chiếu trực tiếp với kho dữ kiện sự thật (Wikipedia, Báo chí chính thống).\n• Phải đưa ra phán quyết 3 nhãn chuẩn xác kèm chuỗi suy luận giải thích minh bạch."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

# Bottom Summary Card
add_card(s3, 0.6, 4.0, 8.8, 1.15, bg_color=RGBColor(241, 245, 249), border_color=BORDER_COL)
tb_bot = s3.shapes.add_textbox(Inches(0.8), Inches(4.08), Inches(8.4), Inches(1.0))
tf_bot = tb_bot.text_frame
tf_bot.word_wrap = True
p_b1 = tf_bot.paragraphs[0]
p_b1.text = "Mục tiêu nghiên cứu của đề tài:"
p_b1.font.bold = True
p_b1.font.size = Pt(11)
p_b1.font.color.rgb = NAVY
p_b2 = tf_bot.add_paragraph()
p_b2.text = "Xây dựng hệ thống tự động kiểm chứng thông tin tiếng Việt có khả năng tự truy xuất bằng chứng từ kho tri thức mở, giải quyết sụp đổ nhãn 'Not Enough Information' (NEI), và ứng dụng mô hình ngôn ngữ lớn để sinh chuỗi suy luận giải thích (Chain-of-Thought) có cấu trúc chuẩn Pydantic."
p_b2.font.size = Pt(9.5)
p_b2.font.color.rgb = DARK_GRAY

# ==============================================================================
# SLIDE 4: PHÂN ĐỊNH FND VS FACT VERIFICATION
# ==============================================================================
s4 = prs.slides.add_slide(blank_layout)
add_header(s4, "Phân định: Phát hiện tin giả khác Kiểm chứng thông tin", "Phần 1: Bối cảnh & Đặt vấn đề", 4)

table_headers = ["Tiêu chí so sánh", "Phát hiện tin giả truyền thống (FND)", "Kiểm chứng chuẩn mực (FEVER)", "Phương pháp đề xuất của nhóm"]
table_rows = [
    ["Bản chất bài toán", "Phân loại nhị phân (Real vs Fake)", "Suy luận ngôn ngữ tự nhiên (NLI) 3 nhãn", "RAG lai ghép + TVC 2 bước + LLM CoT"],
    ["Không gian nhãn", "2 nhãn: Thật / Giả (Thiếu tính khách quan)", "3 nhãn: Supports / Refutes / NEI", "3 nhãn chuẩn FEVER + Điểm tin cậy (0-1)"],
    ["Đầu vào (Input)", "Chỉ bài đăng độc lập (văn bản đơn lẻ)", "Cặp (Claim, Evidence) cung cấp sẵn", "Phát biểu Claim bất kỳ, tự động truy xuất"],
    ["Cơ chế nhận diện", "Dựa vào cảm xúc, độ giật gân, văn phong", "Đối soát ngữ nghĩa với dữ kiện sự thật", "SER đa kênh -> Lọc Sufficiency -> Stance"],
    ["Khả năng giải thích", "Hộp đen (Black-box), không minh bạch", "Chỉ ra câu bằng chứng vàng (Gold)", "Trích dẫn bằng chứng + Suy luận CoT tiếng Việt"],
    ["Ứng phó GenAI", "Thất bại trước tin giả do LLM sinh ra", "Tốt nếu có sẵn tài liệu đối chứng", "Bền vững: Truy xuất nguồn tin chính thống"]
]
create_table(s4, 0.6, 1.15, 8.8, 3.9, table_headers, table_rows, [1.5, 2.3, 2.4, 2.6])

# ==============================================================================
# SLIDE 5: ĐẶC TẢ INPUT / OUTPUT RÕ RÀNG
# ==============================================================================
s5 = prs.slides.add_slide(blank_layout)
add_header(s5, "Đặc tả bài toán: Quy cách Input & Output chuẩn hóa", "Phần 2: Đặc tả I/O & Ví dụ thực tế", 5)

# Left Card: INPUT & PROCESS
add_card(s5, 0.6, 1.15, 4.25, 4.0, bg_color=WHITE, border_color=BORDER_COL)
add_badge(s5, 0.8, 1.3, 1.5, 0.3, "ĐẦU VÀO (INPUT)", RGBColor(238, 242, 255), ACCENT_BLUE)

tb_in = s5.shapes.add_textbox(Inches(0.8), Inches(1.7), Inches(3.85), Inches(3.3))
tf_in = tb_in.text_frame
tf_in.word_wrap = True

p = tf_in.paragraphs[0]
p.text = "1. Phát biểu cần kiểm chứng (Claim):"
p.font.bold = True
p.font.size = Pt(10.5)
p.font.color.rgb = NAVY

p = tf_in.add_paragraph()
p.text = "• Chuỗi văn bản tiếng Việt tự nhiên bất kỳ (trích từ mạng xã hội, báo chí hoặc người dùng nhập).\n• Độ dài linh hoạt: từ 1 câu ngắn đến đoạn văn."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

p = tf_in.add_paragraph()
p.text = "2. Ngữ cảnh đối soát (Context / Corpus):"
p.font.bold = True
p.font.size = Pt(10.5)
p.font.color.rgb = NAVY

p = tf_in.add_paragraph()
p.text = "• Kho tri thức thô gồm 18.828 tài liệu bách khoa Wikipedia tiếng Việt và bài báo từ 9 cơ quan báo chí chính thống.\n• Không gán sẵn nhãn câu bằng chứng vàng để đảm bảo tính thực tế."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

p = tf_in.add_paragraph()
p.text = "3. Quy trình xử lý trung gian:"
p.font.bold = True
p.font.size = Pt(10.5)
p.font.color.rgb = NAVY

p = tf_in.add_paragraph()
p.text = "• SER: Lọc Top-50 BM25 + Top-50 BGE-M3 -> RRF -> Reranker -> Top-3 câu bằng chứng.\n• TVC: Bước 1 (Lọc đủ dữ kiện) -> Bước 2 (Lập trường)."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

# Right Card: OUTPUT
add_card(s5, 5.15, 1.15, 4.25, 4.0, bg_color=WHITE, border_color=BORDER_COL)
add_badge(s5, 5.35, 1.3, 1.6, 0.3, "ĐẦU RA (OUTPUT)", RGBColor(236, 253, 245), GREEN_TEXT)

tb_out = s5.shapes.add_textbox(Inches(5.35), Inches(1.7), Inches(3.85), Inches(3.3))
tf_out = tb_out.text_frame
tf_out.word_wrap = True

p = tf_out.paragraphs[0]
p.text = "Cấu trúc đầu ra có cấu trúc (Pydantic Schema):"
p.font.bold = True
p.font.size = Pt(10.5)
p.font.color.rgb = NAVY

p = tf_out.add_paragraph()
p.text = """{\n  "verdict": "SUPPORTED" | "REFUTED" | "NOT_ENOUGH_INFO",\n  "confidence_score": 0.96,\n  "evidence_sentences": [\n    "Câu trích dẫn nguyên văn bằng chứng 1",\n    "Câu trích dẫn nguyên văn bằng chứng 2"\n  ],\n  "cot_rationale": "Chuỗi lập luận từng bước bằng tiếng Việt giải thích vì sao bằng chứng ủng hộ hoặc bác bỏ phát biểu.",\n  "processing_time_ms": 1420\n}"""
p.font.name = 'Consolas'
p.font.size = Pt(8.5)
p.font.color.rgb = RGBColor(15, 23, 42)

p = tf_out.add_paragraph()
p.text = "• Chuẩn hóa JSON nghiêm ngặt giúp dễ dàng tích hợp API và giao diện Web/Extension."
p.font.size = Pt(9)
p.font.italic = True
p.font.color.rgb = MUTED_GRAY

# ==============================================================================
# SLIDE 6: VÍ DỤ THỰC TẾ 1 - SUPPORTED
# ==============================================================================
s6 = prs.slides.add_slide(blank_layout)
add_header(s6, "Ví dụ thực tế 1: Phán quyết SUPPORTED (Ủng hộ sự thật)", "Phần 2: Đặc tả I/O & Ví dụ thực tế", 6)

add_card(s6, 0.6, 1.15, 8.8, 4.0, bg_color=WHITE, border_color=BORDER_COL)

# Badge Status
add_badge(s6, 0.9, 1.35, 2.2, 0.35, "PHÁN QUYẾT: SUPPORTED", GREEN_BG, GREEN_TEXT)
add_badge(s6, 3.2, 1.35, 1.8, 0.35, "ĐỘ TIN CẬY: 0.96", RGBColor(241, 245, 249), NAVY)
add_badge(s6, 5.1, 1.35, 2.0, 0.35, "DOMAIN: WIKIPEDIA", RGBColor(238, 242, 255), ACCENT_BLUE)

# Claim Box
add_card(s6, 0.9, 1.85, 8.2, 0.75, bg_color=LIGHT_BG, border_color=BORDER_COL)
tb_c = s6.shapes.add_textbox(Inches(1.0), Inches(1.9), Inches(8.0), Inches(0.65))
tf_c = tb_c.text_frame
tf_c.word_wrap = True
p = tf_c.paragraphs[0]
p.text = "Phát biểu kiểm chứng (Claim):"
p.font.bold = True
p.font.size = Pt(10)
p.font.color.rgb = NAVY
p = tf_c.add_paragraph()
p.text = "“Đại học Quốc gia Hà Nội được thành lập trên cơ sở tổ chức lại các trường đại học lớn tại thủ đô vào năm 1993.”"
p.font.size = Pt(10.5)
p.font.color.rgb = DARK_GRAY

# Evidence Box
add_card(s6, 0.9, 2.7, 8.2, 0.9, bg_color=LIGHT_BG, border_color=BORDER_COL)
tb_e = s6.shapes.add_textbox(Inches(1.0), Inches(2.75), Inches(8.0), Inches(0.8))
tf_e = tb_e.text_frame
tf_e.word_wrap = True
p = tf_e.paragraphs[0]
p.text = "Bằng chứng Top-1 truy xuất từ kho ngữ liệu (SER Module):"
p.font.bold = True
p.font.size = Pt(10)
p.font.color.rgb = TEAL
p = tf_e.add_paragraph()
p.text = "“Năm 1993, Chính phủ ban hành Nghị định thành lập Đại học Quốc gia Hà Nội trên cơ sở sắp xếp, tổ chức lại một số trường đại học lớn trên địa bàn Hà Nội.”"
p.font.size = Pt(10)
p.font.color.rgb = DARK_GRAY

# Reasoning Box
add_card(s6, 0.9, 3.7, 8.2, 1.25, bg_color=RGBColor(240, 253, 244), border_color=RGBColor(187, 247, 208))
tb_r = s6.shapes.add_textbox(Inches(1.0), Inches(3.75), Inches(8.0), Inches(1.15))
tf_r = tb_r.text_frame
tf_r.word_wrap = True
p = tf_r.paragraphs[0]
p.text = "Quá trình suy luận Chain-of-Thought (TVC + RAG):"
p.font.bold = True
p.font.size = Pt(10)
p.font.color.rgb = GREEN_TEXT
p = tf_r.add_paragraph()
p.text = "1. Bước 1 (Sufficiency Filter): Bằng chứng cung cấp đầy đủ thông tin về thời gian, cơ quan ban hành và phương thức thành lập -> ĐỦ DỮ KIỆN (Sufficient).\n2. Bước 2 (Stance Verification): Mốc thời gian 'năm 1993' và hành động 'sắp xếp, tổ chức lại một số trường đại học lớn' hoàn toàn trùng khớp với phát biểu -> ỦNG HỘ (Supported)."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

# ==============================================================================
# SLIDE 7: VÍ DỤ THỰC TẾ 2 & 3 - REFUTED & NEI
# ==============================================================================
s7 = prs.slides.add_slide(blank_layout)
add_header(s7, "Ví dụ thực tế 2 & 3: Phán quyết REFUTED & NOT ENOUGH INFO", "Phần 2: Đặc tả I/O & Ví dụ thực tế", 7)

# Left Column: REFUTED
add_card(s7, 0.6, 1.15, 4.25, 4.0, bg_color=WHITE, border_color=BORDER_COL)
add_badge(s7, 0.8, 1.3, 1.8, 0.32, "REFUTED (BÁC BỎ)", RED_BG, RED_TEXT)
add_badge(s7, 2.7, 1.3, 1.4, 0.32, "TIN CẬY: 0.98", LIGHT_BG, NAVY)

tb_r = s7.shapes.add_textbox(Inches(0.8), Inches(1.7), Inches(3.85), Inches(3.3))
tf_r = tb_r.text_frame
tf_r.word_wrap = True

p = tf_r.paragraphs[0]
p.text = "Phát biểu kiểm chứng (Claim):"
p.font.bold = True
p.font.size = Pt(10)
p.font.color.rgb = NAVY
p = tf_r.add_paragraph()
p.text = "“Việt Nam là quốc gia không có đường biên giới trên đất liền với Cộng hòa Nhân dân Trung Hoa.”"
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

p = tf_r.add_paragraph()
p.text = "Bằng chứng truy xuất (Evidence):"
p.font.bold = True
p.font.size = Pt(10)
p.font.color.rgb = TEAL
p = tf_r.add_paragraph()
p.text = "“Đường biên giới trên đất liền giữa Việt Nam và Trung Quốc có chiều dài khoảng 1.449,566 km, trải dài qua 7 tỉnh phía Bắc của Việt Nam.”"
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

p = tf_r.add_paragraph()
p.text = "Chuỗi suy luận CoT:"
p.font.bold = True
p.font.size = Pt(10)
p.font.color.rgb = RED_TEXT
p = tf_r.add_paragraph()
p.text = "Bằng chứng khẳng định hai nước có biên giới đất liền dài gần 1.450 km qua 7 tỉnh. Điều này mâu thuẫn trực tiếp với khẳng định 'không có' -> Bác bỏ hoàn toàn phát biểu sai sự thật."
p.font.size = Pt(9)
p.font.color.rgb = DARK_GRAY

# Right Column: NEI
add_card(s7, 5.15, 1.15, 4.25, 4.0, bg_color=WHITE, border_color=BORDER_COL)
add_badge(s7, 5.35, 1.3, 2.2, 0.32, "NOT ENOUGH INFO (NEI)", AMBER_BG, AMBER_TEXT)
add_badge(s7, 7.65, 1.3, 1.4, 0.32, "TIN CẬY: 0.89", LIGHT_BG, NAVY)

tb_n = s7.shapes.add_textbox(Inches(5.35), Inches(1.7), Inches(3.85), Inches(3.3))
tf_n = tb_n.text_frame
tf_n.word_wrap = True

p = tf_n.paragraphs[0]
p.text = "Phát biểu kiểm chứng (Claim):"
p.font.bold = True
p.font.size = Pt(10)
p.font.color.rgb = NAVY
p = tf_n.add_paragraph()
p.text = "“Bác sĩ Alexandre Yersin đã từng đạt giải Nobel Y học nhờ các công trình nghiên cứu về vi khuẩn dịch hạch tại Việt Nam.”"
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

p = tf_n.add_paragraph()
p.text = "Bằng chứng truy xuất (Evidence):"
p.font.bold = True
p.font.size = Pt(10)
p.font.color.rgb = TEAL
p = tf_n.add_paragraph()
p.text = "“Alexandre Yersin là bác sĩ, nhà vi khuẩn học đã phát hiện ra trực khuẩn dịch hạch Yersinia pestis tại Hồng Kông năm 1894 và có nhiều năm nghiên cứu tại Nha Trang.”"
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

p = tf_n.add_paragraph()
p.text = "Chuỗi suy luận CoT (Cứu nhãn NEI):"
p.font.bold = True
p.font.size = Pt(10)
p.font.color.rgb = AMBER_TEXT
p = tf_n.add_paragraph()
p.text = "Ngữ liệu xác nhận công trình dịch hạch, nhưng hoàn toàn KHÔNG đề cập đến giải Nobel. Bộ lọc TVC Bước 1 xác định INSUFFICIENT và lập tức gán nhãn NEI, ngăn chặn LLM tự suy diễn bịa đặt."
p.font.size = Pt(9)
p.font.color.rgb = DARK_GRAY

# ==============================================================================
# SLIDE 8: VÍ DỤ THỰC TẾ 4 - PHÂN TÍCH SAI SÓT & BẪY THỜI GIAN
# ==============================================================================
s8 = prs.slides.add_slide(blank_layout)
add_header(s8, "Ví dụ thực tế 4: Phân tích sai sót & Bẫy suy luận thời gian", "Phần 2: Đặc tả I/O & Ví dụ thực tế", 8)

add_card(s8, 0.6, 1.15, 8.8, 4.0, bg_color=WHITE, border_color=BORDER_COL)

tb_top = s8.shapes.add_textbox(Inches(0.8), Inches(1.3), Inches(8.4), Inches(1.1))
tf_top = tb_top.text_frame
tf_top.word_wrap = True
p = tf_top.paragraphs[0]
p.text = "Phát biểu kiểm chứng (Claim):"
p.font.bold = True
p.font.size = Pt(10.5)
p.font.color.rgb = NAVY
p = tf_top.add_paragraph()
p.text = "“Thành phố Đà Nẵng đã trở thành đô thị loại 1 trực thuộc Trung ương trước khi bước sang thế kỷ 21.”"
p.font.size = Pt(10.5)
p.font.color.rgb = DARK_GRAY
p = tf_top.add_paragraph()
p.text = "Bằng chứng trích xuất từ văn bản báo chí: “Ngày 6 tháng 11 năm 1996, Quốc hội khóa IX ra Nghị quyết tách tỉnh Quảng Nam - Đà Nẵng thành hai đơn vị hành chính độc lập. Đến năm 2003, Đà Nẵng được Thủ tướng Chính phủ công nhận là đô thị loại 1 trực thuộc Trung ương.”"
p.font.size = Pt(9.5)
p.font.italic = True
p.font.color.rgb = MUTED_GRAY

# Comparison 2 boxes below
add_card(s8, 0.9, 2.55, 3.9, 2.35, bg_color=RGBColor(254, 242, 242), border_color=RGBColor(254, 202, 202))
tb_comp1 = s8.shapes.add_textbox(Inches(1.05), Inches(2.65), Inches(3.6), Inches(2.15))
tf_c1 = tb_comp1.text_frame
tf_c1.word_wrap = True
p = tf_c1.paragraphs[0]
p.text = "Mô hình RAG 1 bước truyền thống: DỰ ĐOÁN SAI"
p.font.bold = True
p.font.size = Pt(10)
p.font.color.rgb = RED_TEXT
p = tf_c1.add_paragraph()
p.text = "• Dự đoán: NOT ENOUGH INFO (hoặc lẫn lộn Supports).\n• Nguyên nhân: Mô hình bị bối rối giữa hai mốc thời gian: năm 1996 (tách tỉnh độc lập) và năm 2003 (đạt đô thị loại 1).\n• Thiếu năng lực lập luận số học: Không suy luận được thế kỷ 21 bắt đầu từ 01/01/2001, nên không biết năm 2003 có nằm trước thế kỷ 21 hay không."
p.font.size = Pt(9)
p.font.color.rgb = DARK_GRAY

add_card(s8, 5.2, 2.55, 3.9, 2.35, bg_color=RGBColor(236, 253, 245), border_color=RGBColor(187, 247, 208))
tb_comp2 = s8.shapes.add_textbox(Inches(5.35), Inches(2.65), Inches(3.6), Inches(2.15))
tf_c2 = tb_comp2.text_frame
tf_c2.word_wrap = True
p = tf_c2.paragraphs[0]
p.text = "Mô hình TVC 2 bước + CoT (Đề xuất): CHÍNH XÁC"
p.font.bold = True
p.font.size = Pt(10)
p.font.color.rgb = GREEN_TEXT
p = tf_c2.add_paragraph()
p.text = "• Dự đoán: REFUTED (Điểm tin cậy: 0.94).\n• Bước 1 (Sufficiency): Xác định đoạn văn có đầy đủ dữ kiện về mốc công nhận đô thị loại 1 (năm 2003).\n• Bước 2 (Stance + Temporal Logic): Năm 2003 thuộc thế kỷ 21, mâu thuẫn hoàn toàn với khẳng định 'trước thế kỷ 21' -> Bác bỏ chính xác.\n• Bài học: Cần bổ sung luật suy luận thời gian vào Prompt v2."
p.font.size = Pt(9)
p.font.color.rgb = DARK_GRAY

# ==============================================================================
# SLIDE 9: HAI BỘ BENCHMARK NỀN TẢNG
# ==============================================================================
s9 = prs.slides.add_slide(blank_layout)
add_header(s9, "Thu thập dữ liệu: Hai bộ Benchmark tiếng Việt cốt lõi", "Phần 3: Thu thập & Chuẩn hóa dữ liệu", 9)

# Table Comparison
table_headers = ["Đặc điểm kỹ thuật", "ViWikiFC (arXiv:2405.07615, 2024)", "ViFactCheck (AAAI 2025)"]
table_rows = [
    ["Miền dữ liệu", "Bách khoa toàn thư Wikipedia tiếng Việt", "9 cơ quan báo chí điện tử chính thống"],
    ["Tổng số mẫu", "20.919 mẫu (Cân bằng tuyệt đối 33.3% mỗi nhãn)", "7.232 cặp claim-evidence thực tế"],
    ["Phân chia Train / Val / Test", "Train: 16.738 · Dev: 2.090 · Test: 2.091", "Train: 4.339 · Dev: 1.446 · Test: 1.447"],
    ["Độ dài ngữ cảnh (Context)", "Ngắn, câu đơn lập (~384 tokens), trích Wikipedia", "Rất dài (TB 3.164 ký tự, tối đa 16.403 ký tự)"],
    ["Chất lượng gán nhãn", "Quy trình bán tự động + kiểm tra chéo", "Chuyên gia gán nhãn thủ công (Fleiss Kappa 0.83)"],
    ["Độ phức tạp ngôn ngữ", "Văn phong bách khoa, trung tính, cấu trúc chuẩn", "Đa dạng 12 lĩnh vực tin tức, văn phong thời sự thực tế"]
]
create_table(s9, 0.6, 1.15, 5.5, 3.9, table_headers, table_rows, [1.6, 1.9, 2.0])

# Right side: Image from ViFactCheck paper
add_card(s9, 6.25, 1.15, 3.15, 3.9, bg_color=WHITE, border_color=BORDER_COL)
vf_img = r'E:\VanDe_AI\docs\assets\vifactcheck_figs\3_dataset.png'
if not os.path.exists(vf_img):
    vf_img = r'E:\VanDe_AI\docs\assets\vifactcheck_figs\1_patient.png'
add_image_fit(s9, vf_img, 6.35, 1.25, 2.95, 2.3)

tb_sub = s9.shapes.add_textbox(Inches(6.35), Inches(3.6), Inches(2.95), Inches(1.35))
tf_sub = tb_sub.text_frame
tf_sub.word_wrap = True
p = tf_sub.paragraphs[0]
p.text = "Minh chứng bài báo ViFactCheck (AAAI 2025):"
p.font.bold = True
p.font.size = Pt(9.5)
p.font.color.rgb = NAVY
p = tf_sub.add_paragraph()
p.text = "Bộ dữ liệu kiểm chứng báo chí đầu tiên cho tiếng Việt, tạo tiền đề kiểm thử năng lực tổng quát hóa của các mô hình LLM trên dữ liệu thực tế."
p.font.size = Pt(8.5)
p.font.color.rgb = DARK_GRAY

# ==============================================================================
# SLIDE 10: PHÂN TÍCH CHUYÊN SÂU EDA & DOMAIN CONTRAST
# ==============================================================================
s10 = prs.slides.add_slide(blank_layout)
add_header(s10, "Phân tích EDA: Sự tương phản độ dài & Thách thức Domain Gap", "Phần 3: Thu thập & Chuẩn hóa dữ liệu", 10)

# Left Image: dataset_distribution.png
add_card(s10, 0.6, 1.15, 4.25, 2.65, bg_color=WHITE, border_color=BORDER_COL)
ds_dist_img = r'E:\VanDe_AI\docs\assets\dataset_distribution.png'
add_image_fit(s10, ds_dist_img, 0.7, 1.25, 4.05, 2.45)

# Right Image: length_plot.png from ViFactCheck paper
add_card(s10, 5.15, 1.15, 4.25, 2.65, bg_color=WHITE, border_color=BORDER_COL)
len_img = r'E:\VanDe_AI\docs\assets\vifactcheck_figs\length_plot.png'
if not os.path.exists(len_img):
    len_img = r'E:\VanDe_AI\docs\assets\vifactcheck_figs\Size_Plot.png'
add_image_fit(s10, len_img, 5.25, 1.25, 4.05, 2.45)

# Bottom Explanatory Card
add_card(s10, 0.6, 3.95, 8.8, 1.25, bg_color=LIGHT_BG, border_color=BORDER_COL)
tb_eda = s10.shapes.add_textbox(Inches(0.8), Inches(4.02), Inches(8.4), Inches(1.1))
tf_eda = tb_eda.text_frame
tf_eda.word_wrap = True

p = tf_eda.paragraphs[0]
p.text = "Phát hiện cốt lõi từ phân tích khám phá dữ liệu (EDA):"
p.font.bold = True
p.font.size = Pt(10.5)
p.font.color.rgb = NAVY

p = tf_eda.add_paragraph()
p.text = "1. Vượt ngưỡng cửa sổ Transformer (Context Window): Các mô hình phân loại Encoder (PhoBERT, InfoXLM) chỉ nhận tối đa 256–512 tokens. Trong khi đó, văn bản ViFactCheck dài tới 16.403 ký tự (~3.000–4.000 tokens) -> Cắt cụt (truncation) làm mất hoàn toàn bằng chứng ở nửa sau bài viết.\n2. Bẫy trùng lặp từ vựng Jaccard: Độ tương đồng từ vựng ở nhãn SUPPORTS đạt tới 0.94, khiến các mô hình nông dễ bị đánh lừa bởi từ khóa tương đồng bề mặt mà không suy luận đúng sự thật."
p.font.size = Pt(9)
p.font.color.rgb = DARK_GRAY

# ==============================================================================
# SLIDE 11: 12 CHUYÊN MỤC VÀ 9 CƠ QUAN BÁO CHÍ
# ==============================================================================
s11 = prs.slides.add_slide(blank_layout)
add_header(s11, "Đặc tính ViFactCheck: 12 chuyên mục tin tức & 9 cơ quan báo chí", "Phần 3: Thu thập & Chuẩn hóa dữ liệu", 11)

# Left Image: topic_plot.png from paper
add_card(s11, 0.6, 1.15, 4.5, 4.0, bg_color=WHITE, border_color=BORDER_COL)
topic_img = r'E:\VanDe_AI\docs\assets\vifactcheck_figs\topic_plot.png'
if not os.path.exists(topic_img):
    topic_img = r'E:\VanDe_AI\docs\assets\vifactcheck_figs\topic_distribution.png'
add_image_fit(s11, topic_img, 0.7, 1.25, 4.3, 3.8)

# Right Text Details
add_card(s11, 5.3, 1.15, 4.1, 4.0, bg_color=WHITE, border_color=BORDER_COL)
tb_top = s11.shapes.add_textbox(Inches(5.45), Inches(1.3), Inches(3.8), Inches(3.7))
tf_top = tb_top.text_frame
tf_top.word_wrap = True

p = tf_top.paragraphs[0]
p.text = "Độ bao phủ đa lĩnh vực toàn diện:"
p.font.bold = True
p.font.size = Pt(11)
p.font.color.rgb = NAVY

p = tf_top.add_paragraph()
p.text = "• 12 chuyên mục tin tức thời sự:\n  Chính trị, Pháp luật, Xã hội, Kinh tế, Y tế, Giáo dục, Khoa học công nghệ, Văn hóa, Thể thao, Giao thông, Bất động sản, Môi trường.\n• Phân bố nguồn từ 9 cơ quan báo chí uy tín:\n  - Cổng TTĐT Chính phủ (baochinhphu.vn) chiếm tỷ lệ lớn nhất (~34%).\n  - Báo Tuổi Trẻ, Thanh Niên, VnExpress, Dân Trí, CAND, Quân đội Nhân dân, Lao Động, VietnamNet."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

p = tf_top.add_paragraph()
p.text = "• Ý nghĩa khoa học: Tránh thiên kiến miền hẹp (single-domain bias). Đảm bảo hệ thống kiểm chứng khi triển khai thực tế có thể xử lý tin giả đa lĩnh vực của người dùng Việt Nam."
p.font.size = Pt(9.5)
p.font.italic = True
p.font.color.rgb = TEAL

# ==============================================================================
# SLIDE 12: QUY TRÌNH CHUẨN HÓA DỮ LIỆU
# ==============================================================================
s12 = prs.slides.add_slide(blank_layout)
add_header(s12, "Quy trình Chuẩn hóa & Hợp nhất Dữ liệu (Data Harmonization)", "Phần 3: Thu thập & Chuẩn hóa dữ liệu", 12)

steps_data = [
    ("Bước 1: Chuẩn hóa Unicode & Ký tự", "Chuyển đổi toàn bộ văn bản về dạng Unicode NFC chuẩn mực. Khử hoàn toàn các lỗi font chữ tiếng Việt (TCVN3, VNI), ký tự điều khiển ẩn và mã HTML rác từ quá trình trích xuất báo chí."),
    ("Bước 2: Phân tách từ ghép tiếng Việt (PyVi)", "Ứng dụng thư viện PyVi để phân tách từ ghép tiếng Việt (Word Segmentation), gắn kết các từ đa âm tiết (ví dụ: 'thủ đô', 'thành lập', 'biên giới') giúp tăng độ chính xác của BM25 và mô hình embedding."),
    ("Bước 3: Ánh xạ không gian nhãn thống nhất", "Đồng bộ hóa nhãn số nguyên của ViFactCheck {0, 1, 2} và nhãn ViWikiFC về 3 nhãn chuẩn FEVER: SUPPORTS (Ủng hộ), REFUTES (Bác bỏ), NOT_ENOUGH_INFO (Không đủ thông tin)."),
    ("Bước 4: Xây dựng lược đồ 4 trường chung", "Lược đồ FactCheckSample chuẩn: claim (phát biểu), context (ngữ cảnh thô), gold_label (nhãn chân lý), source (định danh 'viwikifc' hoặc 'vifactcheck' để phục vụ đánh giá phân tích tách biệt từng miền).")
]

for idx, (title, desc) in enumerate(steps_data):
    row_top = 1.15 + idx * 0.95
    add_card(s12, 0.6, row_top, 8.8, 0.85, bg_color=WHITE, border_color=BORDER_COL)
    add_badge(s12, 0.8, row_top + 0.15, 0.35, 0.28, str(idx + 1), NAVY, WHITE)
    
    tb = s12.shapes.add_textbox(Inches(1.25), Inches(row_top + 0.1), Inches(8.0), Inches(0.7))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = 'Cambria'
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = NAVY
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(9.5)
    p.font.color.rgb = DARK_GRAY

# Bottom Warning
add_card(s12, 0.6, 4.95, 8.8, 0.45, bg_color=RGBColor(254, 243, 199), border_color=RGBColor(253, 230, 138))
tb_w = s12.shapes.add_textbox(Inches(0.8), Inches(4.98), Inches(8.4), Inches(0.38))
p_w = tb_w.text_frame.paragraphs[0]
p_w.text = "Nguyên tắc then chốt: SER chạy trên ngữ cảnh thô của cả 2 tập, không dùng gold evidence có sẵn để đảm bảo đánh giá toàn trình công bằng."
p_w.font.bold = True
p_w.font.size = Pt(9.5)
p_w.font.color.rgb = AMBER_TEXT

# ==============================================================================
# SLIDE 13: CÁC BỘ DỮ LIỆU KHẢO SÁT MỞ RỘNG
# ==============================================================================
s13 = prs.slides.add_slide(blank_layout)
add_header(s13, "Các bộ dữ liệu khảo sát đối chuẩn mở rộng", "Phần 3: Thu thập & Chuẩn hóa dữ liệu", 13)

table_headers = ["Tên Dataset", "Ngôn ngữ / Miền", "Quy mô số mẫu", "Không gian nhãn", "Vai trò & Định vị trong đề tài"]
table_rows = [
    ["ReINTEL (VLSP 2020)", "Việt · Mạng xã hội", "9.998 bài viết", "2 (Reliable vs Unreliable)", "Đại diện tiêu biểu cho hướng tiếp cận phân loại tin giả nhị phân truyền thống"],
    ["VFND", "Việt · Báo chí vs Lá cải", "223 bài viết", "2 (Real vs Fake)", "Tập dữ liệu quy mô nhỏ, phục vụ đối chiếu phân tích phong cách viết giật gân"],
    ["ISOT (Fake News)", "Anh · Reuters vs Web đồn", "44.898 bài viết", "2 (Real vs Fake)", "Tập đối chuẩn quốc tế tiếng Anh, dùng để đánh giá năng lực nền tảng của LLM"],
    ["LIAR (ACL 2017)", "Anh · Tuyên ngôn chính trị", "12.836 phát biểu", "6 mức độ sự thật", "Khảo sát bài toán kiểm chứng có sắc thái đa mức độ (Pants on Fire -> True)"],
    ["ViWikiFC (2024)", "Việt · Wikipedia", "20.919 mẫu", "3 nhãn FEVER", "Benchmark kiểm chứng bách khoa cốt lõi để huấn luyện và đánh giá thành phần"],
    ["ViFactCheck (2025)", "Việt · Báo chí đa ngành", "7.232 cặp mẫu", "3 nhãn FEVER", "Benchmark kiểm chứng tin tức thời sự chính thống, thách thức ngữ cảnh dài"]
]
create_table(s13, 0.6, 1.15, 8.8, 3.9, table_headers, table_rows, [1.6, 1.6, 1.3, 1.8, 2.5])

# ==============================================================================
# SLIDE 14: SƠ ĐỒ TRỰC QUAN AI MINH HỌA HOẠT ĐỘNG BÀI TOÁN
# ==============================================================================
s14 = prs.slides.add_slide(blank_layout)
add_header(s14, "Sơ đồ hoạt động trực quan từng bước của bài toán (AI Design)", "Phần 4: Kiến trúc & Hoạt động pipeline", 14)

# MAIN AI-GENERATED INFOGRAPHIC IMAGE
ai_img = r'E:\VanDe_AI\docs\assets\ai_pipeline_diagram_card.jpg'
add_card(s14, 0.6, 1.15, 8.8, 3.45, bg_color=WHITE, border_color=BORDER_COL)
add_image_fit(s14, ai_img, 0.7, 1.25, 8.6, 3.25)

# Text Explanation Box Bottom
add_card(s14, 0.6, 4.65, 8.8, 0.65, bg_color=LIGHT_BG, border_color=BORDER_COL)
tb_ai = s14.shapes.add_textbox(Inches(0.75), Inches(4.7), Inches(8.5), Inches(0.55))
tf_ai = tb_ai.text_frame
tf_ai.word_wrap = True
p = tf_ai.paragraphs[0]
p.text = "5 giai đoạn liên hoàn: (1) Nhận Claim tiếng Việt -> (2) Truy xuất lai ghép BM25 & BGE-M3 trên Wikipedia/Báo chí -> (3) RRF & Cross-Encoder trích chọn Top-3 bằng chứng -> (4) LLM TVC 2 bước phân tách Sufficiency & Stance -> (5) Xuất kết quả có cấu trúc kèm lý giải CoT."
p.font.size = Pt(9.5)
p.font.bold = True
p.font.color.rgb = NAVY

# ==============================================================================
# SLIDE 15: KIẾN TRÚC KỸ THUẬT TỔNG THỂ HỆ THỐNG
# ==============================================================================
s15 = prs.slides.add_slide(blank_layout)
add_header(s15, "Kiến trúc tổng thể hệ thống: Đường ống 3 mô-đun liên hoàn", "Phần 4: Kiến trúc & Hoạt động pipeline", 15)

# Full Architecture Image
arch_img = r'E:\VanDe_AI\docs\assets\pipeline_architecture.png'
add_card(s15, 0.6, 1.15, 5.8, 3.9, bg_color=WHITE, border_color=BORDER_COL)
add_image_fit(s15, arch_img, 0.7, 1.25, 5.6, 3.7)

# Right Details Card
add_card(s15, 6.55, 1.15, 2.85, 3.9, bg_color=WHITE, border_color=BORDER_COL)
tb_arc = s15.shapes.add_textbox(Inches(6.7), Inches(1.3), Inches(2.55), Inches(3.6))
tf_arc = tb_arc.text_frame
tf_arc.word_wrap = True

p = tf_arc.paragraphs[0]
p.text = "3 Mô-đun cốt lõi:"
p.font.bold = True
p.font.size = Pt(11)
p.font.color.rgb = NAVY

p = tf_arc.add_paragraph()
p.text = "1. Mô-đun SER (Retrieval):\nLai ghép Sparse BM25 + Dense BGE-M3, dung hợp thứ hạng RRF và tái xếp hạng Cross-Encoder.\n\n2. Mô-đun TVC (Classification):\nPhân tách thành 2 bước phân loại nhị phân liên tiếp: Lọc tính đầy đủ -> Phán quyết lập trường.\n\n3. Mô-đun RAG Rationale:\nQwen2.5 suy luận CoT tiếng Việt và ép khuôn JSON Pydantic."
p.font.size = Pt(9)
p.font.color.rgb = DARK_GRAY

p = tf_arc.add_paragraph()
p.text = "Ràng buộc phần cứng: Tối ưu vận hành trên 1 GPU Tesla T4 (15GB VRAM), thời gian kiểm chứng < 2 giây/mẫu."
p.font.size = Pt(8.5)
p.font.italic = True
p.font.color.rgb = TEAL

# ==============================================================================
# SLIDE 16: MÔ-ĐUN 1 (SER) - TRUY XUẤT BẰNG CHỨNG NGỮ NGHĨA
# ==============================================================================
s16 = prs.slides.add_slide(blank_layout)
add_header(s16, "Mô-đun SER: Truy xuất bằng chứng lai ghép đa kênh (Hybrid Retrieval)", "Phần 4: Kiến trúc & Hoạt động pipeline", 16)

# Left Paper Diagram: SemViQA.png or pipe.png
add_card(s16, 0.6, 1.15, 4.4, 4.0, bg_color=WHITE, border_color=BORDER_COL)
sem_img = r'E:\VanDe_AI\docs\assets\semviqa_figs\SemViQA.png'
if not os.path.exists(sem_img):
    sem_img = r'E:\VanDe_AI\docs\assets\semviqa_figs\pipe.png'
add_image_fit(s16, sem_img, 0.7, 1.25, 4.2, 3.8)

# Right Details
add_card(s16, 5.15, 1.15, 4.25, 4.0, bg_color=WHITE, border_color=BORDER_COL)
tb_ser = s16.shapes.add_textbox(Inches(5.3), Inches(1.3), Inches(3.95), Inches(3.7))
tf_ser = tb_ser.text_frame
tf_ser.word_wrap = True

p = tf_ser.paragraphs[0]
p.text = "Cơ chế lai ghép Sparse + Dense:"
p.font.bold = True
p.font.size = Pt(11)
p.font.color.rgb = NAVY

p = tf_ser.add_paragraph()
p.text = "• Truy xuất từ vựng (BM25Okapi):\nBắt chính xác thực thể, tên riêng, ngày tháng và con số thống kê (k1=1.5, b=0.75, Top-50).\n\n• Truy xuất ngữ nghĩa (BGE-M3 + FAISS):\nVector 1024 chiều nhận diện các cách diễn đạt đồng nghĩa, hoán dụ mà từ vựng không khớp (Top-50).\n\n• Dung hợp thứ hạng RRF (k=60):\nKết hợp thứ hạng của 2 kênh mà không bị ảnh hưởng bởi thang đo điểm số khác nhau (giữ Top-20).\n\n• Tái xếp hạng Cross-Encoder (bge-reranker-v2-m3):\nChấm điểm tương tác chéo giữa Claim và từng câu, chắt lọc Top-3 câu bằng chứng chính xác nhất."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

# ==============================================================================
# SLIDE 17: MÔ-ĐUN 2 (TVC) - PHÂN LOẠI HAI BƯỚC GIẢI CỨU NHÃN NEI
# ==============================================================================
s17 = prs.slides.add_slide(blank_layout)
add_header(s17, "Mô-đun TVC: Phân loại hai bước giải cứu sụp đổ nhãn NEI", "Phần 4: Kiến trúc & Hoạt động pipeline", 17)

# Left Paper Diagram: confusion_matrix_tc_tvc.png from SemViQA
add_card(s17, 0.6, 1.15, 4.4, 4.0, bg_color=WHITE, border_color=BORDER_COL)
cm_img = r'E:\VanDe_AI\docs\assets\semviqa_figs\confusion_matrix_tc_tvc.png'
add_image_fit(s17, cm_img, 0.7, 1.25, 4.2, 3.8)

# Right Text Explanations
add_card(s17, 5.15, 1.15, 4.25, 4.0, bg_color=WHITE, border_color=BORDER_COL)
tb_tvc = s17.shapes.add_textbox(Inches(5.3), Inches(1.3), Inches(3.95), Inches(3.7))
tf_tvc = tb_tvc.text_frame
tf_tvc.word_wrap = True

p = tf_tvc.paragraphs[0]
p.text = "Giải quyết điểm nghẽn của LLM:"
p.font.bold = True
p.font.size = Pt(11)
p.font.color.rgb = NAVY

p = tf_tvc.add_paragraph()
p.text = "• Hiện tượng sụp đổ nhãn NEI:\nKhi phân loại 3 nhãn trong 1 lượt, LLM luôn có thiên hướng 'cố gắng suy diễn' dựa trên kiến thức nội tại, dẫn đến F1 nhãn NEI sụp đổ xuống chỉ 17.30%.\n\n• Quy trình TVC hai bước (Two-step Verdict Classification):\n  - Bước 1 (Sufficiency Filter): Đặt câu hỏi nhị phân: 'Bằng chứng có đủ dữ kiện để khẳng định hoặc phủ định không?' -> Nếu Không, DỪNG NGAY và gán NOT ENOUGH INFO.\n  - Bước 2 (Stance Verification): Nếu Đủ dữ kiện, tiến hành phân định SUPPORTS hay REFUTES."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

p = tf_tvc.add_paragraph()
p.text = "• Kết quả thực tế từ SemViQA: Cơ chế TVC giúp tăng F1 nhãn NEI từ 47.9% lên 78.4%."
p.font.size = Pt(9)
p.font.bold = True
p.font.color.rgb = GREEN_TEXT

# ==============================================================================
# SLIDE 18: MÔ-ĐUN 3 (RAG CoT) - KỸ NGHỆ PROMPTING & CẤU TRÚC ĐẦU RA
# ==============================================================================
s18 = prs.slides.add_slide(blank_layout)
add_header(s18, "Mô-đun RAG CoT: Suy luận giải thích & Cấu trúc JSON Pydantic", "Phần 4: Kiến trúc & Hoạt động pipeline", 18)

add_card(s18, 0.6, 1.15, 4.25, 4.0, bg_color=WHITE, border_color=BORDER_COL)
add_badge(s18, 0.8, 1.3, 2.0, 0.3, "MÔ HÌNH NGÔN NGỮ LỚN", RGBColor(238, 242, 255), ACCENT_BLUE)

tb_llm = s18.shapes.add_textbox(Inches(0.8), Inches(1.7), Inches(3.85), Inches(3.3))
tf_llm = tb_llm.text_frame
tf_llm.word_wrap = True

p = tf_llm.paragraphs[0]
p.text = "Lựa chọn cấu hình phần cứng tối ưu:"
p.font.bold = True
p.font.size = Pt(10.5)
p.font.color.rgb = NAVY

p = tf_llm.add_paragraph()
p.text = "• Qwen2.5-3B-Instruct (Baseline hiện tại):\nMô hình gọn nhẹ, tốc độ suy luận nhanh, phù hợp thử nghiệm nhanh trên Colab T4.\n\n• Qwen2.5-7B-Instruct (Lượng tử hóa NF4 4-bit):\n- Bản gốc FP16 cần > 15GB VRAM (vượt trần T4).\n- Lượng tử hóa NF4 + BitsAndBytes giảm còn ≈ 5.2GB VRAM, chừa chỗ cho BGE-M3 và FAISS chạy song song.\n- Năng lực suy luận tiếng Việt vượt trội so với các mô hình 3B/7B cùng thế hệ."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

add_card(s18, 5.15, 1.15, 4.25, 4.0, bg_color=WHITE, border_color=BORDER_COL)
add_badge(s18, 5.35, 1.3, 2.2, 0.3, "KỸ NGHỆ PROMPTING CoT", RGBColor(236, 253, 245), GREEN_TEXT)

tb_cot = s18.shapes.add_textbox(Inches(5.35), Inches(1.7), Inches(3.85), Inches(3.3))
tf_cot = tb_cot.text_frame
tf_cot.word_wrap = True

p = tf_cot.paragraphs[0]
p.text = "Cấu trúc Prompt suy luận có kiểm soát:"
p.font.bold = True
p.font.size = Pt(10.5)
p.font.color.rgb = NAVY

p = tf_cot.add_paragraph()
p.text = "• Ép buộc trích dẫn bằng chứng trước:\nKhông cho phép mô hình phán quyết ngay, mà phải liệt kê câu chứng cứ tìm thấy.\n\n• Chuỗi suy luận trung gian (Chain-of-Thought):\nYêu cầu phân tích đối chiếu từng thực thể, mốc thời gian và quan hệ logic giữa Claim và Evidence.\n\n• Khóa cấu trúc Pydantic Schema:\nXuất đầu ra JSON tuyệt đối để tránh việc sinh văn bản tự do khó xử lý downstream."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

# ==============================================================================
# SLIDE 19: KHẢO SÁT 7 BASELINE SOTA
# ==============================================================================
s19 = prs.slides.add_slide(blank_layout)
add_header(s19, "Khảo sát các mô hình Baseline SOTA đã công bố", "Phần 5: Thực nghiệm điều tra & Kết quả", 19)

table_headers = ["Baseline", "Nguồn công bố", "Cơ chế Retrieval", "Cơ chế Phân loại", "Hiệu năng công bố", "Đánh giá & Khoảng trống"]
table_rows = [
    ["1. BM25 + InfoXLM", "ViWikiFC (2024)", "BM25 Okapi", "InfoXLM-Large", "Strict Acc 67.00%", "Baseline gốc; phân loại bằng Encoder; không sinh giải thích"],
    ["2. SemViQA / Faster", "ACL / arXiv 2025", "BM25 + QATC", "InfoXLM + TVC", "Strict Acc 80.82%", "SOTA hiện tại trên ViWikiFC; bị sụp đổ khi gặp Context dài"],
    ["3. ViFactCheck Gemma", "AAAI 2025", "Gold / Full Doc", "Gemma-2B fine-tuned", "Macro-F1 85.94%", "Cận trên lý thuyết của fine-tuning; yêu cầu tài nguyên lớn"],
    ["4. ReINTEL PhoBERT", "VLSP 2020", "Không (văn bản đơn)", "PhoBERT + BiLSTM", "Macro-F1 86.25%", "Phân loại nhị phân tin giả mạng xã hội; không có bằng chứng"],
    ["5. Program-FC", "ACL 2023", "Dense Retrieval", "Program Reasoning", "+3.5% so với CoT", "Suy luận dạng chương trình; chưa áp dụng cho tiếng Việt"],
    ["6. Self-Checker", "EMNLP 2024", "RAG đa nguồn", "LLM Self-checking", "Strict F1 79.5%", "Cần nhiều lượt gọi LLM; chi phí và độ trễ cao"],
    ["7. LLM Direct Prompt", "Ablation của nhóm", "Không RAG", "Qwen2.5-3B Prompting", "Strict Acc 0.00%", "Chứng minh LLM thuần túy không thể tự kiểm chứng thông tin"]
]
create_table(s19, 0.6, 1.15, 8.8, 3.9, table_headers, table_rows, [1.5, 1.2, 1.3, 1.4, 1.4, 2.0])

# ==============================================================================
# SLIDE 20: HIỆN TƯỢNG DOMAIN GAP CỦA SEMVIQA
# ==============================================================================
s20 = prs.slides.add_slide(blank_layout)
add_header(s20, "Thí nghiệm điều tra: Hiện tượng sụt giảm Domain Gap của SemViQA", "Phần 5: Thực nghiệm điều tra & Kết quả", 20)

table_headers = ["Thí nghiệm điều tra ban đầu", "Kết quả Strict Accuracy", "Nhận xét & Phát hiện khoa học"]
table_rows = [
    ["SemViQA trên ViWikiFC (Đúng miền bách khoa)", "82.31% (Khớp 80.82% paper)", "Mô hình hoạt động rất tốt trên câu ngắn; nhầm lẫn chủ yếu giữa Refutes và Supports."],
    ["SemViQA trên ViFactCheck (Chuyển sang báo chí)", "58.19% (TỤT 24.12 ĐIỂM %)", "Mô-đun QATC bị giới hạn 384 tokens -> Cắt cụt context báo chí dài -> Thiên vị đoán mù sang NEI."],
    ["Cải tiến BM25-prefilter (Thử nghiệm của nhóm)", "59.02% (Chỉ tăng +0.83%)", "BM25 lọc từ khóa không đủ để cứu vãn domain gap -> Bắt buộc phải có Semantic Retrieval!"]
]
create_table(s20, 0.6, 1.15, 8.8, 2.4, table_headers, table_rows, [2.5, 2.3, 4.0])

# Explanatory card below
add_card(s20, 0.6, 3.75, 8.8, 1.4, bg_color=LIGHT_BG, border_color=BORDER_COL)
tb_dg = s20.shapes.add_textbox(Inches(0.8), Inches(3.85), Inches(8.4), Inches(1.2))
tf_dg = tb_dg.text_frame
tf_dg.word_wrap = True

p = tf_dg.paragraphs[0]
p.text = "Ý nghĩa mang tính quyết định của thí nghiệm điều tra:"
p.font.bold = True
p.font.size = Pt(11)
p.font.color.rgb = NAVY

p = tf_dg.add_paragraph()
p.text = "• Nhóm đã tự cài đặt và chạy thực nghiệm SemViQA gốc trên cả hai bộ dữ liệu để kiểm chứng.\n• Phát hiện: Sự suy giảm 24.12% chứng minh các mô hình Encoder truyền thống không thể áp dụng trực tiếp cho báo chí thực tế do giới hạn cửa sổ ngữ cảnh.\n• Đây là lý do nhóm quyết định xây dựng kiến trúc SER lai ghép (BGE-M3) kết hợp LLM thế hệ mới có cửa sổ ngữ cảnh lớn."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

# ==============================================================================
# SLIDE 21: KẾT QUẢ THỰC NGHIỆM TRUY XUẤT
# ==============================================================================
s21 = prs.slides.add_slide(blank_layout)
add_header(s21, "Đánh giá thành phần: Hiệu năng mô-đun Truy xuất (SER Recall@k)", "Phần 5: Thực nghiệm điều tra & Kết quả", 21)

# Left Image: retrieval_comparison.png
add_card(s21, 0.6, 1.15, 4.8, 4.0, bg_color=WHITE, border_color=BORDER_COL)
ret_img = r'E:\VanDe_AI\docs\assets\retrieval_comparison.png'
add_image_fit(s21, ret_img, 0.7, 1.25, 4.6, 3.8)

# Right Details
add_card(s21, 5.55, 1.15, 3.85, 4.0, bg_color=WHITE, border_color=BORDER_COL)
tb_ret = s21.shapes.add_textbox(Inches(5.7), Inches(1.3), Inches(3.55), Inches(3.7))
tf_ret = tb_ret.text_frame
tf_ret.word_wrap = True

p = tf_ret.paragraphs[0]
p.text = "Kết quả đo lường Recall@k trên ViWikiFC:"
p.font.bold = True
p.font.size = Pt(11)
p.font.color.rgb = NAVY

p = tf_ret.add_paragraph()
p.text = "• Ở ngưỡng k = 5:\nCả BM25 và BGE-M3 đều đạt tỷ lệ tìm thấy bằng chứng vàng xấp xỉ 99.7% – 100% đối với ngữ cảnh câu ngắn của Wikipedia.\n\n• Ở ngưỡng k = 3:\nBGE-M3 thể hiện ưu thế vượt trội với Recall đạt 99.0% so với 97.3% của BM25.\n\n• Nhận định thực nghiệm:\nTruy xuất từ vựng BM25 hoạt động tốt khi câu ngắn có từ khóa cụ thể; nhưng BGE-M3 thể hiện năng lực hiểu ngữ nghĩa tốt hơn nhiều khi áp dụng trên các bài báo thời sự dài (ViFactCheck)."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

# ==============================================================================
# SLIDE 22: KẾT QUẢ FULL PIPELINE LẦN ĐẦU (TIẾN ĐỘ THẬT)
# ==============================================================================
s22 = prs.slides.add_slide(blank_layout)
add_header(s22, "Kết quả thực nghiệm Full Pipeline lần đầu: Số liệu tiến độ thực tế", "Phần 5: Thực nghiệm điều tra & Kết quả", 22)

# Top Status Banner
add_card(s22, 0.6, 1.15, 8.8, 0.5, bg_color=RGBColor(241, 245, 249), border_color=BORDER_COL)
tb_ban = s22.shapes.add_textbox(Inches(0.8), Inches(1.22), Inches(8.4), Inches(0.35))
p_ban = tb_ban.text_frame.paragraphs[0]
p_ban.text = "BÁO CÁO TIẾN ĐỘ TRUNG THỰC: ĐÂY LÀ KẾT QUẢ CHẠY ĐỢT 1 TRÊN 3.538 MẪU TEST, KHÔNG PHẢI SỐ LIỆU KỲ VỌNG"
p_ban.font.bold = True
p_ban.font.size = Pt(9.5)
p_ban.font.color.rgb = NAVY

# Table of Results
table_headers = ["Tập dữ liệu kiểm thử", "Số lượng mẫu test", "Số mẫu dự đoán đúng", "Độ chính xác (Accuracy)", "Nhận xét sơ bộ"]
table_rows = [
    ["Tổng hợp toàn bộ tập test", "3.538 mẫu", "1.646 mẫu", "46.52%", "Thấp hơn baseline SemViQA (80.82%); phản ánh zero-shot small LLM"],
    ["Phân tập ViWikiFC (Bách khoa)", "2.091 mẫu", "1.031 mẫu", "49.31%", "Đạt gần 50%; mô hình dễ bắt từ khóa trên ngữ cảnh ngắn"],
    ["Phân tập ViFactCheck (Báo chí)", "1.447 mẫu", "615 mẫu", "42.50%", "Bị ảnh hưởng nặng bởi độ dài context và hiện tượng Supports bias"]
]
create_table(s22, 0.6, 1.8, 8.8, 1.8, table_headers, table_rows, [2.3, 1.3, 1.3, 1.6, 2.3])

# Bottom Analysis Card
add_card(s22, 0.6, 3.8, 8.8, 1.35, bg_color=WHITE, border_color=BORDER_COL)
tb_res = s22.shapes.add_textbox(Inches(0.8), Inches(3.9), Inches(8.4), Inches(1.15))
tf_res = tb_res.text_frame
tf_res.word_wrap = True

p = tf_res.paragraphs[0]
p.text = "Đánh giá của nhóm về kết quả chạy đợt 1:"
p.font.bold = True
p.font.size = Pt(10.5)
p.font.color.rgb = NAVY

p = tf_res.add_paragraph()
p.text = "• Mặc dù độ chính xác 46.52% chưa đạt như mong muốn của đồ án hoàn chỉnh, việc chạy thành công trên toàn bộ 3.538 mẫu test đã giúp nhóm thu thập đầy đủ log suy luận để tiến hành phân tích lỗi có phương pháp (Error Analysis).\n• Đã khoanh vùng được 2 nguyên nhân cốt lõi gây sụt giảm hiệu năng: Lỗi cú pháp format JSON (6.5%) và lỗi thiên vị đồng thuận ('Supports bias') của mô hình Qwen2.5-3B."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

# ==============================================================================
# SLIDE 23: PHÂN TÍCH NGUYÊN NHÂN LỖI HỆ THỐNG
# ==============================================================================
s23 = prs.slides.add_slide(blank_layout)
add_header(s23, "Phân tích nguyên nhân lỗi hệ thống (Root-Cause Error Analysis)", "Phần 5: Thực nghiệm điều tra & Kết quả", 23)

# Left Paper Diagram: error_analysis.png from ViFactCheck
add_card(s23, 0.6, 1.15, 4.25, 4.0, bg_color=WHITE, border_color=BORDER_COL)
err_img = r'E:\VanDe_AI\docs\assets\vifactcheck_figs\error_analysis.png'
add_image_fit(s23, err_img, 0.7, 1.25, 4.05, 3.8)

# Right 2 Error Explanations
add_card(s23, 5.05, 1.15, 4.35, 4.0, bg_color=WHITE, border_color=BORDER_COL)
tb_err = s23.shapes.add_textbox(Inches(5.2), Inches(1.3), Inches(4.05), Inches(3.7))
tf_err = tb_err.text_frame
tf_err.word_wrap = True

p = tf_err.paragraphs[0]
p.text = "2 Lỗi hệ thống cốt tử được xác định:"
p.font.bold = True
p.font.size = Pt(11)
p.font.color.rgb = NAVY

p = tf_err.add_paragraph()
p.text = "1. Lỗi định dạng cú pháp JSON (6.5% số mẫu):\n• Mô hình sinh văn bản tự do ngoài cặp ngoặc nhọn JSON (ví dụ: 'Dưới đây là kết quả kiểm chứng: {...}').\n• Dẫn đến lỗi json.loads() parser crash, làm mất điểm đáng tiếc ở các ca mô hình đã suy luận đúng."
p.font.size = Pt(9.5)
p.font.color.rgb = RED_TEXT

p = tf_err.add_paragraph()
p.text = "2. Thiên vị đồng thuận ('Supports bias') của Small LLM:\n• Qwen2.5-3B chỉ so khớp chủ đề chung: Khi thấy bài báo có nhắc đến cùng thực thể hoặc sự kiện, mô hình vội vã kết luận SUPPORTS.\n• Bỏ qua chi tiết vi mô: Sai lệch về con số, năm tháng, đơn vị đo, hoặc sắc thái phủ định bị mô hình xem nhẹ.\n• Đây là hiện tượng kinh điển của LLM cỡ nhỏ khi làm bài toán NLI."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

# ==============================================================================
# SLIDE 24: BIỆN PHÁP KHẮC PHỤC - KỸ NGHỆ PROMPT V2
# ==============================================================================
s24 = prs.slides.add_slide(blank_layout)
add_header(s24, "Biện pháp khắc phục đang triển khai: Kỹ nghệ Prompting v2", "Phần 5: Thực nghiệm điều tra & Kết quả", 24)

sol_data = [
    ("1. Ràng buộc chống Supports bias (Anti-Supports Bias Constraints)", "Bổ sung điều khoản nghiêm ngặt trong System Prompt: 'Chỉ được chọn SUPPORTS khi và chỉ khi TẤT CẢ con số, mốc thời gian, tên riêng KHỚP CHÍNH XÁC 100%. Nếu có bất kỳ sai lệch nào dù nhỏ, phải chọn REFUTED; nếu không đề cập, phải chọn NOT_ENOUGH_INFO'."),
    ("2. Cơ chế Few-shot Phản chứng (Counter-examples In-Context)", "Đưa trực tiếp 3 cặp ví dụ đối chứng mẫu vào prompt, minh họa rõ ràng các trường hợp 'cùng chủ đề nhưng khác con số' để dạy mô hình không được rơi vào bẫy Supports bias."),
    ("3. Tối ưu Tokens & Bộ bóc tách dự phòng (Regex Fallback Parser)", "Giảm max_new_tokens từ 512 xuống 256 để mô hình tập trung suy luận cô đọng; đồng thời cài đặt regex extractor tự động bóc tách JSON bên trong text tự do để cứu vãn 6.5% lỗi cú pháp.")
]

for idx, (title, desc) in enumerate(sol_data):
    row_top = 1.15 + idx * 1.05
    add_card(s24, 0.6, row_top, 8.8, 0.95, bg_color=WHITE, border_color=BORDER_COL)
    add_badge(s24, 0.8, row_top + 0.15, 0.35, 0.28, str(idx + 1), GREEN_TEXT, WHITE)
    
    tb = s24.shapes.add_textbox(Inches(1.25), Inches(row_top + 0.1), Inches(8.0), Inches(0.8))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = 'Cambria'
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = NAVY
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(9.5)
    p.font.color.rgb = DARK_GRAY

# Bottom Status
add_card(s24, 0.6, 4.45, 8.8, 0.8, bg_color=RGBColor(236, 253, 245), border_color=RGBColor(187, 247, 208))
tb_cur = s24.shapes.add_textbox(Inches(0.8), Inches(4.5), Inches(8.4), Inches(0.7))
p_cur = tb_cur.text_frame.paragraphs[0]
p_cur.text = "Tiến độ hiện tại: Nhóm đã viết xong Prompt v2 và đang chạy kiểm thử nghiệm thu trên tập con 150 mẫu (50 mẫu/mỗi nhãn) trước khi chạy lại full pipeline 3.538 mẫu."
p_cur.font.bold = True
p_cur.font.size = Pt(10)
p_cur.font.color.rgb = GREEN_TEXT

# ==============================================================================
# SLIDE 25: KHUNG ĐÁNH GIÁ ABLATION STUDY
# ==============================================================================
s25 = prs.slides.add_slide(blank_layout)
add_header(s25, "Nghiên cứu thành phần: Khung đánh giá Ablation Study", "Phần 5: Thực nghiệm điều tra & Kết quả", 25)

# Left Image: ablation_study_chart.png
add_card(s25, 0.6, 1.15, 4.8, 4.0, bg_color=WHITE, border_color=BORDER_COL)
abl_img = r'E:\VanDe_AI\docs\assets\ablation_study_chart.png'
add_image_fit(s25, abl_img, 0.7, 1.25, 4.6, 3.8)

# Right Text Details
add_card(s25, 5.55, 1.15, 3.85, 4.0, bg_color=WHITE, border_color=BORDER_COL)
tb_abl = s25.shapes.add_textbox(Inches(5.7), Inches(1.3), Inches(3.55), Inches(3.7))
tf_abl = tb_abl.text_frame
tf_abl.word_wrap = True

p = tf_abl.paragraphs[0]
p.text = "3 Cấu hình thực nghiệm đối chứng:"
p.font.bold = True
p.font.size = Pt(11)
p.font.color.rgb = NAVY

p = tf_abl.add_paragraph()
p.text = "• Cấu hình 1: LLM thuần túy (Không RAG)\nMô hình chỉ dựa vào tham số nội tại -> Sụp đổ hoàn toàn nhãn NEI (F1 17.3%), Strict Accuracy = 0.0% do không có bằng chứng.\n\n• Cấu hình 2: RAG 1 bước truyền thống\nTruy xuất ngữ cảnh và yêu cầu LLM phân loại trực tiếp 3 nhãn -> Mắc kẹt ở Supports bias và nhầm lẫn mốc thời gian.\n\n• Cấu hình 3: SER + TVC + RAG (Đề xuất)\nPhân rã TVC 2 bước độc lập và chuẩn hóa Prompt v2 -> Kỳ vọng cải thiện vượt bậc độ chính xác toàn trình."
p.font.size = Pt(9.5)
p.font.color.rgb = DARK_GRAY

# ==============================================================================
# SLIDE 26: KẾ HOẠCH CÔNG VIỆC TIẾP THEO (ROADMAP)
# ==============================================================================
s26 = prs.slides.add_slide(blank_layout)
add_header(s26, "Kế hoạch công việc tiếp theo & Lộ trình hoàn thiện", "Phần 6: Kế hoạch & Đóng góp khoa học", 26)

plan_data = [
    ("Nhiệm vụ 1: Hoàn tất nghiệm thu Prompt v2 & Chạy lại Full Pipeline", "Thời hạn: Tuần 1", "Chạy xong 150 mẫu test Prompt v2 -> Kiểm tra tỷ lệ lỗi format và cải thiện F1 nhãn Refutes -> Chạy lại full test 3.538 mẫu."),
    ("Nhiệm vụ 2: Đánh giá Scaling Effect với Qwen2.5-7B NF4 (4-bit)", "Thời hạn: Tuần 2", "Nâng cấp LLM backbone từ 3B lên 7B để kiểm tra xem năng lực suy luận logic của 7B có giải quyết triệt để Supports bias hay không."),
    ("Nhiệm vụ 3: Hoàn thiện báo cáo đồ án (Chương 2, Chương 5)", "Thời hạn: Tuần 3", "Viết sâu Chương 2 (Related Work chi tiết về RAG fact-checking), hoàn tất bảng số liệu đối chuẩn cuối cùng và biểu đồ ma trận nhầm lẫn."),
    ("Nhiệm vụ 4: Đóng gói mã nguồn & Xây dựng bản Demo giao diện", "Thời hạn: Tuần 4", "Đóng gói API FastAPI + Giao diện Streamlit tương tác cho phép người dùng nhập Claim và nhận phán quyết kèm trích dẫn thời gian thực.")
]

for idx, (title, deadline, desc) in enumerate(plan_data):
    row_top = 1.15 + idx * 0.95
    add_card(s26, 0.6, row_top, 8.8, 0.85, bg_color=WHITE, border_color=BORDER_COL)
    add_badge(s26, 0.8, row_top + 0.15, 1.2, 0.28, deadline, RGBColor(238, 242, 255), ACCENT_BLUE)
    
    tb = s26.shapes.add_textbox(Inches(2.1), Inches(row_top + 0.1), Inches(7.1), Inches(0.7))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = 'Cambria'
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = NAVY
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(9.5)
    p.font.color.rgb = DARK_GRAY

# ==============================================================================
# SLIDE 27: ĐÓNG GÓP KHOA HỌC DỰ KIẾN
# ==============================================================================
s27 = prs.slides.add_slide(blank_layout)
add_header(s27, "Đóng góp khoa học dự kiến của đề tài", "Phần 6: Kế hoạch & Đóng góp khoa học", 27)

contrib_data = [
    ("1. Định lượng hạn chế Domain Gap của Encoder", "Lần đầu tiên thực nghiệm và chỉ rõ sự sụt giảm 24.12 điểm % của SOTA SemViQA khi chuyển từ Wikipedia sang báo chí thời sự do giới hạn cửa sổ ngữ cảnh 384 tokens."),
    ("2. Chứng minh vai trò tất yếu của Semantic Dense Retrieval", "Chứng minh bằng thực nghiệm rằng BM25 lexical retrieval không đủ khả năng xử lý bài báo dài; sự kết hợp BGE-M3 + RRF + Cross-Encoder là bắt buộc để đạt hiệu năng cao."),
    ("3. Bài học thực nghiệm về Prompt Engineering cho Small LLM", "Phát hiện và đề xuất giải pháp kỹ thuật cụ thể (ràng buộc nghiêm ngặt + few-shot counter-examples) để khắc phục hiện tượng 'Supports bias' của LLM trong kiểm chứng thông tin tiếng Việt.")
]

for idx, (title, desc) in enumerate(contrib_data):
    row_top = 1.15 + idx * 1.25
    add_card(s27, 0.6, row_top, 8.8, 1.15, bg_color=WHITE, border_color=BORDER_COL)
    add_badge(s27, 0.8, row_top + 0.2, 0.4, 0.35, f"0{idx+1}", TEAL, WHITE)
    
    tb = s27.shapes.add_textbox(Inches(1.35), Inches(row_top + 0.15), Inches(7.8), Inches(0.95))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = 'Cambria'
    p.font.bold = True
    p.font.size = Pt(12)
    p.font.color.rgb = NAVY
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(10)
    p.font.color.rgb = DARK_GRAY

# ==============================================================================
# SLIDE 28: KẾT LUẬN & Q&A
# ==============================================================================
s28 = prs.slides.add_slide(blank_layout)
add_header(s28, "Kết luận tiến độ & Phiên thảo luận Q&A", "Phần 6: Kế hoạch & Đóng góp khoa học", 28)

add_card(s28, 0.6, 1.15, 8.8, 2.7, bg_color=WHITE, border_color=BORDER_COL)

tb_c = s28.shapes.add_textbox(Inches(0.9), Inches(1.35), Inches(8.2), Inches(2.3))
tf_c = tb_c.text_frame
tf_c.word_wrap = True

p = tf_c.paragraphs[0]
p.text = "Tóm lược 3 thông điệp chính của buổi Báo cáo Tiến độ:"
p.font.bold = True
p.font.size = Pt(12)
p.font.color.rgb = NAVY

p = tf_c.add_paragraph()
p.text = "✓ Đã hoàn thành 100% việc chuẩn hóa và hợp nhất 2 bộ dữ liệu lớn (ViWikiFC + ViFactCheck) với kho 18.828 văn bản tri thức.\n✓ Đã xây dựng hoàn chỉnh và chạy thông suốt pipeline toàn trình SER + TVC + RAG trên 3.538 mẫu kiểm thử.\n✓ Báo cáo trung thực số liệu vòng 1 (46.52%), đã định vị chính xác 2 nguyên nhân gốc rễ và đang triển khai giải pháp Prompt v2 đúng lộ trình."
p.font.size = Pt(10.5)
p.font.color.rgb = DARK_GRAY

# Thank you card bottom
add_card(s28, 0.6, 4.0, 8.8, 1.25, bg_color=RGBColor(241, 245, 249), border_color=BORDER_COL)
add_image_fit(s28, huit_logo_path, 0.8, 4.15, 0.95, 0.95)

tb_t = s28.shapes.add_textbox(Inches(1.9), Inches(4.1), Inches(7.3), Inches(1.05))
tf_t = tb_t.text_frame
tf_t.word_wrap = True

p = tf_t.paragraphs[0]
p.text = "Trân trọng cảm ơn TS. Trần Khải Thiện và Hội đồng!"
p.font.bold = True
p.font.size = Pt(13)
p.font.color.rgb = NAVY

p = tf_t.add_paragraph()
p.text = "Kính mong nhận được sự nhận xét, góp ý quý báu của Thầy để nhóm hoàn thiện đồ án ở mức xuất sắc nhất.\nNhóm sẵn sàng trả lời các câu hỏi trong phần Q&A."
p.font.size = Pt(10)
p.font.color.rgb = DARK_GRAY

# Save presentation
prs.save(OUTPUT_PPTX)
print(f"Successfully generated {OUTPUT_PPTX} with {len(prs.slides)} slides!")
