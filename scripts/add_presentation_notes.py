# -*- coding: utf-8 -*-
"""
Script to add comprehensive presentation notes (speaker notes) to TinGiaLLM_TienDo.pptx.
Constraint: DO NOT modify any slide content, shapes, or design. ONLY update slide notes!
Target Presentation Duration: ~25 minutes total across 28 slides.
"""

import pptx

PPTX_PATH = r'E:\VanDe_AI\docs\TinGiaLLM_TienDo.pptx'

notes_dict = {
    1: """[Thời lượng dự kiến: ~45 giây]
[Mục tiêu: Chào hỏi, giới thiệu thành viên, giảng viên hướng dẫn và định vị buổi báo cáo tiến độ]

LỜI THOẠI THUYẾT TRÌNH:
"Kính chào Thầy hướng dẫn TS. Nguyễn Thanh Long và toàn thể các bạn sinh viên. 
Hôm nay, đại diện cho nhóm nghiên cứu gồm 3 thành viên: Nguyễn Hữu Trí, Võ Bạch Kim Thịnh và Trần Nguyên Khải, em xin phép trình bày Báo cáo tiến độ đồ án môn học Các vấn đề hiện đại trong Trí tuệ Nhân tạo với đề tài: 'Mô hình ngôn ngữ lớn cho phát hiện tin giả và kiểm chứng thông tin tiếng Việt'.

Đây là buổi báo cáo tiến độ vòng 1, nhằm trình bày cơ sở lý luận, phương pháp luận đã xây dựng, số liệu đo lường thực tế lần đầu trên toàn bộ tập kiểm thử, và các giải pháp kỹ thuật nhóm đang tích cực triển khai để chuẩn bị cho buổi bảo vệ cuối kỳ."
""",

    2: """[Thời lượng dự kiến: ~45 giây]
[Mục tiêu: Giới thiệu ngắn gọn cấu trúc 6 phần của bài báo cáo, tạo lộ trình rõ ràng cho người nghe]

LỜI THOẠI THUYẾT TRÌNH:
"Bài báo cáo tiến độ hôm nay của nhóm sẽ đi qua 6 phần trọng tâm:
1. Bối cảnh và lý do nghiên cứu: Vì sao các phương pháp phát hiện tin giả truyền thống thất bại trước Generative AI.
2. Đặc tả bài toán: Quy cách Input/Output có cấu trúc và các ví dụ minh họa thực tế 3 nhãn.
3. Thu thập và chuẩn hóa dữ liệu: Phân tích 2 benchmark ViWikiFC và ViFactCheck (AAAI 2025).
4. Kiến trúc và hoạt động pipeline: Sơ đồ trực quan AI và chi tiết các mô-đun SER, TVC, RAG CoT.
5. Kết quả tiến độ và phân tích lỗi: Số liệu chạy thực tế lần đầu trên 3.538 mẫu test, bóc tách lỗi 'Supports bias' và giải pháp Prompt v2.
6. Kế hoạch hoàn thiện và đóng góp khoa học dự kiến của đề tài."
""",

    3: """[Thời lượng dự kiến: ~60 giây]
[Mục tiêu: Làm rõ tính cấp bách và lý do vì sao phải chuyển dịch sang Fact Verification]

LỜI THOẠI THUYẾT TRÌNH:
"Thưa Thầy và các bạn, với sự bùng nổ của các mô hình sinh (Generative AI) như ChatGPT hay LLaMA, tin giả ngày nay đã bước sang một kỷ nguyên hoàn toàn mới. 
Trước đây, tin giả do con người viết thường lộ rõ cảm xúc kích động, lỗi chính tả hoặc văn phong giật gân, giúp các bộ phân loại văn phong cổ điển dễ dàng phát hiện. Nhưng hiện nay, tin giả do LLM tạo ra có văn phong trau chuốt, cấu trúc ngữ pháp hoàn hảo và độ giống với báo chí chính thống gần như tuyệt đối.

Điều này khiến cách tiếp cận 'phát hiện tin giả cảm tính' hoàn toàn bị vô hiệu hóa. Để giải quyết, hướng đi tất yếu và duy nhất là chuyển dịch căn bản sang 'Kiểm chứng thông tin dựa trên bằng chứng' (Fact Verification). Mọi phát biểu phải được đối chiếu trực tiếp với các kho dữ kiện sự thật tin cậy để đưa ra kết luận có căn cứ chứng minh minh bạch."
""",

    4: """[Thời lượng dự kiến: ~60 giây]
[Mục tiêu: Đối chiếu khoa học giữa FND truyền thống, FEVER và giải pháp đề xuất]

LỜI THOẠI THUYẾT TRÌNH:
"Tại slide này, nhóm muốn phân định rõ ràng bản chất giữa hai hướng tiếp cận qua bảng so sánh:
- Về bản chất: Phát hiện tin giả truyền thống (FND) chỉ là bài toán phân loại nhị phân 2 nhãn Thật/Giả, xem xét văn bản như một 'hộp đen' và không thể giải thích nguyên nhân.
- Ngược lại, Kiểm chứng thông tin (Fact Verification) chuẩn FEVER là bài toán Suy luận ngôn ngữ tự nhiên (NLI) với 3 nhãn khách quan: Supports (Ủng hộ), Refutes (Bác bỏ), và Not Enough Info (Không đủ thông tin).
- Phương pháp đề xuất của nhóm: Xây dựng pipeline RAG lai ghép kết hợp phân loại 2 bước TVC. Hệ thống nhận phát biểu bất kỳ, tự động truy xuất bằng chứng từ kho ngữ liệu mở, kiểm tra tính đầy đủ của thông tin, rồi mới đưa ra phán quyết và lập luận giải thích bằng tiếng Việt."
""",

    5: """[Thời lượng dự kiến: ~75 giây]
[Trọng tâm: Đặc tả chính xác Input và Output của bài toán, nhấn mạnh JSON Pydantic Schema]

LỜI THOẠI THUYẾT TRÌNH:
"Đây là đặc tả kỹ thuật nền tảng về Input và Output của hệ thống:
- ĐẦU VÀO (INPUT):
  1. Một phát biểu tiếng Việt tự nhiên (Claim), có thể là một câu ngắn hoặc một đoạn văn bản trích từ mạng xã hội hoặc báo chí.
  2. Kho ngữ cảnh/tri thức đối soát (Raw Context/Corpus) gồm 18.828 tài liệu bách khoa Wikipedia và bài báo từ 9 cơ quan báo chí chính thống. Lưu ý: hệ thống hoàn toàn KHÔNG được cấp sẵn câu bằng chứng vàng để đảm bảo tính thực tế.
- QUY TRÌNH XỬ LÝ: Phát biểu đi qua mô-đun SER để truy xuất Top-3 câu bằng chứng liên quan nhất, sau đó đi qua TVC để lọc tính đầy đủ và xác minh lập trường.
- ĐẦU RA (OUTPUT): Được chuẩn hóa nghiêm ngặt theo Pydantic JSON Schema với 4 trường:
  + 'verdict': Nhãn phán quyết chính thức (SUPPORTED, REFUTED, hoặc NOT_ENOUGH_INFO).
  + 'confidence_score': Điểm tin cậy từ 0.0 đến 1.0.
  + 'evidence_sentences': Danh sách các câu bằng chứng trích dẫn nguyên văn từ nguồn.
  + 'cot_rationale': Chuỗi lập luận Chain-of-Thought giải thích từng bước bằng tiếng Việt tự nhiên."
""",

    6: """[Thời lượng dự kiến: ~60 giây]
[Minh chứng: Phân tích ca SUPPORTED thực tế từ kho Wikipedia]

LỜI THOẠI THUYẾT TRÌNH:
"Để quý Thầy và các bạn hình dung rõ ràng, đây là một ví dụ thực tế về phán quyết SUPPORTED trích xuất từ tập kiểm thử:
- ĐẦU VÀO (CLAIM): 'Đại học Quốc gia Hà Nội được thành lập trên cơ sở tổ chức lại các trường đại học lớn tại thủ đô vào năm 1993.'
- BẰNG CHỨNG TRUY XUẤT (SER): Hệ thống tìm thấy câu nguyên văn: 'Năm 1993, Chính phủ ban hành Nghị định thành lập Đại học Quốc gia Hà Nội trên cơ sở sắp xếp, tổ chức lại một số trường đại học lớn trên địa bàn Hà Nội.'
- QUÁ TRÌNH SUY LUẬN TVC:
  + Bước 1 (Sufficiency Filter): Bằng chứng chứa đầy đủ thực thể 'Đại học Quốc gia Hà Nội', mốc thời gian 'năm 1993' và hành động 'tái cơ cấu' -> Xác nhận SUFFICIENT (Đủ dữ kiện).
  + Bước 2 (Stance Verification): Nội dung bằng chứng xác nhận hoàn toàn trùng khớp với phát biểu -> Gán nhãn SUPPORTED với điểm tin cậy cao 0.96.
- ĐẦU RA: JSON hoàn chỉnh kèm lập luận giải thích logic."
""",

    7: """[Thời lượng dự kiến: ~75 giây]
[Minh chứng: Đối chiếu ca REFUTED và ca NOT ENOUGH INFO - Nhấn mạnh cơ chế cứu nhãn NEI]

LỜI THOẠI THUYẾT TRÌNH:
"Ở slide này là hai trường hợp đối lập rất quan trọng:
1. Trường hợp REFUTED (Bác bỏ tin xuyên tạc):
   - Claim: 'Việt Nam là quốc gia không có đường biên giới trên đất liền với Cộng hòa Nhân dân Trung Hoa.'
   - Bằng chứng SER tìm thấy: Khẳng định đường biên giới trên đất liền dài khoảng 1.449,566 km qua 7 tỉnh phía Bắc.
   - Suy luận: Bằng chứng chỉ ra hai nước có biên giới dài gần 1.500 km, mâu thuẫn trực tiếp với từ 'không có' -> Hệ thống phán quyết REFUTED với độ tin cậy 0.98.
2. Trường hợp NOT ENOUGH INFO (Giải cứu sụp đổ NEI):
   - Claim: 'Bác sĩ Alexandre Yersin đã từng đạt giải Nobel Y học nhờ các công trình nghiên cứu dịch hạch tại Việt Nam.'
   - Bằng chứng SER tìm thấy: Xác nhận ông tìm ra vi khuẩn dịch hạch năm 1894 tại Hồng Kông và gắn bó tại Nha Trang, nhưng hoàn toàn KHÔNG đề cập việc ông có đạt giải Nobel hay không.
   - Suy luận: Bộ lọc TVC Bước 1 xác định INSUFFICIENT và lập tức DỪNG lại, gán nhãn NOT_ENOUGH_INFO (0.89). Cơ chế này ngăn chặn LLM tự bịa đặt rằng Yersin có giải Nobel."
""",

    8: """[Thời lượng dự kiến: ~60 giây]
[Minh chứng: Phân tích ca sai sót về bẫy suy luận thời gian - So sánh RAG 1 bước vs TVC 2 bước]

LỜI THOẠI THUYẾT TRÌNH:
"Đây là ca phân tích sai sót điển hình giúp nhóm rút ra bài học thiết kế mô hình:
- Phát biểu: 'Thành phố Đà Nẵng đã trở thành đô thị loại 1 trực thuộc Trung ương trước khi bước sang thế kỷ 21.'
- Bằng chứng trích xuất từ báo chí: 'Ngày 6/11/1996 tách tỉnh Quảng Nam - Đà Nẵng... Đến năm 2003, Đà Nẵng được công nhận là đô thị loại 1 trực thuộc Trung ương.'
- SO SÁNH HIỆU NĂNG:
  + Mô hình RAG 1 bước truyền thống bị bối rối giữa hai mốc năm 1996 và 2003, đồng thời thiếu khả năng suy luận số học nên không biết năm 2003 có nằm trước thế kỷ 21 hay không -> Dự đoán sai thành NEI.
  + Trong khi đó, phương pháp TVC 2 bước của nhóm đã bóc tách logic thời gian: năm 2003 thuộc thế kỷ 21, mâu thuẫn với khẳng định 'trước thế kỷ 21' -> Đưa ra phán quyết chính xác REFUTED.
- Đây là bằng chứng cho thấy cần bổ sung các quy tắc suy luận thời gian vào Prompt v2."
""",

    9: """[Thời lượng dự kiến: ~50 giây]
[Dữ liệu: So sánh 2 benchmark cốt lõi ViWikiFC và ViFactCheck AAAI 2025]

LỜI THOẠI THUYẾT TRÌNH:
"Bước sang phần dữ liệu, đề tài tích hợp hai bộ benchmark tiếng Việt lớn và chuẩn mực nhất hiện nay:
- ViWikiFC (2024): Gồm 20.919 mẫu trên miền Wikipedia tiếng Việt, đặc trưng bởi tỷ lệ 3 nhãn cân bằng tuyệt đối xấp xỉ 33.3%, loại trừ hoàn toàn nguy cơ mô hình học mẹo đoán đa số. Ngữ cảnh ở bộ này tương đối ngắn gọn (~384 tokens).
- ViFactCheck (công bố tại AAAI 2025): Gồm 7.232 mẫu do con người gán nhãn thủ công với hệ số đồng thuận Fleiss Kappa đạt 0.83. Điểm đặc biệt của ViFactCheck là miền ngữ cảnh báo chí thực tế cực kỳ dài (trung bình hơn 3.100 ký tự và tối đa lên tới 16.403 ký tự).
- Việc kết hợp hai bộ dữ liệu này cho phép nhóm đánh giá toàn diện cả trên miền bách khoa tri thức đóng và miền tin tức thời sự mở."
""",

    10: """[Thời lượng dự kiến: ~60 giây]
[EDA: Làm rõ thách thức vượt ngưỡng cửa sổ ngữ cảnh Transformer và bẫy Jaccard]

LỜI THOẠI THUYẾT TRÌNH:
"Hai biểu đồ trên slide thể hiện phát hiện quan trọng nhất trong quá trình phân tích khám phá dữ liệu (EDA):
- Biểu đồ bên trái thể hiện sự tương quan quy mô, trong khi biểu đồ bên phải (trích từ bài báo ViFactCheck) cho thấy độ dài context của báo chí trải dài tới hơn 16.000 ký tự.
- THÁCH THỨC KỸ THUẬT: Các mô hình phân loại Encoder như PhoBERT hay InfoXLM chỉ có cửa sổ ngữ cảnh tối đa 256–512 tokens. Khi áp dụng lên ViFactCheck, việc cắt cụt văn bản (truncation) sẽ làm mất tới hơn 80% nội dung, đánh rơi câu bằng chứng nằm ở cuối bài báo.
- Ngoài ra, chỉ số trùng lặp từ vựng Jaccard ở nhãn Supports lên tới 0.94, tạo ra bẫy từ vựng khiến các mô hình nông dễ bị lừa nếu không có cơ chế truy xuất ngữ nghĩa sâu."
""",

    11: """[Thời lượng dự kiến: ~45 giây]
[EDA: Phân bố 12 chuyên mục tin tức và 9 đầu báo chính thống]

LỜI THOẠI THUYẾT TRÌNH:
"Slide này trình bày chi tiết về độ bao phủ của bộ dữ liệu ViFactCheck theo biểu đồ trích từ bài báo AAAI 2025:
- Dữ liệu trải rộng trên 12 chuyên mục tin tức đa dạng: từ Chính trị, Pháp luật, Kinh tế, đến Y tế, Giáo dục, Thể thao và Công nghệ.
- Được thu thập từ đúng 9 cơ quan báo chí điện tử chính thống của Việt Nam, trong đó Cổng Thông tin điện tử Chính phủ chiếm tỷ lệ lớn nhất (~34%), kế đến là Tuổi Trẻ, Thanh Niên, VnExpress.
- Việc bao phủ 12 chuyên mục đảm bảo hệ thống kiểm chứng khi triển khai thực tế sẽ không bị thiên lệch miền (single-domain bias) mà có thể xử lý tin tức đa ngành trong đời sống xã hội."
""",

    12: """[Thời lượng dự kiến: ~60 giây]
[Chuẩn hóa: 4 bước Data Harmonization và nguyên tắc đánh giá công bằng]

LỜI THOẠI THUYẾT TRÌNH:
"Do hai bộ dữ liệu xuất phát từ các nguồn khác nhau, nhóm đã xây dựng quy trình chuẩn hóa gồm 4 bước liên hoàn:
1. Chuẩn hóa mã hóa: Đưa toàn bộ về Unicode NFC, khử sạch lỗi font tiếng Việt cổ (TCVN3, VNI) và mã HTML rác từ quá trình trích xuất báo chí.
2. Tách từ tiếng Việt: Sử dụng PyVi để phân tách từ ghép, giúp các thuật toán so khớp từ vựng như BM25 và mô hình embedding không bị nhầm lẫn ranh giới từ.
3. Ánh xạ nhãn thống nhất: Đồng bộ nhãn số {0, 1, 2} của ViFactCheck và nhãn chuỗi của ViWikiFC về chuẩn FEVER (SUPPORTS, REFUTES, NOT_ENOUGH_INFO).
4. Lược đồ 4 trường chung: claim, context, gold_label, source.
- NGUYÊN TẮC CÔNG BẰNG BẮT BUỘC: Hệ thống chạy retrieval trên ngữ cảnh thô của cả hai bộ, không dùng câu gold evidence có sẵn làm input để đảm bảo đánh giá toàn trình trung thực."
""",

    13: """[Thời lượng dự kiến: ~45 giây]
[Khảo sát mở rộng: Định vị 4 dataset phụ ReINTEL, VFND, ISOT, LIAR]

LỜI THOẠI THUYẾT TRÌNH:
"Ngoài 2 bộ dữ liệu cốt lõi, nhóm cũng đã khảo sát 4 bộ dữ liệu khác để định vị bài toán:
- ReINTEL (VLSP 2020) và VFND đại diện cho hướng phân loại tin giả nhị phân tiếng Việt trên mạng xã hội và báo lá cải.
- ISOT và LIAR là các benchmark tiếng Anh kinh điển giúp nhóm đối chuẩn năng lực zero-shot của các mô hình LLM nền tảng.
- Kết luận rút ra là: các bộ nhị phân không cung cấp được bằng chứng kiểm chứng, do đó việc tập trung thực nghiệm trên ViWikiFC và ViFactCheck là quyết định chuẩn mực và đúng trọng tâm khoa học nhất."
""",

    14: """[Thời lượng dự kiến: ~75 giây]
[Kiến trúc: Thuyết minh sơ đồ trực quan 5 giai đoạn do AI thiết kế]

LỜI THOẠI THUYẾT TRÌNH:
"Trên màn hình là sơ đồ kiến trúc trực quan quy trình 5 giai đoạn liên hoàn của hệ thống do mô hình AI đồ họa thiết kế:
1. Giai đoạn 1 (Input Claim): Tiếp nhận phát biểu tiếng Việt cần kiểm chứng từ người dùng.
2. Giai đoạn 2 (Knowledge Retrieval): Hệ thống đồng thời kích hoạt 2 kênh tìm kiếm trên kho 18.828 văn bản: kênh thưa BM25 bắt từ khóa/số liệu, và kênh dày BGE-M3 bắt ngữ nghĩa tương đồng.
3. Giai đoạn 3 (Ranking & Extraction): Dung hợp kết quả qua thuật toán RRF và đưa qua Cross-Encoder Reranker để chắt lọc Top-3 câu có độ liên quan cao nhất.
4. Giai đoạn 4 (LLM Cognitive Verification): Mô hình ngôn ngữ thực hiện phân loại 2 bước: Bước 1 kiểm tra xem dữ kiện có ĐỦ không (Sufficiency); nếu Đủ, Bước 2 mới xác định lập trường ỦNG HỘ hay BÁC BỎ.
5. Giai đoạn 5 (Structured Output): Xuất huy hiệu phán quyết 3 nhãn kèm lời giải thích Chain-of-Thought và nguồn trích dẫn."
""",

    15: """[Thời lượng dự kiến: ~60 giây]
[Kỹ thuật: Chi tiết 3 mô-đun và tối ưu hóa tài nguyên phần cứng]

LỜI THOẠI THUYẾT TRÌNH:
"Đi sâu vào chi tiết kỹ thuật, hệ thống được cấu trúc thành 3 mô-đun độc lập, có tính mở rộng cao:
- Mô-đun 1 (SER): Chịu trách nhiệm truy xuất bằng chứng ngữ nghĩa từ kho tài liệu mở.
- Mô-đun 2 (TVC): Đảm nhiệm vai trò phân loại phán quyết hai bước để khắc phục hiện tượng suy diễn quá đà.
- Mô-đun 3 (RAG Rationale): Khai thác năng lực của LLM để sinh chuỗi lập luận tự nhiên và khóa định dạng JSON bằng Pydantic.
- RÀNG BUỘC PHẦN CỨNG THỰC TẾ: Nhóm tối ưu hóa toàn bộ pipeline để có thể chạy mượt mà trên 1 GPU Tesla T4 (15GB VRAM) của môi trường Colab miễn phí, với tốc độ xử lý dưới 2 giây cho mỗi lượt kiểm chứng."
""",

    16: """[Thời lượng dự kiến: ~60 giây]
[Mô-đun SER: Cơ chế lai ghép BM25, BGE-M3, RRF và Cross-Encoder Reranker]

LỜI THOẠI THUYẾT TRÌNH:
"Slide này trình bày chi tiết về mô-đun SER, lấy cảm hứng từ kiến trúc SemViQA nhưng được nâng cấp:
- BM25Okapi: Đóng vai trò then chốt trong việc bắt chính xác các thực thể cứng như tên người, cơ quan, con số thống kê và mốc năm (Top-50).
- BGE-M3 + FAISS: Mô hình Bi-Encoder 1024 chiều chịu trách nhiệm bắt các ngữ cảnh diễn đạt hoán dụ hoặc đồng nghĩa mà từ vựng không trùng khớp (Top-50).
- Reciprocal Rank Fusion (RRF, k=60): Dung hợp danh sách Top-50 của hai kênh dựa trên thứ vị xếp hạng mà không lo ngại sự chênh lệch thang đo điểm số, giữ lại Top-20 câu ứng viên.
- Cross-Encoder (bge-reranker-v2-m3): Chấm điểm tương tác chéo sâu giữa Claim và từng câu ứng viên để chọn ra Top-3 câu bằng chứng tinh túy nhất gửi cho LLM."
""",

    17: """[Thời lượng dự kiến: ~60 giây]
[Mô-đun TVC: Cơ chế phân loại 2 bước giải cứu sụp đổ nhãn NEI - Dẫn chứng SemViQA]

LỜI THOẠI THUYẾT TRÌNH:
"Đây là kỹ thuật cốt lõi để giải quyết điểm yếu chí tử của LLM trong kiểm chứng thông tin:
- Như ma trận nhầm lẫn từ bài báo SemViQA trên màn hình đã chỉ ra: khi phân loại đồng thời 3 nhãn, LLM thường có xu hướng 'cố đoán mò' dựa trên kiến thức tham số nội tại, khiến F1 của nhãn Not Enough Info sụp đổ xuống chỉ 17.30%.
- GIẢI PHÁP TVC HAI BƯỚC:
  + Bước 1 (Sufficiency Filter): Đặt câu hỏi nhị phân nghiêm ngặt: 'Ngữ cảnh này có cung cấp đủ dữ kiện để khẳng định hay phủ định phát biểu không?' Nếu Không, hệ thống lập tức gán nhãn NOT_ENOUGH_INFO và dừng lại.
  + Bước 2 (Stance Verification): Chỉ khi dữ kiện đã đủ, mô hình mới tiến hành so sánh lập trường để chọn SUPPORTED hoặc REFUTED.
- Thực nghiệm SemViQA đã chứng minh TVC nâng F1 nhãn NEI từ 47.9% lên 78.4%."
""",

    18: """[Thời lượng dự kiến: ~60 giây]
[Mô-đun RAG CoT: Lựa chọn Qwen2.5-7B NF4 và cấu trúc Prompt ép khuôn Pydantic]

LỜI THOẠI THUYẾT TRÌNH:
"Ở mô-đun sinh lập luận và xuất kết quả:
- Về mô hình: Nhóm sử dụng Qwen2.5-3B-Instruct cho các thử nghiệm nhanh hiện tại và đã chuẩn bị sẵn cấu hình Qwen2.5-7B nén lượng tử hóa 4-bit NF4 (Double Quantization) chỉ chiếm khoảng 5.2GB VRAM, hoàn toàn vừa vặn trên GPU T4.
- Về kỹ nghệ Prompting Chain-of-Thought (CoT): Prompt được thiết kế bắt buộc mô hình phải trích xuất bằng chứng trước, sau đó viết chuỗi phân tích logic đối chiếu, rồi mới được đưa ra nhãn phán quyết cuối cùng.
- Khóa cấu trúc Pydantic Schema đảm bảo đầu ra luôn là JSON hợp lệ, phục vụ giao diện người dùng và các hệ thống downstream."
""",

    19: """[Thời lượng dự kiến: ~50 giây]
[Đối chuẩn: Khảo sát 7 mô hình Baseline SOTA và định vị khoảng trống]

LỜI THOẠI THUYẾT TRÌNH:
"Slide này tổng hợp 7 mốc baseline đã khảo sát để định vị hệ thống của nhóm:
- SemViQA hiện là SOTA trên ViWikiFC với Strict Accuracy đạt 80.82%.
- ViFactCheck Gemma đạt Macro-F1 85.94% khi fine-tune trên toàn bộ bài báo.
- Tuy nhiên, điểm hạn chế của SemViQA là sử dụng InfoXLM phân loại nên không có khả năng sinh lời giải thích bằng ngôn ngữ tự nhiên.
- Còn thực nghiệm Direct Prompting của nhóm chứng minh rằng nếu không có RAG, LLM chỉ đạt Strict Accuracy 0.00% vì không trích xuất được bằng chứng.
- Mục tiêu của nhóm là tiệm cận độ chính xác của SemViQA nhưng vượt trội hoàn toàn về tính minh bạch nhờ sinh giải thích CoT tiếng Việt."
""",

    20: """[Thời lượng dự kiến: ~60 giây]
[Thực nghiệm điều tra: Hiện tượng tụt 24.12 điểm % Domain Gap của SemViQA]

LỜI THOẠI THUYẾT TRÌNH:
"Thưa Thầy và các bạn, đây là thí nghiệm điều tra quan trọng nhất mà nhóm tự thực hiện trước khi thiết kế hệ thống:
- Nhóm đã tải mã nguồn SemViQA gốc và chạy thử nghiệm chéo trên cả hai tập dữ liệu:
  + Trên ViWikiFC (đúng miền bách khoa): SemViQA đạt 82.31%, khớp hoàn toàn với số liệu công bố 80.82%.
  + Tuy nhiên, khi đưa sang ViFactCheck (miền báo chí ngữ cảnh dài): Độ chính xác rơi tự do xuống 58.19%, sụt giảm tới 24.12 điểm phần trăm!
- Lý do: Mô-đun QATC của SemViQA bị giới hạn 384 tokens, cắt cụt bài báo dài khiến mô hình mất thông tin và đoán mù sang NEI.
- Thử nghiệm BM25-prefilter của nhóm chỉ giúp tăng nhẹ +0.83% (lên 59.02%), chứng minh rằng chỉ lọc từ khóa là không đủ, bắt buộc phải có Semantic Retrieval như BGE-M3."
""",

    21: """[Thời lượng dự kiến: ~50 giây]
[Thực nghiệm SER: Đánh giá Recall@k giữa BM25 và BGE-M3 trên ViWikiFC]

LỜI THOẠI THUYẾT TRÌNH:
"Biểu đồ trên màn hình thể hiện kết quả đánh giá thành phần mô-đun SER trên ViWikiFC có đối chiếu với bằng chứng vàng:
- Ở ngưỡng k = 5: Cả BM25 và BGE-M3 đều đạt tỷ lệ tìm thấy bằng chứng xấp xỉ 99.7% – 100% trên ngữ cảnh ngắn của Wikipedia.
- Tuy nhiên ở ngưỡng khắt khe hơn k = 3: BGE-M3 thể hiện ưu thế vượt trội khi đạt Recall 99.0% so với 97.3% của BM25.
- Phát hiện này khẳng định: đối với câu ngắn, BM25 có thể đáp ứng tốt; nhưng khi chuyển sang ngữ cảnh bài báo phức tạp, khả năng nắm bắt ngữ nghĩa của BGE-M3 là nhân tố quyết định thành bại của pipeline."
""",

    22: """[Thời lượng dự kiến: ~75 giây]
[Trọng tâm báo cáo tiến độ: Số liệu thực tế đợt 1 trên 3.538 mẫu test gộp (46.52%)]

LỜI THOẠI THUYẾT TRÌNH:
"Thưa Thầy, do đây là buổi Báo cáo Tiến độ, nhóm xin phép báo cáo hoàn toàn trung thực số liệu đo lường thực tế đợt 1 vừa chạy xong trên toàn bộ 3.538 mẫu test gộp:
- Độ chính xác toàn trình đạt 46.52% (1.646 mẫu đúng trên 3.538 mẫu).
- Phân tích theo từng miền: Tập bách khoa ViWikiFC đạt 49.31%, trong khi tập báo chí ViFactCheck đạt 42.50%.
- Nhóm nhìn nhận thẳng thắn: Kết quả vòng 1 này thấp hơn so với baseline SemViQA (80.82%) và thấp hơn kỳ vọng hoàn thiện của đồ án. Tuy nhiên, đây là kết quả zero-shot thực tế của mô hình ngôn ngữ nhỏ Qwen2.5-3B khi chưa tối ưu prompt.
- Điều quan trọng nhất là việc chạy toàn bộ 3.538 mẫu đã cung cấp bộ log dữ liệu đầy đủ để nhóm tiến hành phân tích lỗi có hệ thống ở slide tiếp theo."
""",

    23: """[Thời lượng dự kiến: ~75 giây]
[Phân tích lỗi hệ thống: Bóc tách lỗi format 6.5% và lỗi Supports bias cốt lõi]

LỜI THOẠI THUYẾT TRÌNH:
"Qua phân tích chuyên sâu các ca dự đoán sai, nhóm đã bóc tách được 2 lỗi hệ thống cốt tử:
1. Lỗi định dạng cú pháp JSON (chiếm 6.5% số mẫu): Mô hình thỉnh thoảng sinh thêm lời dẫn tự do hoặc ký tự markdown rác ngoài cặp ngoặc nhọn, làm bộ phân tích cú pháp JSON bị crash và đánh mất điểm ở những ca mô hình vốn đã suy luận đúng.
2. Thiên vị đồng thuận ('Supports bias') của Small LLM: Đây là lỗi chính chiếm đa số sai sót. Khi đọc ngữ cảnh dài, mô hình Qwen2.5-3B có xu hướng chỉ khớp chủ đề chung — thấy bài báo nhắc đến đúng sự kiện hoặc nhân vật là lập tức vội vã phán SUPPORTS. Mô hình bỏ qua các chi tiết vi mô mang tính quyết định như mốc thời gian, số liệu thống kê hoặc từ ngữ phủ định ngầm."
""",

    24: """[Thời lượng dự kiến: ~75 giây]
[Giải pháp: Kỹ nghệ Prompting v2 với 3 cải tiến lớn và tiến độ thử nghiệm 150 mẫu]

LỜI THOẠI THUYẾT TRÌNH:
"Để khắc phục triệt để 2 lỗi hệ thống trên, nhóm đã thiết kế phiên bản Prompt Engineering v2 với 3 cải tiến lớn:
1. Ràng buộc chống Supports bias: Bổ sung điều khoản nghiêm ngặt trong System Prompt: 'Chỉ được chọn SUPPORTS khi và chỉ khi TẤT CẢ con số, thời gian, tên riêng trong phát biểu KHỚP CHÍNH XÁC 100% với bằng chứng; nếu có bất kỳ sai lệch nào dù nhỏ, phải chọn REFUTED'.
2. Cơ chế Few-shot Phản chứng: Đưa trực tiếp 3 cặp ví dụ đối chứng cụ thể vào prompt để dạy mô hình phân biệt giữa 'cùng chủ đề nhưng sai dữ kiện' với 'ủng hộ thực sự'.
3. Tối ưu Tokens & Regex Fallback Parser: Giảm max tokens sinh từ 512 xuống 256 để tránh lan man, đồng thời bổ sung bộ bóc tách regex tự động trích xuất JSON nhằm cứu vãn 6.5% lỗi cú pháp.
- Hiện tại, nhóm đang nghiệm thu Prompt v2 trên tập con 150 mẫu trước khi chạy lại full 3.538 mẫu."
""",

    25: """[Thời lượng dự kiến: ~50 giây]
[Ablation Study: Khung đối chứng 3 cấu hình LLM thuần, RAG 1 bước và SER+TVC+RAG]

LỜI THOẠI THUYẾT TRÌNH:
"Slide này trình bày khung thực nghiệm Ablation Study nhằm chứng minh tính đóng góp của từng thành phần:
- Cấu hình 1 (LLM thuần không RAG): Đã chạy xong, F1 nhãn NEI chỉ đạt 17.3% và Strict FEVER là 0.0%, chứng minh LLM không thể tự kiểm chứng nếu thiếu truy xuất ngoài.
- Cấu hình 2 (RAG 1 bước truyền thống): Mắc kẹt ở Supports bias và nhầm lẫn mốc thời gian.
- Cấu hình 3 (SER + TVC + RAG đề xuất): Tách biệt khâu lọc đủ dữ kiện và áp dụng Prompt v2, được kỳ vọng sẽ giải quyết triệt để sụp đổ nhãn NEI và đưa độ chính xác tiệm cận mốc mong đợi."
""",

    26: """[Thời lượng dự kiến: ~50 giây]
[Lộ trình hoàn thiện: 4 nhiệm vụ trong 4 tuần tiếp theo]

LỜI THOẠI THUYẾT TRÌNH:
"Từ các kết quả và phân tích trên, nhóm đã đề ra lộ trình 4 tuần hoàn thiện đồ án:
- Tuần 1: Hoàn tất nghiệm thu Prompt v2 trên 150 mẫu và chạy lại toàn bộ 3.538 mẫu test.
- Tuần 2: Đánh giá hiệu ứng mở rộng tham số (Scaling Effect) với Qwen2.5-7B lượng tử hóa NF4 4-bit trên GPU T4.
- Tuần 3: Hoàn thiện báo cáo khoa học, hoàn thành Chương 2 Tổng quan tài liệu và phân tích chi tiết Chương 5.
- Tuần 4: Đóng gói mã nguồn, xây dựng bản demo giao diện web tương tác bằng Streamlit để phục vụ buổi bảo vệ chính thức."
""",

    27: """[Thời lượng dự kiến: ~45 giây]
[Đóng góp khoa học: 3 đóng góp dự kiến cho cộng đồng nghiên cứu tiếng Việt]

LỜI THOẠI THUYẾT TRÌNH:
"Đề tài hướng tới 3 đóng góp khoa học chính cho cộng đồng nghiên cứu tiếng Việt:
1. Lần đầu tiên định lượng cụ thể hạn chế Domain Gap của các mô hình Encoder (SemViQA) khi đối mặt với văn bản ngữ cảnh dài từ báo chí thời sự.
2. Chứng minh bằng thực nghiệm rằng truy xuất từ vựng BM25 là không đủ đối với báo chí tiếng Việt, khẳng định vai trò tất yếu của truy xuất ngữ nghĩa dense vector (BGE-M3).
3. Cung cấp bài học thực nghiệm quý giá và giải pháp kỹ nghệ Prompting nhằm kiểm soát hiện tượng 'Supports bias' của các mô hình ngôn ngữ nhỏ trong bài toán kiểm chứng thông tin."
""",

    28: """[Thời lượng dự kiến: ~45 giây]
[Kết luận & Cảm ơn: Lời cảm ơn TS. Nguyễn Thanh Long và mở đầu phần Q&A]

LỜI THOẠI THUYẾT TRÌNH:
"Tóm lại, sau giai đoạn 1, nhóm đã hoàn thành 100% cơ sở dữ liệu và xây dựng thành công pipeline kiểm chứng toàn trình. Mặc dù số liệu vòng 1 (46.52%) chưa đạt kỳ vọng cuối cùng, nhóm đã định vị chính xác nguyên nhân gốc rễ và đang triển khai giải pháp Prompt v2 đúng lộ trình.

Thay mặt nhóm nghiên cứu, em xin trân trọng cảm ơn Thầy hướng dẫn TS. Nguyễn Thanh Long và các bạn đã chú ý lắng nghe. Nhóm rất mong nhận được những ý kiến đóng góp, nhận xét quý báu của Thầy để hoàn thiện đồ án tốt nhất. Xin mời Thầy và các bạn bước vào phần thảo luận Q&A!"
"""
}

prs = pptx.Presentation(PPTX_PATH)
print(f"Loaded presentation: {PPTX_PATH} ({len(prs.slides)} slides)")

count = 0
for idx, slide in enumerate(prs.slides):
    slide_num = idx + 1
    if slide_num in notes_dict:
        notes_slide = slide.notes_slide
        tf = notes_slide.notes_text_frame
        tf.text = notes_dict[slide_num].strip()
        count += 1
        print(f"Added notes to Slide {slide_num}")

prs.save(PPTX_PATH)
print(f"Successfully added notes to all {count} slides in {PPTX_PATH}!")
