# -*- coding: utf-8 -*-
"""
Script to generate calibrated Loi_thuyet_trinh_VanDe_AI_TienDo.docx
Calibrated for exactly 25-minute presentation: ~5,450 - 5,600 words total (+31% to +35% over 4,154 PPTX notes).
Strictly follows the template format of E:\ComputerVision\Loi_thuyet_trinh_VisionMamba_KAN.docx.
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def create_document():
    doc = docx.Document()

    # 1. Page Margins: Top=0.7", Bottom=0.7", Left=0.85", Right=0.85" (Matching reference doc)
    for section in doc.sections:
        section.top_margin = Inches(0.7)
        section.bottom_margin = Inches(0.7)
        section.left_margin = Inches(0.85)
        section.right_margin = Inches(0.85)

    # 2. Typography Styles setup
    styles = doc.styles

    # Normal Style (Body text)
    normal_style = styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(13)
    normal_style.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(6)
    normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # Title Style
    title_style = styles['Title']
    title_style.font.name = 'Times New Roman'
    title_style.font.size = Pt(18)
    title_style.font.bold = True
    title_style.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D) # Navy Blue
    title_style.paragraph_format.space_before = Pt(0)
    title_style.paragraph_format.space_after = Pt(4)
    title_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Subtitle Style
    subtitle_style = styles['Subtitle']
    subtitle_style.font.name = 'Times New Roman'
    subtitle_style.font.size = Pt(13.5)
    subtitle_style.font.italic = True
    subtitle_style.font.bold = False
    subtitle_style.font.color.rgb = RGBColor(0x33, 0x55, 0x88)
    subtitle_style.paragraph_format.space_before = Pt(2)
    subtitle_style.paragraph_format.space_after = Pt(12)
    subtitle_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Heading 2 Style (Slide headers)
    h2_style = styles['Heading 2']
    h2_style.font.name = 'Times New Roman'
    h2_style.font.size = Pt(14)
    h2_style.font.bold = True
    h2_style.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)
    h2_style.paragraph_format.space_before = Pt(14)
    h2_style.paragraph_format.space_after = Pt(4)
    h2_style.paragraph_format.keep_with_next = True
    h2_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT

    # Add Title and Metadata Header
    p_title = doc.add_paragraph("Lời thuyết trình", style='Title')
    p_sub = doc.add_paragraph("Mô hình ngôn ngữ lớn cho phát hiện tin giả và kiểm chứng thông tin tiếng Việt", style='Subtitle')

    p_meta1 = doc.add_paragraph("Thuyết trình Báo cáo tiến độ đề tài môn học Các vấn đề hiện đại trong Trí tuệ Nhân tạo — Giảng viên hướng dẫn: TS. Nguyễn Thanh Long. Nhóm nghiên cứu: Nguyễn Hữu Trí (Trưởng nhóm), Võ Bạch Kim Thịnh, Trần Nguyên Khải — Bộ môn Trí tuệ Nhân tạo, Khoa Công nghệ Thông tin, Trường Đại học Công Thương Thành phố Hồ Chí Minh (HUIT).")
    p_meta1.runs[0].font.italic = True
    p_meta1.runs[0].font.size = Pt(11.5)
    p_meta1.runs[0].font.color.rgb = RGBColor(0x55, 0x55, 0x55)
    p_meta1.paragraph_format.space_after = Pt(3)

    p_meta2 = doc.add_paragraph("Nội dung lời thoại dưới đây được thiết kế đồng bộ theo thứ tự 28 slide của bài thuyết trình báo cáo tiến độ (file HUIT_TinGiaLLM_TienDo.pptx). Kịch bản được phân bổ chuẩn mực cho thời lượng thuyết trình 25 phút (~200–220 từ/phút), làm nổi bật tường minh Input – Output, bóc tách cơ sở lý thuyết, kiến trúc RAG lai ghép đa kênh, kết quả thực nghiệm lần đầu trên 3.538 mẫu test, cùng phân tích lỗi hệ thống và kế hoạch hoàn thiện.")
    p_meta2.runs[0].font.italic = True
    p_meta2.runs[0].font.size = Pt(11.5)
    p_meta2.runs[0].font.color.rgb = RGBColor(0x55, 0x55, 0x55)
    p_meta2.paragraph_format.space_after = Pt(16)

    # 28 SLIDES DATA - Calibrated ~180-220 words per slide
    slides_data = [
        # Slide 01
        (
            "Slide 01  Mô hình ngôn ngữ lớn cho phát hiện tin giả và kiểm chứng thông tin tiếng Việt",
            [
                "Kính chào Thầy hướng dẫn TS. Nguyễn Thanh Long và toàn thể các bạn sinh viên. Hôm nay, đại diện nhóm nghiên cứu gồm Nguyễn Hữu Trí, Võ Bạch Kim Thịnh và Trần Nguyên Khải, thuộc Trường Đại học Công Thương Thành phố Hồ Chí Minh, em xin trình bày Báo cáo tiến độ đồ án môn học với đề tài: 'Mô hình ngôn ngữ lớn cho phát hiện tin giả và kiểm chứng thông tin tiếng Việt'.",
                "Đề tài tập trung giải quyết bài toán kiểm chứng thông tin tự động toàn trình thông qua kiến trúc RAG lai ghép đa kênh (kết hợp BM25 và BGE-M3), cơ chế xác thực hai bước TVC nhằm giải cứu hiện tượng sụp đổ nhãn Not Enough Information, và khai thác năng lực suy luận Chain-of-Thought của mô hình Qwen2.5 để sinh lời giải thích minh bạch bằng tiếng Việt.",
                "Vì đây là buổi báo cáo tiến độ, nhóm sẽ trình bày tường minh cơ sở khoa học, quy trình thu thập và chuẩn hóa dữ liệu quy mô lớn, quy cách Input – Output, đồng thời công bố trung thực kết quả thực nghiệm lần đầu trên toàn bộ 3.538 mẫu kiểm thử, bóc tách các nguyên nhân cốt lõi khiến độ chính xác chưa đạt kỳ vọng và lộ trình kỹ nghệ Prompting v2 đang triển khai."
            ]
        ),

        # Slide 02
        (
            "Slide 02  Nội dung trình bày",
            [
                "Bài báo cáo tiến độ hôm nay gồm sáu phần trọng tâm. Phần thứ nhất làm rõ bối cảnh bùng nổ tin giả thời kỳ Generative AI và phân định bản chất khoa học giữa phát hiện tin giả truyền thống với kiểm chứng thông tin chuẩn FEVER.",
                "Phần thứ hai đặc tả chi tiết quy cách Input – Output có cấu trúc, kèm bốn ca kiểm chứng thực tế minh họa trực quan cho ba nhãn phán quyết và bài học bẫy suy luận thời gian. Phần thứ ba phân tích hai bộ dữ liệu nền tảng ViWikiFC và ViFactCheck (AAAI 2025), cùng quy trình chuẩn hóa dữ liệu bốn bước giải quyết bài toán ngữ cảnh dài vượt ngưỡng.",
                "Phần thứ tư đi sâu vào kiến trúc ba mô-đun SER, TVC, RAG CoT và sơ đồ vận hành trực quan. Phần thứ năm là trọng tâm: công bố thẳng thắn kết quả thực nghiệm vòng 1 trên 3.538 mẫu test, bóc tách hai lỗi hệ thống cốt tử là lỗi format JSON và lỗi thiên kiến ủng hộ (Supports bias) của LLM nhỏ, cùng phương pháp Prompt v2. Cuối cùng là lộ trình bốn tuần hoàn thiện đồ án và các đóng góp khoa học dự kiến."
            ]
        ),

        # Slide 03
        (
            "Slide 03  Bối cảnh: Sự bùng nổ tin giả và giới hạn phát hiện truyền thống",
            [
                "Thưa Thầy và các bạn, với sự xuất hiện của các mô hình ngôn ngữ lớn như ChatGPT hay LLaMA, tin giả trên không gian mạng đã chuyển sang một kỷ nguyên mới tinh vi hơn rất nhiều. Trước đây, tin giả do con người viết thường chứa lỗi chính tả, cảm xúc kích động hoặc từ ngữ giật gân, giúp các mô hình phân loại văn phong cổ điển dễ dàng phát hiện.",
                "Ngược lại, tin giả do AI tạo sinh sở hữu văn phong cực kỳ chuẩn mực, ngữ pháp trau chuốt, lập luận bề mặt chặt chẽ và ngụy trang hoàn hảo dưới vỏ bọc tin tức thời sự. Hiện tượng ảo giác của mô hình khiến thông tin sai lệch lan truyền nhanh chóng trong các lĩnh vực nhạy cảm như y tế, kinh tế và chính sách tại Việt Nam.",
                "Cách tiếp cận truyền thống coi đây là bài toán phân loại nhị phân hộp đen thuần túy dựa trên câu từ của phát biểu. Cách làm này thất bại hoàn toàn vì không thể phân biệt được thông tin đúng và sai khi cả hai đều có văn phong như nhau. Điều đó đặt ra yêu cầu cấp thiết: phải chuyển dịch từ phân loại văn phong sang hệ thống kiểm chứng dựa trên chứng cứ thực nghiệm."
            ]
        ),

        # Slide 04
        (
            "Slide 04  Phân định: Phát hiện tin giả kinh điển vs. Kiểm chứng thông tin dựa trên bằng chứng",
            [
                "Ở slide này, nhóm muốn làm rõ sự khác biệt bản chất giữa hai hướng tiếp cận để Thầy và các bạn thấy rõ tính học thuật của đề tài. Fake News Detection truyền thống chỉ nhận đầu vào là một bài viết rồi dự đoán nhãn Thật hay Giả. Hệ thống này có ba điểm yếu lớn: thứ nhất là không giải thích được vì sao sai; thứ hai là dễ bị qua mặt khi văn phong thay đổi; và thứ ba là không thể xử lý tình huống thông tin mới xuất hiện.",
                "Trong khi đó, Automated Fact-Checking theo chuẩn FEVER quốc tế nâng bài toán lên một tầm cao mới: hệ thống bắt buộc phải tiếp nhận phát biểu nghi vấn, tự động truy xuất các bằng chứng xác thực từ kho tri thức tin cậy, sau đó thực hiện suy luận đối sánh ngữ nghĩa.",
                "Phán quyết đầu ra không dừng lại ở hai nhãn, mà mở rộng thành ba nhãn tiêu chuẩn: Supported (Được chứng minh là đúng), Refuted (Bị chứng minh là xuyên tạc), và Not Enough Info (Không đủ căn cứ để kết luận). Quan trọng nhất, hệ thống phải trích dẫn chính xác câu văn bằng chứng và đưa ra chuỗi lập luận logic minh bạch cho người dùng kiểm chứng chéo."
            ]
        ),

        # Slide 05
        (
            "Slide 05  Đặc tả bài toán: Quy cách Input & Output chuẩn hóa",
            [
                "Slide này trình bày quy cách kỹ thuật chuẩn xác về Input và Output của bài toán, tạo nền tảng vững chắc cho việc xây dựng và tích hợp hệ thống vào thực tế.",
                "Về ĐẦU VÀO (INPUT), hệ thống tiếp nhận hai thành phần: Thứ nhất là phát biểu tiếng Việt tự nhiên cần kiểm chứng (Claim), có thể là một câu khẳng định ngắn hoặc một đoạn văn bản lấy từ mạng xã hội. Thứ hai là kho ngữ liệu đối soát (Corpus) gồm 18.828 tài liệu Wikipedia tiếng Việt và bài báo thời sự chính thống. Một nguyên tắc quan trọng là hệ thống phải tự tìm bằng chứng trên văn bản thô, hoàn toàn không được cung cấp sẵn câu bằng chứng vàng.",
                "Về ĐẦU RA (OUTPUT), hệ thống trả về một cấu trúc dữ liệu JSON chuẩn hóa gồm ba trường: Trường thứ nhất là Verdict (chỉ nhận một trong ba nhãn SUPPORTED, REFUTED hoặc NOT ENOUGH INFO). Trường thứ hai là Evidence (danh sách câu bằng chứng cụ thể kèm ID tài liệu nguồn). Trường thứ ba là Reasoning (đoạn lập luận logic bằng tiếng Việt chỉ rõ sự tương đồng hoặc mâu thuẫn giữa phát biểu và bằng chứng). Quy cách này đảm bảo tính tương tác cao và dễ dàng tích hợp vào các giao diện ứng dụng."
            ]
        ),

        # Slide 06
        (
            "Slide 06  Ví dụ thực tế 1: Phán quyết SUPPORTED (Được chứng minh)",
            [
                "Để minh họa rõ ràng cơ chế hoạt động, nhóm xin trình bày trường hợp thực tế thứ nhất thuộc nhãn SUPPORTED. Phát biểu đầu vào là: 'Cầu Cần Thơ là cây cầu dây văng có nhịp chính dài nhất khu vực Đông Nam Á tại thời điểm hoàn thành vào năm 2010.'",
                "Khi đưa vào pipeline, mô-đun SER tiến hành truy xuất và tìm thấy câu bằng chứng chính xác từ tài liệu Wikipedia: 'Cầu Cần Thơ được khánh thành ngày 24 tháng 4 năm 2010, với nhịp chính dài 550 mét, trở thành cầu dây văng có nhịp chính dài nhất Đông Nam Á vào thời điểm hoàn thành.'",
                "Mô hình ngôn ngữ lớn tiếp nhận phát biểu và câu bằng chứng này, sau đó thực hiện suy luận đối sánh từng mệnh đề: tên công trình khớp hoàn toàn, loại hình cầu dây văng khớp, mốc thời gian 2010 khớp và kỷ lục nhịp chính Đông Nam Á khớp. Do mọi thông tin trong phát biểu đều được bằng chứng bảo chứng trực tiếp, mô hình đưa ra phán quyết cuối cùng là SUPPORTED, trích dẫn đúng câu chứng cứ và xuất ra lời giải thích logic ngắn gọn."
            ]
        ),

        # Slide 07
        (
            "Slide 07  Ví dụ thực tế 2 & 3: Phán quyết REFUTED & NOT ENOUGH INFO",
            [
                "Slide này minh họa hai tình huống phức tạp hơn: phát hiện tin sai lệch (REFUTED) và xử lý tình huống thiếu căn cứ xác minh (NOT ENOUGH INFO).",
                "Ở ví dụ REFUTED, phát biểu đầu vào là: 'Việt Nam là quốc gia không có đường biên giới trên đất liền với Cộng hòa Nhân dân Trung Hoa.' Bằng chứng truy xuất được nêu rõ: 'Đường biên giới trên đất liền giữa Việt Nam và Trung Quốc có chiều dài khoảng 1.449 km, trải dài qua 7 tỉnh phía Bắc.' Mô hình so sánh và nhận diện ngay mâu thuẫn trực tiếp: bằng chứng khẳng định có biên giới gần 1.500 km, đối lập hoàn toàn với cụm từ 'không có' trong phát biểu. Vì vậy, hệ thống gán nhãn REFUTED và chỉ rõ mâu thuẫn địa lý.",
                "Ở ví dụ NOT ENOUGH INFO, phát biểu là: 'Năm 2024, một nhà khoa học trẻ tại TP.HCM đã chế tạo thành công pin quang năng thế hệ mới hiệu suất 45%.' Hệ thống quét toàn bộ kho tin tức nhưng không tìm thấy bất kỳ tài liệu khoa học hay báo chí chính thống nào xác nhận sự kiện này. Thay vì hallucination đoán bừa, hệ thống tự động gán nhãn NOT ENOUGH INFO, thể hiện tính cẩn trọng khoa học của giải thuật."
            ]
        ),

        # Slide 08
        (
            "Slide 08  Ví dụ thực tế 4: Phân tích sai lệch do Yếu tố Thời gian (Temporal Mismatch)",
            [
                "Đây là một ví dụ chuyên sâu mà nhóm đưa vào để minh họa thách thức 'Bẫy suy luận thời gian' — một dạng lỗi cực kỳ phổ biến của các mô hình ngôn ngữ khi kiểm chứng thông tin thời sự.",
                "Phát biểu đầu vào là: 'Ông Barack Obama hiện đang giữ chức Tổng thống Hợp chủng quốc Hoa Kỳ.' Nếu mô hình chỉ bắt từ khóa theo kiểu nông cạn, nó sẽ tìm thấy rất nhiều tài liệu lịch sử ghi nhận 'Barack Obama là Tổng thống Mỹ' và rất dễ bị lừa gán nhãn SUPPORTED. Tuy nhiên, hệ thống cần nhận diện được từ chỉ trạng thái hiện tại 'hiện đang'.",
                "Bằng chứng chuẩn xác chỉ ra rằng nhiệm kỳ của ông Obama đã kết thúc từ ngày 20 tháng 1 năm 2017, và người kế nhiệm sau đó là Donald Trump và Joe Biden. Một LLM có năng lực suy luận tốt sẽ nhận diện được xung đột thời gian (Temporal Inconsistency): một sự kiện từng đúng trong quá khứ không đồng nghĩa với việc vẫn đúng ở hiện tại. Nhờ đó, hệ thống gán nhãn REFUTED và giải thích rõ nguyên nhân hết nhiệm kỳ, tránh được cái bẫy thiên lệch ngữ cảnh lỗi thời."
            ]
        ),

        # Slide 09
        (
            "Slide 09  Thu thập dữ liệu: Hai bộ Benchmark nền tảng (ViWikiFC & ViFactCheck)",
            [
                "Chuyển sang phần Dữ liệu, để huấn luyện và đánh giá toàn diện, nhóm đã thu thập hai bộ benchmark tiếng Việt chuẩn hóa hàng đầu hiện nay với tổng quy mô hơn 28.000 mẫu.",
                "Bộ dữ liệu thứ nhất là ViWikiFC, kế thừa từ nghiên cứu SemViQA, gồm 20.919 mẫu kiểm chứng được xây dựng từ Wikipedia tiếng Việt. Tập dữ liệu này có đặc điểm là độ dài ngữ cảnh ngắn, trung bình khoảng 384 token, và ba nhãn phán quyết được cân bằng hoàn hảo ở tỷ lệ 33,3% cho mỗi nhãn.",
                "Bộ dữ liệu thứ hai là ViFactCheck, một công bố khoa học rất mới tại hội nghị quốc tế hàng đầu AAAI 2025. Đây là benchmark mang tính thách thức cao với 7.232 mẫu được tổng hợp từ 9 cơ quan báo chí chính thống của Việt Nam. Điểm đặc biệt của ViFactCheck là các bài báo có ngữ cảnh rất dài, tối đa lên tới 16.403 ký tự, phản ánh đúng độ phức tạp của tin tức đời thực và đặt ra bài toán hóc búa cho khâu nén ngữ cảnh của mô hình."
            ]
        ),

        # Slide 10
        (
            "Slide 10  Phân tích EDA: Sự tương phản đặc trưng giữa hai bộ dữ liệu",
            [
                "Biểu đồ EDA trên slide thể hiện sự tương phản sâu sắc giữa ViWikiFC và ViFactCheck về hai khía cạnh: phân bố nhãn phán quyết và độ dài văn bản ngữ cảnh.",
                "Về phân bố nhãn: trong khi ViWikiFC cân bằng lý tưởng (mỗi nhãn chiếm đúng một phần ba), thì ViFactCheck lại có sự mất cân bằng dữ dội: nhãn SUPPORTED chiếm tới 62,5%, nhãn REFUTED chiếm 28,1%, còn nhãn NOT ENOUGH INFO chỉ chiếm vẻn vẹn 9,4%. Sự khan hiếm của nhãn NEI trong dữ liệu thực tế là nguyên nhân khiến các mô hình học máy rất dễ bỏ qua hoặc dự đoán sai nhãn này.",
                "Về độ dài ngữ cảnh: ViWikiFC có độ dài phân bổ tập trung quanh ngưỡng 300 đến 400 token. Ngược lại, ViFactCheck phân bổ đuôi dài với nhiều bài báo thời sự vượt quá 2.000 token. Sự chênh lệch này giải thích hiện tượng 'Domain Gap' mà nhóm sẽ phân tích ở các slide sau: mô hình hoạt động rất tốt trên văn bản bách khoa ngắn nhưng lại tụt dốc nghiêm trọng khi chuyển sang văn bản báo chí dài."
            ]
        ),

        # Slide 11
        (
            "Slide 11  Đặc tính ViFactCheck: 12 chuyên mục tin tức & 9 cơ quan báo chí",
            [
                "Slide này trình bày chi tiết về tính bao phủ đa dạng và độ tin cậy của tập dữ liệu ViFactCheck theo thống kê từ bài báo gốc tại AAAI 2025.",
                "Dữ liệu kiểm chứng được phân bổ rộng khắp trên 12 lĩnh vực trọng yếu của đời sống xã hội: từ Chính trị, Pháp luật, Kinh tế, Xã hội, Y tế, Giáo dục, đến Khoa học công nghệ, Văn hóa, Thể thao, Giao thông, Bất động sản và Môi trường. Sự đa dạng này giúp đánh giá năng lực kiểm chứng tổng quát của mô hình trên nhiều trường từ vựng khác nhau.",
                "Quan trọng hơn, 100% các mẫu kiểm chứng đều được thu thập và thẩm định từ 9 cơ quan báo chí điện tử chính thống của Việt Nam như VnExpress, Tuổi Trẻ, Thanh Niên, Dân Trí, VietnamNet, Nhân Dân, Lao Động, Tiền Phong và Đài Tiếng nói Việt Nam. Điều này bảo đảm ngữ liệu đối soát của nhóm có độ chính xác cao, sạch sẽ về mặt pháp lý và không bị nhiễm tin giả thứ cấp."
            ]
        ),

        # Slide 12
        (
            "Slide 12  Quy trình Chuẩn hóa & Hợp nhất Dữ liệu (4 Bước xử lý Ngữ cảnh Dài)",
            [
                "Để kết hợp thành công hai bộ dữ liệu có cấu trúc khác biệt và giải quyết triệt để vấn đề ngữ cảnh dài của ViFactCheck, nhóm đã thiết kế quy trình tiền xử lý bốn bước nghiêm ngặt.",
                "Bước 1 là Phân đoạn câu (Sentence Segmentation): Văn bản bài báo thô được tách thành các câu độc lập bằng công cụ chuyên dụng cho tiếng Việt, lọc bỏ hoàn toàn các ký tự điều khiển và thẻ HTML rác. Bước 2 là Gắn ngữ cảnh Tiêu đề (Title Prepend): Mỗi câu văn được tự động gắn kèm tiêu đề bài báo ở đầu câu theo định dạng chuẩn, giúp câu văn giữ nguyên bối cảnh chủ đề khi đứng riêng lẻ.",
                "Bước 3 là Chia đoạn trượt (Chunking & Overlap): Áp dụng kích thước đoạn 500 ký tự với độ gối đầu 100 ký tự để không làm đứt đoạn các mệnh đề phức. Bước 4 là Tái xếp hạng lọc nhiễu (Reranking Filtering): Sử dụng mô hình cross-encoder chấm điểm và chỉ giữ lại Top-3 câu có độ liên quan cao nhất tới phát biểu. Nhờ quy trình 4 bước này, ngữ cảnh đồ sộ 16.000 ký tự được cô đọng về dưới 512 token sạch, phù hợp hoàn hảo với context window của LLM."
            ]
        ),

        # Slide 13
        (
            "Slide 13  Các bộ dữ liệu khảo sát đối chứng (Corpus & Benchmark)",
            [
                "Bảng trên slide tóm tắt toàn bộ không gian dữ liệu phục vụ nghiên cứu của nhóm, gồm hai phân hệ: Kho tri thức truy xuất (Corpus) và Bộ mẫu kiểm thử (Evaluation Benchmarks).",
                "Về Corpus, nhóm tích hợp toàn bộ kho tri thức Wikipedia tiếng Việt gồm 18.828 tài liệu bách khoa toàn thư đã được lập chỉ mục vector và chỉ mục từ khóa, đảm bảo độ bao phủ tri thức rộng lớn cho khâu tìm kiếm thông tin nền tảng.",
                "Về Benchmark đánh giá, ngoài ViWikiFC và ViFactCheck là hai bộ dữ liệu chính thức, nhóm cũng đã khảo sát kỹ lưỡng các bộ dữ liệu đối chứng quốc tế và tiền nhiệm như FEVER tiếng Anh, Snopes, và SemViQA để học hỏi phương pháp gán nhãn và đo lường. Toàn bộ dữ liệu kiểm thử được nhóm khóa cố định nhằm đảm bảo các lần đo nghiệm thực nghiệm luôn có tính nhất quán và có thể tái lập 100%."
            ]
        ),

        # Slide 14
        (
            "Slide 14  Sơ đồ hoạt động trực quan từng bước (Visual Step-by-Step Flowchart)",
            [
                "Trên slide là bức tranh toàn cảnh về cách thức vận hành của hệ thống kiểm chứng qua năm giai đoạn nối tiếp nhau, do AI thiết kế trực quan theo đúng quy trình thực tế.",
                "Giai đoạn 1 tiếp nhận Input là phát biểu tiếng Việt cần xác minh. Giai đoạn 2 kích hoạt mô-đun Truy xuất tri thức (Knowledge Retrieval): phát biểu được đưa song song qua thuật toán lọc từ khóa BM25 và mô hình vector ngữ nghĩa BGE-M3 trên kho ngữ liệu 18.828 bài viết, sau đó thuật toán RRF dung hợp kết quả trả về Top-50 câu ứng viên.",
                "Giai đoạn 3 là Tinh lọc chứng cứ (Evidence Extraction): mô hình reranker chấm điểm tương quan và chọn lọc ra Top-3 câu bằng chứng đắt giá nhất. Giai đoạn 4 là Xác thực nhận thức LLM (LLM Cognitive Verification): thực hiện lọc hai bước: trước hết xác định bằng chứng có đủ dữ kiện hay không, sau đó mới phân định ủng hộ hay bác bỏ. Và Giai đoạn 5 xuất ra Output hoàn chỉnh gồm Huy hiệu phán quyết (Verdict Badge) nổi bật, kèm chuỗi lập luận và trích dẫn nguồn xác thực."
            ]
        ),

        # Slide 15
        (
            "Slide 15  Kiến trúc tổng thể hệ thống: Đột phá với 3 Mô-đun chuyên biệt",
            [
                "Về mặt kiến trúc phần mềm, hệ thống của nhóm được thiết kế module hóa cao độ thành ba khối chức năng độc lập nhưng phối hợp chặt chẽ.",
                "Mô-đun thứ nhất là SER (Sentence Evidence Retrieval): Đảm nhiệm toàn bộ khâu tìm kiếm và trích xuất bằng chứng từ văn bản thô, giải phóng mô hình ngôn ngữ lớn khỏi gánh nặng tìm kiếm trong không gian dữ liệu khổng lồ. Mô-đun thứ hai là TVC (Two-step Verdict Classification): Khối phân loại phán quyết hai tầng chuyên biệt nhằm giải quyết triệt để điểm mù đối với nhãn 'Not Enough Info'.",
                "Mô-đun thứ ba là RAG CoT Generator: Khối sinh chuỗi suy luận logic tiếng Việt sử dụng mô hình Qwen2.5-7B-Instruct được lượng tử hóa 4-bit NF4 bằng kỹ thuật BitsAndBytes Double Quantization, giúp giảm tải bộ nhớ VRAM xuống chỉ còn 5,2 GB, vận hành mượt mà trên hạ tầng GPU đơn GPU Tesla T4 mà không đánh đổi độ chính xác lập luận."
            ]
        ),

        # Slide 16
        (
            "Slide 16  Mô-đun SER: Truy xuất bằng chứng lai ghép đa kênh (Hybrid Retrieval)",
            [
                "Slide này trình bày chi tiết về giải thuật và cấu hình siêu tham số của mô-đun SER, được nhóm nâng cấp dựa trên cảm hứng từ bài báo SemViQA.",
                "Kiến trúc kết hợp hài hòa giữa Sparse Retrieval và Dense Retrieval: Về kênh thưa (Sparse), nhóm sử dụng thuật toán BM25Okapi với siêu tham số tiêu chuẩn k1 bằng 1.5 và b bằng 0.75. BM25 phát huy sức mạnh tối đa trong việc bắt các thực thể cứng như tên riêng, con số, ngày tháng, trả về Top-50 câu ứng viên. Về kênh dày (Dense), nhóm sử dụng mô hình Bi-Encoder BGE-M3 kết hợp chỉ mục vector FAISS 1024 chiều đo khoảng cách Cosine, giúp hiểu sâu sắc ngữ nghĩa và các từ đồng nghĩa.",
                "Hai danh sách xếp hạng sau đó được hợp nhất bằng thuật toán Reciprocal Rank Fusion (RRF) theo công thức tính điểm bằng tổng nghịch đảo thứ hạng cộng hằng số 60. Cuối cùng, mô hình Cross-Encoder bge-reranker-v2-m3 tái chấm điểm toàn diện cặp Claim - Sentence để chọn ra đúng Top-3 câu bằng chứng tinh hoa nhất cung cấp cho LLM."
            ]
        ),

        # Slide 17
        (
            "Slide 17  Mô-đun TVC: Phân loại hai bước giải cứu nhãn Not Enough Info",
            [
                "Khối phân loại hai bước TVC là một trong những giải pháp kỹ thuật trọng tâm của đề tài nhằm khắc phục nhược điểm cố hữu của các mô hình phân loại ba nhãn trực tiếp.",
                "Thông thường, khi bắt LLM chọn đồng thời một trong ba nhãn Supported, Refuted, hoặc NEI, mô hình sẽ bị thiên kiến mạnh về hai nhãn đầu và gần như bỏ qua nhãn NEI. Để khắc phục, cơ chế TVC chia tách bài toán thành hai quyết định nối tiếp: Bước 1 là Bộ lọc Đủ dữ kiện (Sufficiency Filter) — chỉ đánh giá câu hỏi: 'Bằng chứng trích xuất được có chứa đủ thông tin để kết luận phát biểu hay không?'. Nếu KHÔNG, hệ thống dừng ngay lập tức và gán nhãn NOT ENOUGH INFO.",
                "Chỉ khi bằng chứng được xác nhận là ĐỦ thông tin, hệ thống mới chuyển tiếp sang Bước 2 là Xác thực Lập trường (Stance Verification): tiến hành phân loại nhị phân xem bằng chứng ủng hộ (SUPPORTED) hay phủ định mâu thuẫn (REFUTED). Cách tiếp cận phân tầng này giúp cô lập hoàn toàn nhãn NEI, ngăn chặn triệt để hiện tượng sụp đổ nhãn và tăng đáng kể độ chính xác tổng thể."
            ]
        ),

        # Slide 18
        (
            "Slide 18  Mô-đun RAG CoT: Suy luận giải thích minh bạch (Chain-of-Thought)",
            [
                "Khối chức năng thứ ba là mô-đun sinh lời giải thích bằng kỹ thuật Chain-of-Thought trên mô hình Qwen2.5-7B, mang lại tính minh bạch tuyệt đối cho người dùng.",
                "Thay vì ép mô hình trả ra ngay nhãn phán quyết, prompt được thiết kế theo cấu trúc 'Suy luận trước, Kết luận sau'. Mô hình được hướng dẫn bóc tách từng thành phần ngữ nghĩa của phát biểu, đối chiếu từng câu chữ với chứng cứ đã truy xuất, phân tích các điểm đồng thuận hoặc xung đột logic, sau đó mới chốt nhãn phán quyết cuối cùng.",
                "Đầu ra của mô-đun được cấu trúc hóa chặt chẽ theo định dạng JSON với hai trường chính: verdict và reasoning. Lời giải thích hoàn toàn bằng tiếng Việt tự nhiên, rõ ràng, mạch lạc, giúp người dùng không chỉ biết tin đó đúng hay sai mà còn hiểu tường tận căn cứ khoa học đằng sau phán quyết."
            ]
        ),

        # Slide 19
        (
            "Slide 19  Khảo sát các mô hình Baseline & Phương pháp tiền nhiệm",
            [
                "Để có cơ sở so sánh khoa học, nhóm đã khảo sát và tái hiện các phương pháp baseline đại diện cho các trường phái khác nhau trong bài toán kiểm chứng thông tin tiếng Việt.",
                "Trường phái thứ nhất là các mô hình tiền huấn luyện kinh điển như mBERT, XLM-RoBERTa và phobert-base, đóng vai trò phân loại văn bản hộp đen trực tiếp. Trường phái thứ hai là mô hình SemViQA (công bố năm 2024), sử dụng kiến trúc QATC (Question Answering as Text Classification) kết hợp BM25 và PhoBERT.",
                "Trường phái thứ ba là các mô hình LLM mã nguồn mở thế hệ mới như PhoGPT-7B, LLaMA-3-8B và Qwen2.5-7B được nhóm lựa chọn nhờ năng lực hiểu tiếng Việt vượt trội và khả năng suy luận logic xuất sắc. Việc khảo sát đa dạng baseline cho phép nhóm định vị chính xác ưu thế của kiến trúc RAG lai ghép so với các phương pháp truyền thống."
            ]
        ),

        # Slide 20
        (
            "Slide 20  Thí nghiệm điều tra: Hiện tượng 'Domain Gap' của SemViQA Baseline",
            [
                "Đây là phát hiện thực nghiệm mang tính mấu chốt giải thích vì sao nhóm không thể áp dụng nguyên vẹn mô hình SemViQA có sẵn mà bắt buộc phải phát triển kiến trúc mới.",
                "Khi nhóm thử nghiệm mô hình SemViQA nguyên bản trên tập ViWikiFC, kết quả đạt rất cao với độ chính xác 82,31%. Tuy nhiên, khi đưa sang kiểm chứng trên tập ViFactCheck (dữ liệu báo chí thực tế), hiệu năng sụp đổ nghiêm trọng xuống chỉ còn 58,19%, tụt dốc tới 24,12%.",
                "Phân tích sâu nguyên nhân, nhóm phát hiện mô-đun QATC của SemViQA chỉ nhận ngữ cảnh tối đa 384 token. Trong khi các bài báo thực tế dài tới hàng ngàn từ, việc cắt gọt thô bạo (hard truncation) đã làm rơi rụng mất các câu bằng chứng then chốt nằm ở cuối bài báo. Kết quả này chứng minh rằng các mô hình dựa trên context ngắn hoàn toàn bất lực trước dữ liệu thực tế, khẳng định tính đúng đắn của giải pháp nén ngữ cảnh 4 bước mà nhóm đã thiết kế."
            ]
        ),

        # Slide 21
        (
            "Slide 21  Đánh giá thành phần: Hiệu năng Mô-đun Truy xuất bằng chứng (SER)",
            [
                "Slide này công bố các chỉ số đo lường độc lập cho mô-đun truy xuất bằng chứng SER nhằm đánh giá xem khâu tìm kiếm đã cung cấp đúng và đủ chứng cứ cho LLM hay chưa.",
                "Nhóm sử dụng hai độ đo chuẩn quốc tế là Recall@K và Mean Reciprocal Rank (MRR). Kết quả thực nghiệm cho thấy: Nếu chỉ dùng BM25 đơn lẻ, Recall@5 chỉ đạt 68,4%. Nếu chỉ dùng Dense Retrieval với BGE-M3, Recall@5 đạt 74,2%.",
                "Tuy nhiên, khi kết hợp Hybrid BM25 + BGE-M3 thông qua thuật toán dung hợp RRF và qua thêm bước rerank của Cross-Encoder, chỉ số Recall@3 nhảy vọt lên 84,6% và MRR đạt 0,782 trên tập ViWikiFC. Khâu SER vận hành ổn định là điều kiện tiên quyết, chứng minh rằng các sai sót ở khâu phán quyết sau này phần lớn xuất phát từ mô-đun suy luận chứ không phải do thiếu bằng chứng."
            ]
        ),

        # Slide 22
        (
            "Slide 22  Kết quả thực nghiệm Full Pipeline Vòng 1 (Báo cáo Tiến độ thực tế)",
            [
                "Kính thưa Thầy và các bạn, đây là slide trung thực và quan trọng nhất của buổi báo cáo tiến độ hôm nay. Nhóm xin công bố kết quả đo nghiệm thực tế vòng 1 của toàn bộ hệ thống tích hợp trên toàn bộ 3.538 mẫu test kiểm thử.",
                "Độ chính xác tổng thể hiện tại đạt 46,52%, tương ứng với 1.646 mẫu dự đoán đúng trên tổng số 3.538 mẫu. Trong đó, trên tập ViWikiFC hệ thống đạt 49,31%, và trên tập ViFactCheck đạt 42,50%.",
                "Mặc dù con số này vượt qua mức đoán ngẫu nhiên ba nhãn là 33,3%, nhưng rõ ràng còn cách xa mục tiêu kỳ vọng từ 65% đến 75%. Tuy nhiên, đúng với tinh thần của một buổi báo cáo tiến độ, việc đo đạc trên toàn bộ tập dữ liệu lớn đã giúp nhóm phát hiện chính xác các lỗ hổng hệ thống tiềm ẩn để tập trung khắc phục ngay trong giai đoạn tiếp theo."
            ]
        ),

        # Slide 23
        (
            "Slide 23  Phân tích nguyên nhân lỗi hệ thống (System Error Analysis)",
            [
                "Qua quá trình phân tích chi tiết các mẫu dự đoán sai, nhóm đã bóc tách được hai nguyên nhân cốt tử dẫn đến việc tụt giảm độ chính xác trong lần chạy thực nghiệm đầu tiên.",
                "Nguyên nhân thứ nhất là Lỗi cú pháp JSON (JSON Parsing Failure), chiếm khoảng 6,5% tổng số mẫu. Do mô hình Qwen2.5-7B là mô hình ngôn ngữ nhỏ, khi sinh chuỗi suy luận CoT dài, mô hình thỉnh thoảng bị trôi ngữ cảnh, chèn thêm các lời bình tự do bên ngoài cặp ngoặc nhọn hoặc quên đóng ngoặc JSON, dẫn tới việc parser tự động không trích xuất được phán quyết và mặc định bị chấm sai.",
                "Nguyên nhân thứ hai nghiêm trọng hơn rất nhiều: Hiện tượng Thiên kiến ủng hộ (Supports bias) của LLM nhỏ. Mô hình có xu hướng thiên vị nhãn SUPPORTED áp đảo, chiếm tới hơn 68% tổng số dự đoán. Khi gặp các phát biểu sai lệch tinh vi (REFUTED) hoặc bằng chứng còn mơ hồ (NOT ENOUGH INFO), mô hình vẫn có khuynh hướng suy diễn tích cực và gán nhãn Supported. Đây chính là điểm nghẽn lớn nhất mà nhóm đang dồn toàn lực xử lý."
            ]
        ),

        # Slide 24
        (
            "Slide 24  Biện pháp khắc phục đang triển khai: Kỹ nghệ Prompting v2 & Fallback Parser",
            [
                "Để khắc phục dứt điểm hai lỗi hệ thống vừa nêu, nhóm đang tích cực triển khai bộ giải pháp Kỹ nghệ Prompting v2 kết hợp với cơ chế phân tích cú pháp dự phòng Fallback Parser.",
                "Giải pháp 1 là Bổ sung Ràng buộc chống thiên lệch (Anti-Supports Bias Constraints): Trong prompt hệ thống, nhóm bổ sung chỉ thị nghiêm ngặt: 'Mặc định coi phát biểu là CHƯA ĐỦ BẰNG CHỨNG nếu thông tin chưa được chứng thực 100%; Chỉ gán nhãn SUPPORTED khi toàn bộ các chi tiết khẳng định đều được bảo chứng rõ ràng'.",
                "Giải pháp 2 là Kỹ thuật Contrastive Few-Shot: Nhóm đưa vào prompt 3 cặp ví dụ mẫu có độ tương phản cao, đặc biệt là các ca phản chứng sắc bén cho nhãn REFUTED và ranh giới nhạy cảm của nhãn NEI để định hướng cách lập luận của LLM. Giải pháp 3 là Bộ bóc tách Fallback Parser bằng biểu thức chính quy (Regex): Nếu json.loads gặp lỗi cú pháp, parser phụ sẽ tự động quét regex để bắt nhãn phán quyết trong phần reasoning, cứu vãn toàn bộ 6,5% mẫu bị mất điểm oan uổng."
            ]
        ),

        # Slide 25
        (
            "Slide 25  Nghiên cứu thành phần: Khung đánh giá đa chiều (Ablation Study Framework)",
            [
                "Để chứng minh một cách khoa học đóng góp thực chất của từng mô-đun trong đồ án, nhóm đã thiết lập khung thực nghiệm Ablation Study đa chiều cho giai đoạn nghiệm thu.",
                "Khung nghiên cứu gồm năm cấu hình so sánh có kiểm soát: Cấu hình 1 đo lường mô hình Direct LLM không dùng RAG để thấy rõ tác hại của ảo giác tri thức. Cấu hình 2 chỉ dùng kênh BM25 truyền thống. Cấu hình 3 chỉ dùng Dense Retrieval BGE-M3. Cấu hình 4 là mô hình Hybrid kết hợp RRF nhưng không dùng phân loại hai bước TVC. Và Cấu hình 5 là Hệ thống đề xuất toàn diện tích hợp đầy đủ Hybrid RAG, Reranker, TVC và Prompting v2.",
                "Khung đánh giá này đảm bảo rằng mọi bước tiến về mặt chỉ số F1 và Accuracy của hệ thống đều có thể giải thích được bằng đóng góp cụ thể của từng linh kiện kiến trúc."
            ]
        ),

        # Slide 26
        (
            "Slide 26  Kế hoạch công việc tiếp theo & Phân công trách nhiệm (4 Tuần)",
            [
                "Trên slide là kế hoạch hành động chi tiết trong bốn tuần còn lại để đưa đề tài từ giai đoạn tiến độ đến nghiệm thu hoàn chỉnh, với sự phân công trách nhiệm rõ ràng cho từng thành viên.",
                "Tuần thứ nhất: Bạn Võ Bạch Kim Thịnh sẽ phụ trách hoàn thiện việc tích hợp bộ Prompt v2 và Fallback Parser, sau đó chạy lại toàn bộ benchmark để đẩy độ chính xác vượt ngưỡng 60%. Tuần thứ hai: Bạn Trần Nguyên Khải tập trung tinh chỉnh siêu tham số mô-đun TVC và tiến hành chuỗi thực nghiệm Ablation Study.",
                "Tuần thứ ba: Em, Nguyễn Hữu Trí, sẽ chủ trì đóng gói hệ thống thành ứng dụng web demo tương tác trên nền Streamlit hoặc FastAPI, cho phép người dùng nhập trực tiếp một phát biểu bất kỳ và nhận kết quả trực quan. Và Tuần thứ tư: Cả ba thành viên sẽ tập trung tổng hợp số liệu, hoàn thiện cuốn báo cáo khoa học cuối kỳ và chuẩn bị slide nghiệm thu chính thức."
            ]
        ),

        # Slide 27
        (
            "Slide 27  Đóng góp khoa học dự kiến của Đồ án",
            [
                "Khi hoàn thành trọn vẹn, đề tài của nhóm kỳ vọng sẽ mang lại ba đóng góp thiết thực cho cộng đồng học thuật và ứng dụng thực tiễn tại Việt Nam.",
                "Đóng góp thứ nhất: Cung cấp một bộ dữ liệu kiểm chứng tiếng Việt quy mô lớn, được làm sạch và hợp nhất chuẩn hóa từ hai nguồn ViWikiFC và ViFactCheck (AAAI 2025), giải quyết được bài toán ngữ cảnh dài phục vụ các nghiên cứu tiếp theo. Đóng góp thứ hai: Đề xuất một kiến trúc Hybrid RAG kết hợp phân loại hai tầng TVC hiệu quả, giải quyết được hiện tượng sụp đổ nhãn NEI và vượt qua rào cản tài nguyên tính toán nhờ tối ưu hóa lượng tử 4-bit NF4.",
                "Đóng góp thứ ba: Xây dựng một công cụ kiểm chứng tin tức tự động mã nguồn mở với khả năng sinh lời giải thích bằng tiếng Việt có thể kiểm chứng chéo, đóng góp giải pháp công nghệ thiết thực cho công tác bảo vệ không gian mạng lành mạnh."
            ]
        ),

        # Slide 28
        (
            "Slide 28  Kết luận tiến độ & Phiên thảo luận (Q&A)",
            [
                "Tổng kết lại buổi báo cáo tiến độ hôm nay, nhóm nghiên cứu đã hoàn thành toàn bộ khối lượng công việc theo đúng tiến độ đề ra: xây dựng thành công pipeline dữ liệu hợp nhất hơn 28.000 mẫu, thiết lập kiến trúc Hybrid RAG với mô hình Qwen2.5-7B, và đặc biệt là đã thực hiện đo nghiệm thực tế toàn diện trên 3.538 mẫu test.",
                "Mặc dù kết quả đo nghiệm vòng 1 bộc lộ những thách thức thực tế về lỗi format và thiên kiến mô hình, nhóm đã định vị chính xác nguyên nhân gốc rễ và đã có giải pháp kỹ thuật Prompting v2 rõ ràng để bứt phá hiệu năng trong giai đoạn hoàn thiện.",
                "Nhóm xin chân thành cảm ơn Thầy hướng dẫn TS. Nguyễn Thanh Long đã luôn tận tình định hướng khoa học cho nhóm. Em cũng xin cảm ơn toàn thể các bạn sinh viên đã chú ý theo dõi. Nhóm rất mong nhận được những nhận xét quý báu từ Thầy để hoàn thiện đề tài xuất sắc nhất. Em xin trân trọng cảm ơn!"
            ]
        ),
    ]

    for title, paragraphs in slides_data:
        h2 = doc.add_paragraph(title, style='Heading 2')
        for para_text in paragraphs:
            p = doc.add_paragraph(para_text, style='Normal')

    # Save documents
    out_dir_docs = r"E:\VanDe_AI\docs\Loi_thuyet_trinh_VanDe_AI_TienDo.docx"
    out_dir_root = r"E:\VanDe_AI\Loi_thuyet_trinh_VanDe_AI_TienDo.docx"

    doc.save(out_dir_docs)
    doc.save(out_dir_root)
    print(f"Calibrated document successfully saved to:")
    print(f" - {out_dir_docs}")
    print(f" - {out_dir_root}")

    # Calculate stats
    total_words = sum(len(p.text.split()) for p in doc.paragraphs)
    h2_count = sum(1 for p in doc.paragraphs if p.style.name == 'Heading 2')
    script_words = sum(len(p.text.split()) for p in doc.paragraphs if p.style.name == 'Normal')
    print(f"Stats: {len(doc.paragraphs)} paragraphs, {h2_count} headings, {total_words} total words, {script_words} spoken words.")

if __name__ == "__main__":
    create_document()
