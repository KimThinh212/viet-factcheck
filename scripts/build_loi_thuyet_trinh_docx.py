# -*- coding: utf-8 -*-
"""
Script to generate Loi_thuyet_trinh_VanDe_AI_TienDo.docx
Following the exact format and tone of E:\ComputerVision\Loi_thuyet_trinh_VisionMamba_KAN.docx
Based on HUIT_TinGiaLLM_TienDo.pptx (28 slides) and TinGiaLLM_HoanChinh.docx
Expanded by 20% to 50% with comprehensive technical depth, clear Input/Output, formulas, and empirical data.
"""

import os
import shutil
import docx
from docx.shared import Inches, Pt, RGBColor

OUTPUT_PATH_DOCS = r'E:\VanDe_AI\docs\Loi_thuyet_trinh_VanDe_AI_TienDo.docx'
OUTPUT_PATH_ROOT = r'E:\VanDe_AI\Loi_thuyet_trinh_VanDe_AI_TienDo.docx'

doc = docx.Document()

# Set margins matching Loi_thuyet_trinh_VisionMamba_KAN.docx (top=0.7", bottom=0.7", left=0.85", right=0.85")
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
style_h2.paragraph_format.space_before = Pt(14)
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

def add_slide(title, paragraphs):
    doc.add_paragraph(title, style='Heading 2')
    for p_text in paragraphs:
        p = doc.add_paragraph(p_text, style='Normal')
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(6)

# ==============================================================================
# SLIDE SCRIPT DEFINITIONS (SLIDES 01 TO 28)
# ==============================================================================

slides_scripts = [
    # Slide 01
    (
        "Slide 01  Mô hình ngôn ngữ lớn cho phát hiện tin giả và kiểm chứng thông tin tiếng Việt",
        [
            "Kính chào Thầy hướng dẫn TS. Nguyễn Thanh Long và toàn thể các bạn sinh viên. "
            "Hôm nay, đại diện cho nhóm nghiên cứu gồm 3 thành viên: Nguyễn Hữu Trí, Võ Bạch Kim Thịnh và Trần Nguyên Khải, "
            "thuộc Bộ môn Trí tuệ Nhân tạo, Khoa Công nghệ Thông tin, Trường Đại học Công Thương Thành phố Hồ Chí Minh, "
            "em xin phép trình bày buổi Báo cáo tiến độ đồ án môn học Các vấn đề hiện đại trong Trí tuệ Nhân tạo "
            "với đề tài: 'Mô hình ngôn ngữ lớn cho phát hiện tin giả và kiểm chứng thông tin tiếng Việt'.",

            "Đề tài của nhóm tập trung vào việc nghiên cứu và xây dựng một hệ thống kiểm chứng thông tin tự động toàn trình "
            "dựa trên kiến trúc RAG lai ghép đa kênh kết hợp giữa thuật toán BM25 và mô hình biểu diễn ngữ nghĩa BGE-M3, "
            "cùng cơ chế phân loại hai bước TVC nhằm giải cứu hiện tượng sụp đổ nhãn 'Not Enough Information', "
            "và khai thác năng lực suy luận Chain-of-Thought của mô hình ngôn ngữ lớn Qwen2.5 để sinh lời giải thích minh bạch bằng tiếng Việt.",

            "Do đây là buổi báo cáo tiến độ vòng 1, mục tiêu cốt lõi của nhóm là trình bày rõ ràng cơ sở lý luận khoa học, "
            "quy trình thu thập và chuẩn hóa dữ liệu quy mô lớn, phân tích chi tiết quy cách Input và Output của hệ thống, "
            "đồng thời công bố trung thực các số liệu đo lường thực tế lần đầu trên toàn bộ 3.538 mẫu kiểm thử. "
            "Qua đó, nhóm sẽ bóc tách các điểm nghẽn hệ thống đã phát hiện và đề xuất giải pháp kỹ nghệ Prompting v2 đang được tích cực triển khai."
        ]
    ),

    # Slide 02
    (
        "Slide 02  Nội dung trình bày",
        [
            "Bài báo cáo tiến độ của nhóm hôm nay được cấu trúc thành sáu phần logic chặt chẽ, dẫn dắt người nghe đi từ bối cảnh cấp thiết đến các kết quả thực nghiệm và lộ trình hoàn thiện.",

            "Phần thứ nhất làm rõ bối cảnh bùng nổ của tin giả do AI tạo ra và phân định bản chất khoa học giữa phát hiện tin giả truyền thống và kiểm chứng thông tin chuẩn FEVER. "
            "Phần thứ hai đặc tả chi tiết quy cách Input và Output có cấu trúc, kèm theo bốn ca kiểm chứng thực tế minh họa trực quan cho ba nhãn phán quyết và bài học bẫy suy luận thời gian. "
            "Phần thứ ba phân tích hai bộ benchmark tiếng Việt nền tảng là ViWikiFC và ViFactCheck (AAAI 2025), cùng quy trình chuẩn hóa dữ liệu bốn bước giải quyết bài toán độ dài ngữ cảnh vượt ngưỡng.",

            "Phần thứ tư đi sâu vào kiến trúc ba mô-đun SER, TVC, RAG CoT và thuyết minh sơ đồ hoạt động trực quan do AI thiết kế. "
            "Phần thứ năm là trọng tâm của buổi báo cáo tiến độ: công bố thẳng thắn kết quả thực nghiệm vòng 1 trên 3.538 mẫu test, bóc tách hai lỗi hệ thống cốt tử là lỗi format JSON và lỗi 'Supports bias' của mô hình ngôn ngữ nhỏ, cùng phương pháp khắc phục Prompt v2. "
            "Và phần cuối cùng tổng kết lộ trình bốn tuần hoàn thiện đồ án và các đóng góp khoa học dự kiến."
        ]
    ),

    # Slide 03
    (
        "Slide 03  Bối cảnh: Sự bùng nổ tin giả và giới hạn phát hiện truyền thống",
        [
            "Thưa Thầy và các bạn, với sự bùng nổ mạnh mẽ của các mô hình ngôn ngữ lớn và trí tuệ nhân tạo tạo sinh (Generative AI) như ChatGPT hay LLaMA, "
            "vấn nạn tin giả trên không gian mạng hiện nay đã bước sang một giai đoạn hoàn toàn mới với mức độ tinh vi và nguy hiểm chưa từng có.",

            "Trước đây, tin giả do con người tạo ra thường mang cảm xúc kích động, chứa nhiều lỗi chính tả, ngữ pháp vụng về hoặc sử dụng văn phong giật gân, "
            "giúp các bộ phân loại văn phong cổ điển dễ dàng nhận biết. "
            "Tuy nhiên, tin giả do LLM sinh ra sở hữu văn phong trau chuốt, ngữ pháp hoàn hảo, lập luận bề mặt chặt chẽ và ngụy trang rất khéo léo dưới dạng các bài báo khoa học hoặc tin tức thời sự chính thống. "
            "Hiện tượng ảo giác (hallucination) của mô hình khiến thông tin bịa đặt nghe vô cùng thuyết phục, lan truyền với tốc độ chóng mặt trong các lĩnh vực nhạy cảm như y tế, tài chính và chính sách xã hội tại Việt Nam.",

            "Thực tế này khiến các hướng tiếp cận phát hiện tin giả nhị phân truyền thống (Fake News Detection: Real vs Fake) hoàn toàn bị vô hiệu hóa, "
            "bởi các mô hình đó chỉ dựa vào bề mặt từ vựng và hoạt động như một 'hộp đen' không thể đưa ra bằng chứng đối chứng. "
            "Vì vậy, hướng đi tất yếu và duy nhất là phải chuyển dịch căn bản sang 'Kiểm chứng thông tin dựa trên bằng chứng' (Fact Verification), "
            "trong đó mọi phát biểu đều phải được đối soát trực tiếp với kho dữ kiện sự thật tin cậy để đưa ra kết luận có căn cứ chứng minh minh bạch."
        ]
    ),

    # Slide 04
    (
        "Slide 04  Phân định: Phát hiện tin giả khác Kiểm chứng thông tin",
        [
            "Để định vị chính xác bài toán của đề tài, slide này làm rõ sự khác biệt bản chất giữa Phát hiện tin giả truyền thống, "
            "Kiểm chứng thông tin chuẩn FEVER quốc tế, và Phương pháp đề xuất của nhóm thông qua sáu tiêu chí khoa học.",

            "Về bản chất bài toán, phát hiện tin giả truyền thống chỉ là bài toán phân loại nhị phân hai nhãn Thật hoặc Giả, mang tính phán đoán cảm tính và thiếu căn cứ. "
            "Trong khi đó, kiểm chứng thông tin là bài toán Suy luận ngôn ngữ tự nhiên (NLI) với ba nhãn khách quan: Supports (Ủng hộ), Refutes (Bác bỏ), và Not Enough Information (Không đủ thông tin). "
            "Về đầu vào, nếu như phương pháp truyền thống chỉ nhận một bài đăng đơn lẻ, thì kiểm chứng chuẩn mực yêu cầu cặp Claim và Evidence. "
            "Điểm đột phá trong phương pháp của nhóm là cho phép người dùng nhập bất kỳ phát biểu tiếng Việt nào, hệ thống sẽ tự động kích hoạt đường ống truy xuất đa kênh để tìm bằng chứng trong kho tri thức mở.",

            "Đặc biệt, về khả năng giải thích, các mô hình nhị phân là chiếc hộp đen không thể lý giải nguyên nhân. "
            "Hệ thống của nhóm không chỉ xác định nhãn phán quyết kèm điểm tin cậy, mà còn trích dẫn chính xác các câu bằng chứng nguyên văn và sinh chuỗi lập luận Chain-of-Thought bằng tiếng Việt tự nhiên. "
            "Nhờ đó, hệ thống có khả năng ứng phó bền vững với các dạng tin giả tinh vi do Generative AI tạo ra."
        ]
    ),

    # Slide 05
    (
        "Slide 05  Đặc tả bài toán: Quy cách Input & Output chuẩn hóa",
        [
            "Slide này trình bày quy cách kỹ thuật chuẩn xác về Input và Output của bài toán, tạo nền tảng vững chắc cho việc xây dựng và tích hợp hệ thống vào thực tế.",

            "Về ĐẦU VÀO (INPUT), hệ thống tiếp nhận hai thành phần chính: "
            "Thứ nhất là một phát biểu tiếng Việt tự nhiên cần kiểm chứng (Claim), có thể là một câu khẳng định ngắn hoặc một đoạn văn bản trích từ mạng xã hội hay báo chí. "
            "Thứ hai là kho tri thức đối soát (Raw Context / Corpus) gồm 18.828 tài liệu bách khoa toàn thư Wikipedia tiếng Việt và bài báo thời sự chính thống. "
            "Một nguyên tắc bắt buộc mà nhóm tuân thủ là hệ thống phải tự tìm bằng chứng trên văn bản thô, hoàn toàn không được cung cấp sẵn câu bằng chứng vàng để đảm bảo tính thực tế.",

            "Về QUY TRÌNH XỬ LÝ TRUNG GIAN, phát biểu Claim được đưa qua mô-đun SER để truy xuất và tái xếp hạng chọn ra Top-3 câu bằng chứng liên quan nhất, "
            "sau đó đưa qua mô-đun TVC để lọc tính đầy đủ của dữ kiện trước khi xác minh lập trường ủng hộ hay bác bỏ.",

            "Về ĐẦU RA (OUTPUT), hệ thống xuất kết quả được ép khuôn nghiêm ngặt theo lược đồ Pydantic JSON Schema gồm bốn trường dữ liệu cốt lõi: "
            "Trường 'verdict' chứa một trong ba nhãn chuẩn: SUPPORTED, REFUTED, hoặc NOT_ENOUGH_INFO. "
            "Trường 'confidence_score' thể hiện độ tin cậy của phán quyết dưới dạng số thực từ 0.0 đến 1.0. "
            "Trường 'evidence_sentences' chứa danh sách các câu bằng chứng trích dẫn nguyên văn từ tài liệu nguồn. "
            "Và trường 'cot_rationale' lưu trữ chuỗi lập luận Chain-of-Thought giải thích chi tiết từng bước bằng tiếng Việt tự nhiên, kèm thời gian xử lý thực tế dưới 2 giây."
        ]
    ),

    # Slide 06
    (
        "Slide 06  Ví dụ thực tế 1: Phán quyết SUPPORTED (Ủng hộ sự thật)",
        [
            "Để minh họa trực quan quy trình vận hành và kiểm tra tính xác thực của hệ thống, nhóm trích xuất một trường hợp kiểm chứng thực tế điển hình thuộc nhãn SUPPORTED trên miền tri thức bách khoa.",

            "Đầu vào của hệ thống là phát biểu: 'Đại học Quốc gia Hà Nội được thành lập trên cơ sở tổ chức lại các trường đại học lớn tại thủ đô vào năm 1993.' "
            "Khi nhận phát biểu này, mô-đun SER đã truy xuất từ kho ngữ liệu Wikipedia câu bằng chứng Top-1 có điểm tương quan cao nhất: "
            "'Năm 1993, Chính phủ ban hành Nghị định thành lập Đại học Quốc gia Hà Nội trên cơ sở sắp xếp, tổ chức lại một số trường đại học lớn trên địa bàn Hà Nội.'",

            "Quá trình suy luận của mô-đun TVC diễn ra qua hai bước chặt chẽ: "
            "Tại Bước 1 (Bộ lọc tính đầy đủ - Sufficiency Filter), mô hình kiểm tra xem bằng chứng có cung cấp đủ thông tin về đối tượng, hành động và thời gian hay không. Do bằng chứng có đầy đủ thực thể và mốc năm 1993, hệ thống xác nhận SUFFICIENT. "
            "Chuyển sang Bước 2 (Xác minh lập trường - Stance Verification), mô hình đối chiếu nội dung: hành động 'sắp xếp, tổ chức lại một số trường đại học lớn' hoàn toàn trùng khớp với 'tổ chức lại các trường đại học lớn', và mốc năm 1993 là chính xác tuyệt đối. "
            "Hệ thống đưa ra phán quyết SUPPORTED với điểm tin cậy cao 0.96, trích dẫn câu văn trên làm căn cứ và xuất chuỗi giải thích mạch lạc."
        ]
    ),

    # Slide 07
    (
        "Slide 07  Ví dụ thực tế 2 & 3: Phán quyết REFUTED & NOT ENOUGH INFO",
        [
            "Slide này thể hiện năng lực của hệ thống trong việc xử lý hai tình huống phức tạp hơn rất nhiều: phát hiện tin xuyên tạc sự thật (REFUTED) và xử lý tình trạng thiếu căn cứ kiểm chứng (NOT ENOUGH INFO).",

            "Ở trường hợp thứ nhất thuộc nhãn REFUTED: "
            "Phát biểu đầu vào là: 'Việt Nam là quốc gia không có đường biên giới trên đất liền với Cộng hòa Nhân dân Trung Hoa.' "
            "Mô-đun SER đã truy xuất được câu bằng chứng xác thực: 'Đường biên giới trên đất liền giữa Việt Nam và Trung Quốc có chiều dài khoảng 1.449,566 km, trải dài qua 7 tỉnh phía Bắc của Việt Nam.' "
            "Chuỗi suy luận Chain-of-Thought bóc tách rõ ràng: bằng chứng khẳng định hai quốc gia có đường biên giới trên bộ dài gần 1.500 km qua bảy tỉnh, đối lập trực tiếp và phủ định hoàn toàn từ 'không có' trong phát biểu. "
            "Hệ thống gán nhãn REFUTED với độ tin cậy gần như tuyệt đối là 0.98.",

            "Ở trường hợp thứ hai thuộc nhãn NOT ENOUGH INFO: "
            "Phát biểu đầu vào là: 'Bác sĩ Alexandre Yersin đã từng đạt giải Nobel Y học nhờ các công trình nghiên cứu về vi khuẩn dịch hạch tại Việt Nam.' "
            "Bằng chứng SER tìm thấy xác nhận Yersin là bác sĩ phát hiện trực khuẩn dịch hạch Yersinia pestis năm 1894 tại Hồng Kông và có nhiều năm nghiên cứu tại Nha Trang. "
            "Tuy nhiên, ngữ cảnh hoàn toàn KHÔNG đề cập đến việc ông có từng được trao giải Nobel hay không. "
            "Nhờ bộ lọc TVC Bước 1, hệ thống nhận diện trạng thái INSUFFICIENT và lập tức DỪNG lại để gán nhãn NOT_ENOUGH_INFO với điểm tin cậy 0.89. "
            "Nếu không có bước chặn này, các LLM thông thường sẽ mắc lỗi suy diễn quá đà (over-inference) và tự bịa đặt rằng ông đã đạt giải Nobel."
        ]
    ),

    # Slide 08
    (
        "Slide 08  Ví dụ thực tế 4: Phân tích sai sót & Bẫy suy luận thời gian",
        [
            "Đây là một ca nghiên cứu trường hợp sai sót (Error Case Study) điển hình nhưng mang lại bài học thiết kế vô cùng sâu sắc cho nhóm trong quá trình thực nghiệm.",

            "Phát biểu kiểm chứng là: 'Thành phố Đà Nẵng đã trở thành đô thị loại 1 trực thuộc Trung ương trước khi bước sang thế kỷ 21.' "
            "Đoạn văn trích xuất từ báo chí cung cấp hai mốc dữ kiện: 'Ngày 6 tháng 11 năm 1996, Quốc hội khóa IX ra Nghị quyết tách tỉnh Quảng Nam - Đà Nẵng thành hai đơn vị hành chính độc lập. Đến năm 2003, Đà Nẵng được Thủ tướng Chính phủ công nhận là đô thị loại 1 trực thuộc Trung ương.'",

            "Khi đưa qua mô hình RAG một bước truyền thống, mô hình đã DỰ ĐOÁN SAI thành NOT ENOUGH INFO. "
            "Nguyên nhân là do mô hình bị bối rối giữa hai mốc năm 1996 và năm 2003, đồng thời thiếu năng lực suy luận số học thời gian nên không xác định được năm 2003 nằm trước hay sau thế kỷ 21.",

            "Ngược lại, mô hình đề xuất TVC hai bước kết hợp CoT đã giải quyết thành công: "
            "Tại Bước 1, mô hình xác định dữ kiện đã đủ vì có mốc công nhận đô thị loại 1 là năm 2003. "
            "Tại Bước 2, chuỗi suy luận logic bóc tách rõ ràng: thế kỷ 21 bắt đầu từ ngày 01 tháng 01 năm 2001; do đó mốc năm 2003 thuộc thế kỷ 21, mâu thuẫn hoàn toàn với khẳng định 'trước khi bước sang thế kỷ 21'. "
            "Hệ thống đưa ra phán quyết chính xác là REFUTED. "
            "Phân tích này là cơ sở quan trọng để nhóm bổ sung các quy tắc suy luận thực thể thời gian vào Prompt v2."
        ]
    ),

    # Slide 09
    (
        "Slide 09  Thu thập dữ liệu: Hai bộ Benchmark tiếng Việt cốt lõi",
        [
            "Chuyển sang Phần ba về dữ liệu thực nghiệm, đề tài của nhóm tích hợp hai bộ dữ liệu benchmark lớn nhất, chuẩn mực nhất và có tính đại diện cao nhất cho tiếng Việt hiện nay.",

            "Bộ dữ liệu thứ nhất là ViWikiFC, công bố năm 2024, xây dựng trên miền bách khoa toàn thư Wikipedia tiếng Việt với tổng quy mô 20.919 mẫu, được phân chia theo tỷ lệ chuẩn: Train 16.738 mẫu, Dev 2.090 mẫu và Test 2.091 mẫu. "
            "Đặc điểm kỹ thuật nổi bật nhất của ViWikiFC là tính cân bằng nhãn hoàn hảo: mỗi nhãn Supports, Refutes và Not Enough Info chiếm đúng xấp xỉ 33.3%, giúp loại trừ hoàn toàn nguy cơ mô hình học mẹo thống kê đoán lớp đa số. Ngữ cảnh của bộ này gồm các đoạn văn ngắn gọn khoảng 384 tokens.",

            "Bộ dữ liệu thứ hai là ViFactCheck, vừa được công bố tại hội nghị đầu ngành AAAI 2025. "
            "Đây là bộ benchmark kiểm chứng tin tức đa lĩnh vực đầu tiên của Việt Nam với 7.232 cặp claim-evidence được gán nhãn thủ công bởi chuyên gia, đạt hệ số đồng thuận liên thẩm định Fleiss Kappa rất cao là 0.83. "
            "Điểm thách thức đặc biệt của ViFactCheck nằm ở độ dài ngữ cảnh: context là toàn văn bài báo thời sự với độ dài trung bình 3.164 ký tự và tối đa lên tới 16.403 ký tự, dài gấp 10 đến 15 lần so với ViWikiFC.",

            "Sự kết hợp giữa ViWikiFC và ViFactCheck cho phép nhóm đánh giá toàn diện năng lực của mô hình trên cả hai miền: bách khoa tri thức đóng và tin tức thời sự mở."
        ]
    ),

    # Slide 10
    (
        "Slide 10  Phân tích EDA: Sự tương phản độ dài & Thách thức Domain Gap",
        [
            "Qua quá trình phân tích khám phá dữ liệu chuyên sâu (EDA), nhóm đã phát hiện hai thách thức kỹ thuật lớn phản ánh sự tương phản sâu sắc giữa hai miền dữ liệu bách khoa và báo chí.",

            "Thách thức thứ nhất liên quan đến ranh giới cửa sổ ngữ cảnh Transformer (Context Window Boundary). "
            "Như biểu đồ phân bố độ dài từ bài báo ViFactCheck ở bên phải cho thấy, các bài báo thời sự thực tế trải dài tới hơn 16.000 ký tự, tương đương khoảng 3.000 đến 4.000 tokens từ vựng. "
            "Trong khi đó, hầu hết các mô hình phân loại Encoder truyền thống như PhoBERT, InfoXLM hay XLM-RoBERTa chỉ có cửa sổ ngữ cảnh tối đa 256 đến 512 tokens. "
            "Nếu áp dụng kỹ thuật cắt cụt văn bản (truncation) thông thường, mô hình sẽ đánh mất tới hơn 80% dung lượng bài viết, và nếu câu bằng chứng vàng nằm ở nửa sau bài báo thì mô hình hoàn toàn bị mù thông tin.",

            "Thách thức thứ hai là bẫy trùng lặp từ vựng Jaccard. "
            "Số liệu EDA của nhóm chỉ ra rằng trên ViFactCheck, hệ số trùng lặp từ vựng ở nhãn SUPPORTS đạt tới 0.94. "
            "Điều này tạo ra một cái bẫy nguy hiểm cho các mô hình so khớp từ vựng nông, khiến chúng dễ dàng ngộ nhận những bài viết có cùng từ khóa bề mặt là ủng hộ phát biểu, trong khi sự thật có thể hoàn toàn trái ngược nếu xét kỹ chi tiết vi mô."
        ]
    ),

    # Slide 11
    (
        "Slide 11  Đặc tính ViFactCheck: 12 chuyên mục tin tức & 9 cơ quan báo chí",
        [
            "Slide này trình bày chi tiết về tính bao phủ đa dạng và độ tin cậy của tập dữ liệu ViFactCheck theo biểu đồ trích từ bài báo AAAI 2025.",

            "Dữ liệu kiểm chứng được phân bổ rộng khắp trên 12 chuyên mục tin tức thời sự thiết yếu của đời sống xã hội: "
            "từ Chính trị, Pháp luật, Kinh tế, Xã hội, Y tế, Giáo dục, đến Khoa học công nghệ, Văn hóa, Thể thao, Giao thông, Bất động sản và Môi trường.",

            "Đặc biệt, toàn bộ 7.232 mẫu kiểm chứng đều được thu thập và thẩm định từ đúng 9 cơ quan báo chí điện tử chính thống của Việt Nam. "
            "Trong đó, Cổng Thông tin điện tử Chính phủ (baochinhphu.vn) chiếm tỷ lệ đóng góp lớn nhất với khoảng 34%, "
            "kế đến là các đầu báo uy tín hàng đầu như Báo Tuổi Trẻ, Báo Thanh Niên, Báo điện tử VnExpress, Dân Trí, Công an Nhân dân, Quân đội Nhân dân, Lao Động và VietnamNet.",

            "Ý nghĩa khoa học của sự phân bố này là đảm bảo tính khách quan tuyệt đối của nguồn chân lý đối soát, "
            "đồng thời giúp hệ thống tránh được hiện tượng thiên kiến miền hẹp (single-domain bias), "
            "đảm bảo khi đưa vào ứng dụng thực tế hệ thống có thể kiểm chứng tin tức đa lĩnh vực một cách bền vững."
        ]
    ),

    # Slide 12
    (
        "Slide 12  Quy trình Chuẩn hóa & Hợp nhất Dữ liệu (Data Harmonization)",
        [
            "Do hai bộ dữ liệu ViWikiFC và ViFactCheck được phát triển độc lập với cấu trúc và định dạng khác nhau, "
            "nhóm đã thiết kế và triển khai một quy trình chuẩn hóa dữ liệu thống nhất (Data Harmonization) gồm bốn bước chặt chẽ.",

            "Bước 1 là Chuẩn hóa mã hóa ký tự và khử nhiễu: Chuyển đổi toàn bộ văn bản về dạng chuẩn Unicode NFC, "
            "khử triệt để các lỗi font tiếng Việt cổ (TCVN3, VNI) thường xuất hiện trên các trang báo điện tử lâu năm, loại bỏ các ký tự điều khiển ẩn và các thẻ HTML rác.",

            "Bước 2 là Phân tách từ ghép tiếng Việt (Word Segmentation): Sử dụng thư viện PyVi để kết hợp các âm tiết thành từ ghép hoàn chỉnh như 'thủ đô', 'thành lập', 'biên giới'. "
            "Thao tác này đóng vai trò quyết định giúp thuật toán BM25 và mô hình dense embedding bắt đúng ngữ nghĩa của từ ngữ tiếng Việt thay vì xử lý từng âm tiết rời rạc.",

            "Bước 3 là Ánh xạ nhãn thống nhất: Đồng bộ hóa nhãn số nguyên của ViFactCheck {0: Supports, 1: Refutes, 2: NEI} "
            "và nhãn chuỗi của ViWikiFC về cùng chuẩn FEVER dạng chuỗi là SUPPORTS, REFUTES, và NOT_ENOUGH_INFO.",

            "Bước 4 là Thiết lập lược đồ cấu trúc chung FactCheckSample với bốn trường dữ liệu: "
            "claim, context, gold_label, và source (để ghi nhận nguồn gốc phục vụ đánh giá phân tích tách biệt từng miền). "
            "Nguyên tắc then chốt được nhóm bảo đảm là: mô-đun truy xuất SER phải chạy hoàn toàn trên ngữ cảnh thô (raw context) của cả hai bộ, "
            "tuyệt đối không mớm sẵn câu bằng chứng vàng để đảm bảo tính công bằng toàn trình."
        ]
    ),

    # Slide 13
    (
        "Slide 13  Các bộ dữ liệu khảo sát đối chuẩn mở rộng",
        [
            "Ngoài hai bộ benchmark cốt lõi, nhóm cũng đã tiến hành khảo sát toàn diện bốn bộ dữ liệu Fact-Checking và Fake News tiêu biểu khác để định vị bài toán trong bức tranh tổng thể của ngành.",

            "Hai bộ dữ liệu tiếng Việt được khảo sát gồm có: "
            "ReINTEL từ cuộc thi VLSP 2020 gồm 9.998 bài đăng mạng xã hội gán nhãn nhị phân Đáng tin và Không đáng tin cậy; "
            "và bộ VFND gồm 223 bài viết so sánh giữa báo chí chính thống và báo lá cải để phân tích phong cách viết giật gân.",

            "Hai bộ benchmark quốc tế tiếng Anh được khảo sát gồm có: "
            "ISOT Fake News với gần 45.000 bài báo từ Reuters và các trang tin đồn, dùng để đánh giá năng lực zero-shot của các mô hình LLM nền tảng; "
            "và bộ dữ liệu nổi tiếng LIAR (ACL 2017) gồm gần 13.000 phát biểu chính trị với 6 mức độ sự thật nhằm khảo sát bài toán kiểm chứng có sắc thái.",

            "Kết luận rút ra từ khảo sát này là: các tập dữ liệu nhị phân không đáp ứng được yêu cầu kiểm chứng có căn cứ chứng minh của thời kỳ Generative AI. "
            "Do đó, quyết định của nhóm tập trung vào hai bộ ViWikiFC và ViFactCheck là hoàn toàn đúng đắn, hiện đại và chuẩn mực về mặt học thuật."
        ]
    ),

    # Slide 14
    (
        "Slide 14  Sơ đồ hoạt động trực quan từng bước của bài toán (AI Design)",
        [
            "Trên màn hình là sơ đồ kiến trúc trực quan thể hiện quy trình hoạt động toàn trình 5 giai đoạn liên hoàn của hệ thống, được thiết kế đồ họa trực quan nhằm làm nổi bật luồng di chuyển của dữ liệu qua từng bước xử lý.",

            "Giai đoạn 1 là Tiếp nhận phát biểu (Input Claim): Hệ thống nhận phát biểu tiếng Việt tự nhiên từ người dùng hoặc từ nguồn tin tức cần đối soát.",

            "Giai đoạn 2 là Truy xuất tri thức đa kênh (Knowledge Retrieval): Hệ thống đồng thời kích hoạt hai công cụ tìm kiếm trên kho 18.828 văn bản tri thức: "
            "kênh thưa BM25 phụ trách bắt chính xác các từ khóa thực thể cứng, tên riêng, con số; "
            "song song với kênh dày BGE-M3 phụ trách truy xuất vector ngữ nghĩa sâu để bắt các cách diễn đạt đồng nghĩa, hoán dụ.",

            "Giai đoạn 3 là Dung hợp thứ hạng và Tái xếp hạng (Fusion & Rerank): Sử dụng thuật toán RRF để kết hợp kết quả từ hai kênh, "
            "sau đó đưa qua mô hình Cross-Encoder bge-reranker-v2-m3 để chấm điểm tương tác chéo sâu, chắt lọc ra Top-3 câu bằng chứng tinh túy nhất.",

            "Giai đoạn 4 là Phân loại nhận thức hai bước bằng LLM (Two-step TVC): Mô hình Qwen2.5 thực hiện bước 1 lọc tính đầy đủ của dữ kiện (Sufficiency Filter); "
            "nếu dữ kiện đã đủ, mô hình mới bước sang bước 2 để xác định lập trường Ủng hộ hay Bác bỏ (Stance Verification).",

            "Giai đoạn 5 là Xuất kết quả có cấu trúc (Structured Output): Đóng gói phán quyết ba nhãn kèm chuỗi suy luận giải thích Chain-of-Thought tiếng Việt và nguồn trích dẫn theo chuẩn Pydantic JSON."
        ]
    ),

    # Slide 15
    (
        "Slide 15  Kiến trúc tổng thể hệ thống: Đường ống 3 mô-đun liên hoàn",
        [
            "Đi sâu vào chi tiết kỹ thuật phần mềm, hệ thống được nhóm tổ chức thành một đường ống ba mô-đun liên hoàn với tính module hóa cao, dễ dàng mở rộng và bảo trì.",

            "Mô-đun 1 là Mô-đun Truy xuất bằng chứng ngữ nghĩa (Semantic Evidence Retrieval - SER): "
            "Chịu trách nhiệm định vị và sàng lọc các đoạn văn bản có khả năng chứa bằng chứng xác thực từ kho ngữ liệu mở, kết hợp giữa truy xuất từ vựng BM25Okapi và vector dense embedding BGE-M3.",

            "Mô-đun 2 là Mô-đun Phân loại phán quyết hai bước (Two-step Verdict Classification - TVC): "
            "Chịu trách nhiệm giải quyết điểm nghẽn kinh điển của bài toán Fact-Checking bằng cách phân rã bài toán 3 nhãn thành hai bài toán phân loại nhị phân liên tiếp: lọc tính đầy đủ rồi mới xác minh lập trường.",

            "Mô-đun 3 là Mô-đun RAG Rationale Generation và Ép khuôn cấu trúc Pydantic: "
            "Khai thác năng lực của mô hình ngôn ngữ lớn Qwen2.5 để sinh chuỗi suy luận tự nhiên bằng tiếng Việt và đảm bảo đầu ra luôn tuân thủ nghiêm ngặt định dạng JSON.",

            "Một ràng buộc thực tiễn quan trọng mà nhóm luôn duy trì là: toàn bộ hệ thống được tối ưu hóa để vận hành hoàn hảo trên một GPU Tesla T4 duy nhất với 15GB VRAM (môi trường Google Colab miễn phí), "
            "với thời gian phản hồi kiểm chứng dưới 2 giây cho mỗi phát biểu."
        ]
    ),

    # Slide 16
    (
        "Slide 16  Mô-đun SER: Truy xuất bằng chứng lai ghép đa kênh",
        [
            "Slide này trình bày chi tiết về giải thuật và cấu hình siêu tham số của mô-đun SER, được nhóm nâng cấp dựa trên cảm hứng từ bài báo SemViQA.",

            "Kiến trúc kết hợp hài hòa giữa Sparse Retrieval và Dense Retrieval: "
            "Về kênh thưa (Sparse), nhóm sử dụng thuật toán BM25Okapi với các siêu tham số tiêu chuẩn k1 bằng 1.5 và b bằng 0.75. "
            "BM25 phát huy sức mạnh tối đa trong việc bắt các thực thể cứng như tên người, chức vụ, con số thống kê và mốc năm lịch sử, trả về Top-50 câu ứng viên. "
            "Về kênh dày (Dense), nhóm sử dụng mô hình Bi-Encoder đa ngôn ngữ BGE-M3 kết hợp chỉ mục vector FAISS (kích thước 1024 chiều, độ tương đồng Cosine). "
            "BGE-M3 giải quyết triệt để vấn đề từ đồng nghĩa và cách diễn đạt khác từ mà BM25 bỏ sót, trả về Top-50 câu ứng viên.",

            "Để dung hợp kết quả từ hai kênh có thang điểm hoàn toàn khác nhau, nhóm áp dụng thuật toán Reciprocal Rank Fusion (RRF) với hằng số làm mượt k bằng 60 theo công thức: "
            "RRF score của tài liệu d bằng tổng của một chia cho mở ngoặc 60 cộng thứ hạng của d trong kênh BM25, cộng với một chia cho mở ngoặc 60 cộng thứ hạng của d trong kênh BGE-M3. "
            "Thuật toán này chỉ dựa vào thứ bậc xếp hạng nên hoàn toàn miễn nhiễm với sự chênh lệch thang đo điểm số, giúp chọn ra Top-20 câu ứng viên sáng giá nhất.",

            "Cuối cùng, Top-20 câu này được đưa qua mô hình Cross-Encoder bge-reranker-v2-m3 để tính điểm tương tác chéo sâu giữa Claim và Evidence, chắt lọc ra Top-3 câu có liên quan cao nhất gửi sang bước phân loại."
        ]
    ),

    # Slide 17
    (
        "Slide 17  Mô-đun TVC: Phân loại hai bước giải cứu sụp đổ nhãn NEI",
        [
            "Đây là một trong những đóng góp kỹ thuật trọng tâm nhất của đề tài, giải quyết một điểm yếu chí mạng của các mô hình ngôn ngữ lớn khi làm bài toán kiểm chứng thông tin.",

            "Khi yêu cầu LLM phân loại trực tiếp ba nhãn Supports, Refutes và Not Enough Info trong cùng một prompt, "
            "mô hình luôn có xu hướng 'cố gắng suy diễn' dựa trên kiến thức tham số nội tại thay vì bám vào bằng chứng. "
            "Hậu quả là nhãn Not Enough Info bị sụp đổ nghiêm trọng, chỉ số F1-score của nhãn này trên mô hình thuần túy chỉ đạt 17.30%.",

            "Để khắc phục, nhóm áp dụng cơ chế Two-step Verdict Classification (TVC) lấy cảm hứng từ SemViQA: "
            "Tại Bước 1 (Sufficiency Filter), hệ thống đặt một câu hỏi nhị phân độc lập: 'Đoạn văn này có cung cấp đủ dữ kiện sự thật để khẳng định hoặc phủ định phát biểu hay không?' "
            "Nếu câu trả lời là Không (Insufficient), hệ thống LẬP TỨC DỪNG LẠI và gán nhãn NOT ENOUGH INFO. "
            "Chỉ khi câu trả lời là Đủ (Sufficient), hệ thống mới chuyển tiếp sang Bước 2 (Stance Verification) để phân định lập trường giữa SUPPORTED và REFUTED.",

            "Như ma trận nhầm lẫn từ bài báo SemViQA trên màn hình chứng minh, cơ chế phân loại hai bước này đã giúp nâng vọt F1 của nhãn NEI từ 47.9% lên tới 78.4%, "
            "buộc mô hình phải thừa nhận tình trạng thiếu thông tin một cách khách quan."
        ]
    ),

    # Slide 18
    (
        "Slide 18  Mô-đun RAG CoT: Suy luận giải thích & Cấu trúc JSON Pydantic",
        [
            "Mô-đun thứ ba trong đường ống chịu trách nhiệm sinh chuỗi suy luận giải thích tự nhiên và chuẩn hóa dữ liệu đầu ra.",

            "Về lựa chọn mô hình, trong giai đoạn chạy thử nghiệm và dò lỗi hiện tại, nhóm sử dụng mô hình Qwen2.5-3B-Instruct để tối ưu tốc độ và chi phí tính toán. "
            "Song song đó, nhóm đã hoàn thiện cấu hình nén lượng tử hóa 4-bit NF4 (NormalFloat4) cho mô hình Qwen2.5-7B-Instruct sử dụng thư viện BitsAndBytes với Double Quantization. "
            "Kỹ thuật này giúp giảm dung lượng VRAM của mô hình 7B từ hơn 15GB xuống chỉ còn khoảng 5.2GB, "
            "hoàn toàn vừa vặn để chạy song song với BGE-M3 và Cross-Encoder trên một GPU Tesla T4 duy nhất.",

            "Về kỹ nghệ Prompting Chain-of-Thought (CoT) tiếng Việt, nhóm xây dựng cấu trúc ép buộc mô hình thực hiện suy luận có kiểm soát: "
            "yêu cầu mô hình phải trích xuất bằng chứng trước, sau đó viết chuỗi đối chiếu chi tiết giữa từng thực thể trong Claim và Evidence, "
            "rồi mới được đưa ra nhãn phán quyết và điểm tin cậy.",

            "Cuối cùng, việc khóa khuôn bằng Pydantic Schema đảm bảo đầu ra luôn là chuỗi JSON hợp lệ tuyệt đối, "
            "giúp hệ thống sẵn sàng tích hợp ngay vào các ứng dụng giao diện web hoặc tiện ích mở rộng trình duyệt."
        ]
    ),

    # Slide 19
    (
        "Slide 19  Khảo sát các mô hình Baseline SOTA đã công bố",
        [
            "Bước sang Phần năm về thực nghiệm, slide này tổng hợp bảy mô hình baseline tiêu biểu mà nhóm đã khảo sát và đối chuẩn nhằm định vị chính xác khoảng trống nghiên cứu cần lấp đầy.",

            "Mốc cơ sở ban đầu trên ViWikiFC là mô hình kết hợp BM25 và InfoXLM-Large của nhóm tác giả bộ dữ liệu năm 2024, đạt Strict Accuracy 67.00%. "
            "Hiện tại, đỉnh cao SOTA trên ViWikiFC thuộc về mô hình SemViQA công bố đầu năm 2025 với Strict Accuracy đạt 80.82%. "
            "Trên tập ViFactCheck, mô hình Gemma tinh chỉnh chuyên biệt (fine-tuned) của nhóm tác giả AAAI 2025 đạt Macro-F1 85.94% trên toàn văn bài báo.",

            "Các baseline khác như ReINTEL (VLSP 2020) đạt F1 86.25% nhưng chỉ áp dụng cho phân loại nhị phân tin rác mạng xã hội; "
            "Program-FC (ACL 2023) chứng minh suy luận dạng chương trình giúp tăng từ 3.5 đến 5.2% accuracy so với CoT; "
            "và Self-Checker (EMNLP 2024) đạt F1 79.5% qua RAG đa nguồn.",

            "Tuy nhiên, thực nghiệm Direct Prompting của nhóm chứng minh rằng nếu dùng LLM thuần túy không RAG, Strict Accuracy đạt 0.00% vì mô hình hoàn toàn không trích xuất được bằng chứng. "
            "Khoảng trống nghiên cứu của nhóm nằm ở chỗ: các mô hình SOTA như SemViQA dùng encoder BERT nên hoàn toàn không thể giải thích bằng ngôn ngữ tự nhiên; "
            "mục tiêu của nhóm là tiệm cận hiệu năng của SemViQA nhưng vượt trội hoàn toàn về khả năng sinh lập luận CoT tiếng Việt minh bạch."
        ]
    ),

    # Slide 20
    (
        "Slide 20  Thí nghiệm điều tra: Hiện tượng sụt giảm Domain Gap của SemViQA",
        [
            "Thưa Thầy và các bạn, đây là thí nghiệm điều tra ban đầu quan trọng nhất do nhóm tự cài đặt và chạy thực nghiệm, "
            "mang lại phát hiện khoa học làm cơ sở cho toàn bộ thiết kế kiến trúc của đề tài.",

            "Nhóm đã tải mã nguồn chính thức của SemViQA và đánh giá chéo trên cả hai tập dữ liệu: "
            "Trên tập ViWikiFC (đúng miền bách khoa được huấn luyện), SemViQA đạt Strict Accuracy 82.31%, hoàn toàn khớp và nhỉnh hơn con số 80.82% công bố trong bài báo. "
            "Tuy nhiên, khi nhóm đưa nguyên mô hình này sang kiểm thử trên tập ViFactCheck (chuyển sang miền báo chí thời sự), "
            "độ chính xác đã rơi tự do xuống chỉ còn 58.19%, tức là sụt giảm nghiêm trọng tới 24.12 điểm phần trăm!",

            "Phân tích nguyên nhân cho thấy: mô-đun QATC trong SemViQA bị giới hạn cửa sổ ngữ cảnh 384 tokens. "
            "Khi gặp các bài báo dài từ 3.000 đến 16.000 ký tự của ViFactCheck, việc cắt cụt văn bản khiến mô hình không tìm thấy bằng chứng và bị thiên lệch đoán mù sang nhãn NEI.",

            "Nhóm đã thử nghiệm bổ sung bộ lọc từ vựng BM25-prefilter để trích xuất đoạn liên quan trước khi đưa vào SemViQA, "
            "nhưng kết quả chỉ tăng khiêm tốn 0.83 điểm phần trăm (lên 59.02%). "
            "Phát hiện này chứng minh một cách thuyết phục rằng: tìm kiếm từ vựng đơn thuần không đủ để vượt qua khoảng cách miền (domain gap), "
            "mà bắt buộc phải sử dụng cơ chế truy xuất ngữ nghĩa dày (dense retrieval) như BGE-M3 kết hợp LLM ngữ cảnh dài."
        ]
    ),

    # Slide 21
    (
        "Slide 21  Đánh giá thành phần: Hiệu năng mô-đun Truy xuất (Recall@k)",
        [
            "Để kiểm chứng năng lực của thành phần truy xuất trước khi ráp vào đường ống hoàn chỉnh, "
            "nhóm đã tiến hành đo lường chỉ số Recall@k trên tập ViWikiFC nơi có sẵn các câu bằng chứng vàng đối chiếu.",

            "Biểu đồ trên màn hình thể hiện rõ sự so sánh giữa thuật toán BM25 và mô hình BGE-M3 qua các ngưỡng k khác nhau: "
            "Ở ngưỡng rộng k = 5, cả BM25 và BGE-M3 đều đạt hiệu năng xuất sắc với tỷ lệ tìm thấy bằng chứng vàng xấp xỉ từ 99.7% đến 100% đối với các ngữ cảnh câu ngắn của Wikipedia. "
            "Tuy nhiên, khi thắt chặt ngưỡng lọc xuống k = 3, BGE-M3 thể hiện ưu thế vượt trội rõ rệt khi đạt Recall 99.0% so với 97.3% của BM25.",

            "Kết quả thực nghiệm này khẳng định một nguyên lý then chốt: "
            "Đối với các câu văn ngắn có từ khóa cụ thể, BM25 có thể đáp ứng tốt; "
            "nhưng đối với các bài báo thời sự dài với nhiều ngữ cảnh phức tạp và diễn đạt ẩn ý, "
            "khả năng biểu diễn ngữ nghĩa đa chiều của BGE-M3 là nhân tố quyết định giúp hệ thống không đánh rơi bằng chứng quan trọng."
        ]
    ),

    # Slide 22
    (
        "Slide 22  Kết quả thực nghiệm Full Pipeline lần đầu: Số liệu tiến độ thực tế",
        [
            "Thưa Thầy và các bạn, đây là slide trung tâm của buổi Báo cáo Tiến độ hôm nay. "
            "Nhóm xin phép công bố hoàn toàn trung thực và minh bạch số liệu đo lường thực tế đợt 1 vừa chạy xong trên toàn bộ 3.538 mẫu của tập kiểm thử gộp.",

            "Bảng số liệu trên màn hình phản ánh kết quả đo đạc thực tế: "
            "Trên toàn bộ tập kiểm thử 3.538 mẫu, đường ống đạt độ chính xác 46.52%, tương ứng với 1.646 mẫu dự đoán đúng. "
            "Bóc tách theo từng miền dữ liệu: trên phân tập bách khoa ViWikiFC (2.091 mẫu), mô hình đạt 49.31%; "
            "trong khi trên phân tập báo chí ViFactCheck (1.447 mẫu), mô hình đạt 42.50%.",

            "Đánh giá thẳng thắn của nhóm: kết quả vòng 1 này rõ ràng còn thấp hơn so với baseline SemViQA (80.82%) và thấp hơn mục tiêu hoàn thiện cuối kỳ của đề tài. "
            "Điều này phản ánh đúng thực tế của một mô hình ngôn ngữ nhỏ 3B khi thực hiện suy luận zero-shot trên tập dữ liệu đa miền cực kỳ phức tạp mà chưa qua tinh chỉnh hay tối ưu hóa prompt chuyên sâu.",

            "Tuy nhiên, giá trị lớn nhất của buổi báo cáo tiến độ là nhóm đã hoàn thành chạy toàn trình 100% dữ liệu, "
            "thu thập được toàn bộ log dự đoán chi tiết để tiến hành phân tích lỗi có hệ thống (Error Analysis), "
            "khoanh vùng chính xác hai nguyên nhân gốc rễ làm sụt giảm hiệu năng."
        ]
    ),

    # Slide 23
    (
        "Slide 23  Phân tích nguyên nhân lỗi hệ thống (Root-Cause Error Analysis)",
        [
            "Qua việc kiểm tra và phân tích chi tiết log của hơn 1.800 mẫu dự đoán sai, nhóm đã bóc tách được hai lỗi hệ thống cốt tử sau đây:",

            "Lỗi thứ nhất là Lỗi định dạng cú pháp JSON, chiếm đúng 6.5% tổng số mẫu kiểm thử. "
            "Mặc dù System Prompt đã yêu cầu chỉ xuất JSON thuần túy, mô hình Qwen2.5-3B đôi khi vẫn tự động sinh thêm các câu chào hoặc lời dẫn tự do bên ngoài cặp ngoặc nhọn, "
            "chẳng hạn như 'Dưới đây là kết quả kiểm chứng của tôi: {...}'. "
            "Điều này khiến hàm phân tích cú pháp json.loads() bị crash và hệ thống buộc phải gán nhãn mặc định, làm mất điểm vô cùng đáng tiếc ở những ca mà mô hình thực chất đã suy luận đúng.",

            "Lỗi thứ hai và là nguyên nhân sâu xa nhất: Hiện tượng thiên vị đồng thuận ('Supports bias') của Small LLM. "
            "Dữ liệu thực nghiệm cho thấy mô hình Qwen2.5-3B bị thiên lệch nghiêm trọng về nhãn Supports. "
            "Khi tiếp nhận một bài báo dài, mô hình chỉ thực hiện so khớp chủ đề chung chung: hễ thấy bài báo có nhắc đến cùng nhân vật, sự kiện hoặc địa danh là mô hình vội vã kết luận SUPPORTS. "
            "Mô hình hoàn toàn bỏ qua các chi tiết vi mô mang tính quyết định như mốc thời gian bị lệch một vài năm, con số thống kê khác biệt, hoặc các cấu trúc ngữ pháp phủ định ngầm. "
            "Đây là hiện tượng kinh điển đã được cộng đồng quốc tế ghi nhận ở các mô hình ngôn ngữ dưới 7 tỷ tham số."
        ]
    ),

    # Slide 24
    (
        "Slide 24  Biện pháp khắc phục đang triển khai: Kỹ nghệ Prompting v2",
        [
            "Ngay sau khi xác định chính xác hai điểm nghẽn hệ thống trên, nhóm đã bắt tay vào thiết kế và triển khai giải pháp Kỹ nghệ Prompting v2 với ba cải tiến mang tính đột phá.",

            "Cải tiến 1 là Thiết lập Ràng buộc chống Supports bias nghiêm ngặt (Anti-Supports Bias Constraints): "
            "Bổ sung một điều khoản mang tính mệnh lệnh trong System Prompt: 'Chỉ được chọn SUPPORTS khi và chỉ khi TẤT CẢ các con số, mốc thời gian, tên riêng trong phát biểu KHỚP TUYỆT ĐỐI 100% với bằng chứng. "
            "Nếu có bất kỳ sai lệch nào dù là nhỏ nhất, bắt buộc phải chọn REFUTED; nếu bằng chứng không đề cập đến chi tiết cốt lõi, bắt buộc phải chọn NOT ENOUGH INFO'.",

            "Cải tiến 2 là Cơ chế Ví dụ phản chứng trong ngữ cảnh (Few-shot Counter-examples): "
            "Đưa trực tiếp ba cặp ví dụ đối chứng mẫu vào prompt, minh họa rõ ràng các trường hợp phát biểu và bằng chứng cùng nói về một chủ đề nhưng mâu thuẫn về mốc năm hoặc số lượng, "
            "từ đó dạy cho mô hình cách phát hiện lỗi và không được rơi vào bẫy đồng thuận.",

            "Cải tiến 3 là Tối ưu Tokens và Bộ bóc tách dự phòng (Regex Fallback Parser): "
            "Giảm max_new_tokens từ 512 xuống 256 để ép mô hình suy luận cô đọng, đồng thời cài đặt bộ bóc tách biểu thức chính quy (Regex) "
            "tự động trích xuất chuỗi JSON nằm bên trong văn bản tự do, cứu vãn toàn bộ 6.5% số mẫu bị lỗi cú pháp parser.",

            "Về tiến độ thực hiện: Nhóm đã hoàn thành viết Prompt v2 và hiện đang tiến hành kiểm thử nghiệm thu trên tập con 150 mẫu (50 mẫu cân bằng cho mỗi nhãn) để tối ưu tham số trước khi bấm máy chạy lại toàn bộ 3.538 mẫu test."
        ]
    ),

    # Slide 25
    (
        "Slide 25  Nghiên cứu thành phần: Khung đánh giá Ablation Study",
        [
            "Để chứng minh một cách khoa học đóng góp thực chất của từng thành phần trong hệ thống, "
            "nhóm đã thiết lập khung thực nghiệm Ablation Study đối chứng giữa ba cấu hình kiến trúc.",

            "Cấu hình 1 là Mô hình LLM thuần túy không có RAG: Kết quả đo lường cho thấy mô hình chỉ đạt độ chính xác chung 51.50%, "
            "F1 của nhãn Not Enough Info sụp đổ xuống 17.30% và Strict FEVER Accuracy bằng đúng 0.00% do mô hình hoàn toàn không thể đưa ra câu bằng chứng đối soát. "
            "Điều này khẳng định RAG là thành phần bắt buộc không thể thiếu.",

            "Cấu hình 2 là Hệ thống RAG một bước truyền thống: Đưa toàn bộ ngữ cảnh truy xuất vào LLM và yêu cầu phân loại trực tiếp ba nhãn trong một prompt duy nhất. "
            "Cấu hình này đang mắc kẹt ở lỗi Supports bias và nhầm lẫn mốc thời gian như đã phân tích ở các slide trước.",

            "Cấu hình 3 là Hệ thống SER + TVC + RAG hoàn chỉnh do nhóm đề xuất: "
            "Tách biệt khâu lọc đủ dữ kiện ở Bước 1, kết hợp với Prompt v2 chống bias ở Bước 2. "
            "Khung thực nghiệm này sẽ chứng minh giải pháp TVC 2 bước giúp khôi phục chỉ số F1 nhãn NEI và đưa Strict Accuracy toàn trình vượt qua mốc cơ sở 67.00% để tiệm cận SOTA SemViQA."
        ]
    ),

    # Slide 26
    (
        "Slide 26  Kế hoạch công việc tiếp theo & Lộ trình hoàn thiện",
        [
            "Từ các phát hiện thực nghiệm và giải pháp đã định hình, nhóm đã lập ra lộ trình công việc chi tiết trong bốn tuần tiếp theo để hoàn thiện xuất sắc đồ án môn học.",

            "Trong Tuần 1: Nhóm hoàn tất quá trình nghiệm thu Prompt v2 trên tập 150 mẫu, sau đó kích hoạt pipeline chạy lại toàn bộ 3.538 mẫu test trên Colab T4, "
            "ghi nhận các chỉ số Accuracy, Macro-F1 và Confusion Matrix mới.",

            "Trong Tuần 2: Đánh giá hiệu ứng quy mô tham số (Scaling Effect) bằng cách thay thế backbone Qwen2.5-3B bằng mô hình Qwen2.5-7B lượng tử hóa 4-bit NF4. "
            "Nhóm sẽ kiểm chứng giả thuyết: liệu năng lực lập luận logic vượt trội của mô hình 7B có giúp xóa bỏ hoàn toàn hiện tượng Supports bias hay không.",

            "Trong Tuần 3: Tập trung hoàn thiện toàn diện quyển báo cáo đồ án, viết sâu Chương 2 về Tổng quan tài liệu Fact-Checking và hoàn thành phân tích chuyên sâu Chương 5 Kết quả thực nghiệm.",

            "Và trong Tuần 4: Đóng gói mã nguồn hệ thống thành API chuẩn bằng FastAPI, đồng thời xây dựng một giao diện web demo trực quan bằng Streamlit "
            "cho phép người dùng nhập phát biểu bất kỳ và theo dõi trực tiếp quá trình truy xuất bằng chứng kèm phán quyết thời gian thực phục vụ buổi bảo vệ chính thức."
        ]
    ),

    # Slide 27
    (
        "Slide 27  Đóng góp khoa học dự kiến của đề tài",
        [
            "Mặc dù mới ở giai đoạn báo cáo tiến độ, đề tài của nhóm đã và đang định hình ba đóng góp khoa học thiết thực cho bài toán kiểm chứng thông tin tiếng Việt:",

            "Đóng góp thứ nhất: Nhóm là đơn vị đầu tiên thực nghiệm và định lượng một cách cụ thể hạn chế khoảng cách miền (Domain Gap) của mô hình SOTA SemViQA, "
            "chỉ ra sự sụt giảm tới 24.12 điểm phần trăm khi chuyển từ bách khoa Wikipedia sang báo chí thời sự do giới hạn cửa sổ ngữ cảnh 384 tokens.",

            "Đóng góp thứ hai: Chứng minh bằng số liệu thực nghiệm rằng truy xuất từ vựng BM25 đơn thuần là không đủ để xử lý các bài báo thời sự ngữ cảnh dài, "
            "từ đó khẳng định vai trò tất yếu của cơ chế truy xuất ngữ nghĩa dày đa ngôn ngữ BGE-M3 kết hợp thuật toán dung hợp thứ hạng RRF.",

            "Đóng góp thứ ba: Phát hiện, phân tích nguyên nhân gốc rễ và đề xuất giải pháp kỹ thuật cụ thể (thông qua kỹ nghệ Prompting v2 và Few-shot phản chứng) "
            "để kiểm soát hiện tượng thiên vị đồng thuận ('Supports bias') của các mô hình ngôn ngữ nhỏ khi giải quyết bài toán kiểm chứng thông tin có bằng chứng."
        ]
    ),

    # Slide 28
    (
        "Slide 28  Kết luận tiến độ & Phiên thảo luận Q&A",
        [
            "Để khép lại buổi báo cáo tiến độ hôm nay, em xin tóm lược ba thông điệp chính mà nhóm đã đạt được:",

            "Thứ nhất, nhóm đã hoàn thành 100% công tác chuẩn hóa dữ liệu, hợp nhất thành công hai bộ benchmark lớn ViWikiFC và ViFactCheck với kho tri thức 18.828 tài liệu. "
            "Thứ hai, nhóm đã xây dựng hoàn chỉnh và chạy thông suốt toàn bộ đường ống kiểm chứng SER + TVC + RAG trên 3.538 mẫu kiểm thử thực tế. "
            "Và thứ ba, nhóm nhìn nhận thẳng thắn số liệu vòng 1 đạt 46.52%, nhưng quan trọng nhất là đã xác định chính xác hai điểm nghẽn hệ thống và đang triển khai giải pháp Prompt v2 đúng theo lộ trình khoa học.",

            "Thay mặt nhóm nghiên cứu, em xin trân trọng gửi lời cảm ơn sâu sắc đến Thầy hướng dẫn TS. Nguyễn Thanh Long đã tận tình định hướng và giúp đỡ nhóm trong suốt quá trình thực hiện đồ án. "
            "Cảm ơn toàn thể các bạn sinh viên đã chú ý theo dõi bài trình bày. "
            "Nhóm rất mong nhận được những nhận xét, góp ý và câu hỏi quý báu từ Thầy và các bạn để nhóm tiếp tục hoàn thiện đề tài đạt kết quả cao nhất. "
            "Xin kính mời Thầy và các bạn bước vào phiên thảo luận Q&A!"
        ]
    )
]

for title, paragraphs in slides_scripts:
    add_slide(title, paragraphs)

# Save document to docs/ and root
os.makedirs(os.path.dirname(OUTPUT_PATH_DOCS), exist_ok=True)
doc.save(OUTPUT_PATH_DOCS)
print(f"Successfully saved {OUTPUT_PATH_DOCS}")

shutil.copy2(OUTPUT_PATH_DOCS, OUTPUT_PATH_ROOT)
print(f"Successfully copied to {OUTPUT_PATH_ROOT}")
print("All 28 slides generated successfully!")
