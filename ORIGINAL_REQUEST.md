# Original User Request

## 2026-09-24T06:46:00Z

Hợp nhất toàn diện kết quả phân tích dữ liệu chuyên sâu (EDA) từ notebook `EDA_ViWikiFC_ViFactCheck.ipynb` và các thí nghiệm, kết quả thực tế từ báo cáo tiến độ `BaoCaoTienDo_v2.docx` vào tài liệu báo cáo chính `TinGiaLLM.docx` để xuất ra file hoàn chỉnh `E:\VanDe_AI\docs\TinGiaLLM_HoanChinh.docx`, đảm bảo tính học thuật cao, đúng tiến độ và phương pháp nhóm sử dụng, đồng thời bảo toàn trọn vẹn các công bố liên quan đã khảo sát theo chuẩn format HUIT.

Working directory: `E:\VanDe_AI`
Integrity mode: development

## Reference Materials
- Target Main Report: `E:\VanDe_AI\docs\TinGiaLLM.docx`
- EDA Analysis Notebook: `E:\VanDe_AI\notebooks\EDA_ViWikiFC_ViFactCheck.ipynb`
- Group Progress Report: `E:\VanDe_AI\docs\BaoCaoTienDo_v2.docx`
- Primary Deliverable: `E:\VanDe_AI\docs\TinGiaLLM_HoanChinh.docx`

## Requirements

### R1. Phân tích định lượng chuyên sâu cho Chương 3 (Dữ liệu thực nghiệm & EDA)
- Tích hợp và luận giải học thuật toàn bộ phát hiện định lượng từ `EDA_ViWikiFC_ViFactCheck.ipynb`:
  - **Phân phối nhãn:** Tỷ lệ cân bằng 3 lớp (~34% Supports, 33% Refutes, 33% NEI) trên tổng 3.538 mẫu test gộp (ViWikiFC: 2.091 mẫu, ViFactCheck: 1.447 mẫu).
  - **Đặc trưng độ dài Context & Claim:** Đối chiếu sự chênh lệch lớn giữa ViWikiFC (trung bình 719 ký tự, median 636, 5.1 câu) và ViFactCheck (trung bình 3.164 ký tự, median 2.824, max 16.403 ký tự, 20.7 câu, max 102 câu). Luận giải chi tiết sự vượt ngưỡng context window của các mô hình encoder thông thường (BERT/PhoBERT ~256-512 token).
  - **Hiện tượng rò rỉ từ vựng (Word Overlap / Lexical Bias):** Đưa chỉ số trùng lặp Jaccard giữa claim và context theo nhãn (Supports đạt 0.944 ở ViFactCheck và 0.737 ở ViWikiFC; Refutes 0.891; NEI 0.819). Phân tích vì sao tin giả báo chí chia sẻ hầu hết từ vựng khiến bộ lọc lexical (BM25) dễ bị đánh lừa.
  - **Phân bố Topic và Nguồn báo chí:** Đưa số liệu phân bố chủ đề đa dạng (Giáo dục, Thời sự, Kinh tế, Xã hội,...) và top 9 tòa báo chính thống (Báo Chính phủ, Thanh niên, Dân trí, Tuổi trẻ, VnExpress,...), phân tích mối liên hệ giữa nguồn báo và độ lệch nhãn.
  - **Bảng đối chiếu tổng hợp:** Tích hợp bảng chỉ số thống kê đối sánh chi tiết giữa 2 tập dữ liệu.

### R2. Trình bày chính xác phương pháp đề xuất của nhóm ở Chương 4
- Cập nhật đúng kiến trúc và quy trình kỹ thuật nhóm đã triển khai:
  - Quy trình 2 bước lấy cảm hứng từ SemViQA (SER -> TVC) nhưng thay thế hoàn toàn bộ phân loại truyền thống bằng suy luận Chain-of-Thought (CoT) của mô hình ngôn ngữ lớn (Qwen2.5-3B-Instruct / Qwen2.5-7B).
  - Cơ chế Retrieval đa tầng: Kết hợp BM25 (lexical retrieval) làm baseline và BGE-M3 (dense multi-lingual semantic retrieval) làm thành phần chính, thực hiện truy xuất trực tiếp trên toàn bộ ngữ cảnh thô (raw context).
  - Thiết kế Prompt Engineering v2: Cấu trúc output JSON nghiêm ngặt để giải quyết lỗi định dạng cú pháp, bổ sung ràng buộc chống "Supports bias" (chỉ kết luận Supports khi xác thực chính xác từng chi tiết thực tế) và cơ chế few-shot counter-examples.

### R3. Tích hợp đầy đủ số liệu thực nghiệm và phân tích lỗi ở Chương 5
- Chuyển tải toàn bộ dữ liệu thực tế từ `BaoCaoTienDo_v2.docx`:
  - **Khảo sát điều tra ban đầu:** SemViQA đạt 82.31% strict accuracy trên ViWikiFC (in-domain) nhưng sụt giảm mạnh xuống 58.19% trên ViFactCheck (-24.12 điểm %) do domain gap và context dài; cải tiến BM25-prefilter chỉ tăng khiêm tốn +0.83%, chứng minh sự cần thiết của semantic retrieval (BGE-M3).
  - **Hiệu năng Retrieval (Bonus analysis):** Đo Recall@5 trên ViWikiFC đạt mức xuất sắc 99.7% – 100% cho cả BM25 và BGE-M3.
  - **Kết quả Full Pipeline thực tế:** Tổng 3.538 mẫu đạt 46.52% (ViWikiFC: 49.31%, ViFactCheck: 42.50%).
  - **Phân tích lỗi hệ thống (Error Analysis):** Phân tích chi tiết 6.5% mẫu lỗi format và hiện tượng "Supports bias" của small LLM (dễ bị thiên vị đồng thuận khi chủ đề tương đồng dù chi tiết sai lệch).
  - **Kế hoạch hoàn thiện:** Lộ trình tinh chỉnh prompt v2 và đối chuẩn với mốc cận trên (Gemma fine-tuned Macro F1 89.90% / 85.94%).

### R4. Bảo toàn nghiên cứu công bố và tuân thủ định dạng HUIT
- Giữ nguyên 100% phần khảo sát 7 baseline đã công bố, Bảng tổng hợp công bố (Bảng 2.1), phân định bài toán Fake News vs Fact Verification (Bảng 1.1) và 18 tài liệu tham khảo chuẩn IEEE.
- Quy chuẩn văn bản chuẩn mực: Font Times New Roman 13pt, dãn dòng 1.3 lines, lề trái 3.0 cm, lề phải/trên/dưới 2.0 cm. Khung viền chỉ áp dụng ở 2 trang bìa đầu; toàn bộ công thức toán học hiển thị chuẩn Word Equation OMML (`<m:oMath>`); mục lục chính, bảng biểu và hình ảnh có liên kết điều hướng tương tác (clickable).

## Verification Resources & Protocol
- Sử dụng tập lệnh Python kiểm thử tự động cấu trúc file Word xuất ra:
  - Kiểm tra dung lượng file > 500 KB và mở hợp lệ bằng thư viện `python-docx`.
  - Kiểm tra sự hiện diện của đầy đủ các chương (Chương 1 đến Chương 6, Tài liệu tham khảo).
  - Xác thực số lượng công thức OMML (`<m:oMath>`) >= 50.
  - Kiểm tra 65+ bookmarks và hyperlinks trong mục lục tương tác.
  - Kiểm tra Section 0 có thuộc tính `pgBorders`, Section 1 và Section 2 không có `pgBorders`.
  - Đối chiếu sự hiện diện của các số liệu đặc trưng: 3.538 mẫu, 82.31%, 58.19%, 46.52%, word overlap 0.944 vs 0.737, v.v.

## Acceptance Criteria

### A1. Tính chuẩn xác và toàn diện của nội dung
- [ ] Chương 3 tích hợp đầy đủ số liệu thống kê EDA: phân phối 3 nhãn cân bằng, đối chiếu độ dài câu/ký tự, phân tích word overlap, bảng đối chiếu định lượng 2 tập dữ liệu.
- [ ] Chương 4 mô tả đúng pipeline thực tế của nhóm: Hybrid Retrieval (BM25 + BGE-M3), Qwen2.5 CoT reasoning, Prompt v2 chống Supports bias.
- [ ] Chương 5 thể hiện đầy đủ kết quả thực nghiệm từ báo cáo tiến độ: SemViQA 82.31% vs 58.19%, BM25-prefilter +0.83%, Recall@5 ~99.7%, Pipeline 46.52%, phân tích lỗi 6.5% format và Supports bias.
- [ ] Toàn bộ 7 baseline đã công bố và 18 tài liệu tham khảo IEEE từ file chính được bảo lưu nguyên vẹn.

### A2. Tính hoàn thiện của tài liệu Word xuất ra
- [ ] File `E:\VanDe_AI\docs\TinGiaLLM_HoanChinh.docx` được tạo thành công, bố cục nhất quán, không lỗi font, không vỡ layout.
- [ ] Tất cả công thức toán học đều ở dạng Word Equation (OMML).
- [ ] Mục lục chính, Danh mục bảng và Danh mục hình ảnh hoạt động tương tác chuẩn xác (click/Ctrl+click di chuyển đúng vị trí).
- [ ] Trang bìa chính và bìa phụ có khung viền hoa văn chuẩn; các trang nội dung không có khung viền.
