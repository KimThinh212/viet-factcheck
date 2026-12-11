# Kế hoạch chuyển báo cáo cũ thành bản final

## Nguyên tắc biên tập

Đầu vào: `docs/TinGiaLLM_HoanChinh.docx`. Đầu ra đề xuất: `docs/TinGiaLLM_Final_V6.docx`, giữ nguyên bản cũ. Gói hiện tại là tài liệu chuẩn bị, **chưa tạo bản DOCX final**. Nếu Claude chỉ có chat không truy cập ổ đĩa, cần chuyển tệp theo hướng dẫn 04.

Đổi trọng tâm từ “SER + TVC + RAG đã thành công” sang **kiểm chứng thông tin tiếng Việt bằng QLoRA Qwen2.5-7B và lựa chọn bằng chứng phù hợp miền dữ liệu**. Vẫn có thể giữ tên đề tài học phần, nhưng giải thích rõ đây là fact verification với claim–evidence, không phải phát hiện mọi loại tin giả từ văn phong hay xác minh web thời gian thực.

Mỗi bảng cần ghi: nguồn tệp/công bố, tập dữ liệu, số mẫu, kiểu evidence, metric, model và phiên bản. Tách kết quả công bố của tác giả khác, thực nghiệm lịch sử của nhóm và thực nghiệm final. Không gộp độ chính xác nhãn với Strict FEVER. Không tự nâng dự kiến thành kết quả đã đạt.

Các chỉ số [n] dưới đây tham chiếu `old_report_extracted.txt` theo khối Word, không phải số trang.

## Các chỗ phải sửa trước khi nộp

| Vị trí cũ | Vấn đề | Hành động final |
|---|---|---|
| Lời cam đoan [39] | Nói đã chạy cả ReINTEL và Strict FEVER | Thu hẹp vào những thí nghiệm có bằng chứng; ReINTEL chỉ là khảo sát nếu không có output |
| Mục 1.3–1.5 [232–248] | “triệt để NEI”, Macro-F1 83,85%, latency <2s, corpus 18.828 | Viết lại theo v6 85,42/85,38; không giữ số corpus/latency nếu không có log và pipeline tương ứng |
| Bảng 2.1 [315] | Ghép acc 46,52%, F1 83,85% và strict +11,6 | Tách cột protocol; loại suy diễn vượt baseline không cùng metric |
| Chương 3 [327–337] | VFC chia 4.339/1.446/1.447 sai so với snapshot official hiện tại | Sửa official split thành 5.062/723/1.447; tách train v6 4.761 hàng, provenance chọn mẫu chưa đủ |
| Chương 3 [336,393,398] | Một số EDA chưa có phép tính tái lập | Phân bố 9 Author và context mean/median/max đã khớp; Topic cần mapping 52 giá trị thô về miền ngữ nghĩa; xem 01 |
| Chương 3 [382] | Nói >80% context VFC vượt 2.200 ký tự | Kết quả tái tính là 67,17%; không suy ra tỷ lệ token vượt 512 chỉ từ ký tự |
| Chương 3 [345] | Kho 18.828 tài liệu mô tả như đang hoạt động | Với v6 nói rõ context-conditioned sentence selection; chưa có index corpus local |
| Chương 4 [402–435] | RRF/FAISS/reranker/TVC/CoT được gán cho hệ thống final | Chuyển thành hướng nghiên cứu cũ hoặc lý thuyết; viết chương phương pháp đúng notebook v6 |
| Chương 5 [439–441] | Colab/Python3.10/Torch2.2/temp0.1/max_new_tokens | v6 chạy Kaggle, metadata T4, chưa khóa toàn bộ lib; quyết định nhãn không dùng sampling/generate |
| Bảng 5.2 [452] | Hits@5 92,40%, MRR 0,824 không có output mới tương ứng | Chỉ giữ nếu tìm được artifact lịch sử, không dùng để giải thích v6 |
| Bảng 5.3 [458] | Gọi 46,52% là Strict Acc | Đây là số lịch sử trong DOCX; chưa có dự đoán gốc để xác minh metric; không đổi nhãn metric tùy ý |
| Bảng 5.4 [462] | F1 83,85% trên 2.000 mẫu khác tập 3.538 | Thay bằng precision/recall/F1 v6 trên 3.538 mẫu đã tính lại |
| Bảng 5.5–5.6 [471,481] | 51,50/74,20/84,10 và latency chưa có artifacts tương ứng | Không coi là ablation xác minh; thay bằng bảng v2–v6 có nguồn, giải thích giới hạn so sánh |
| Ca ví dụ [485–493] | Confidence và lời giải thích được viết như model đã sinh | Dùng `demo_examples.json` có cả đúng/sai; lời bình của người viết phải ghi rõ là phân tích |
| Kết luận [505–506] | Thành tích, tốc độ và khả năng giải thích quá mạnh | Viết theo kết quả, đánh đổi giữa miền, ý nghĩa thống kê và giới hạn GPU |
| Hướng phát triển [516] | QLoRA được để ở tương lai | QLoRA đã thực hiện; chuyển tương lai sang holdout mới, calibration, giảm tài nguyên, retrieval và giải thích có đánh giá |

Không khẳng định các số cũ là giả; chỉ kết luận **chưa tìm thấy bằng chứng tương ứng trong các tệp đã kiểm tra**. Notebook cũ có mã tính metric nhưng không thay thế được output từng mẫu của các bảng đó.

## Lỗi tài liệu tham khảo đã xác định bằng nguồn gốc

- **ViFactCheck [10] và các chỗ liên quan:** mã đúng là [arXiv:2412.15308](https://arxiv.org/abs/2412.15308), tác giả được arXiv liệt kê là Tran Thai Hoa, Tran Quang Duy, Khanh Quoc Tran, Kiet Van Nguyen; accepted AAAI 2025. Không giữ “H. Le, T. Tran...” của bản cũ. Mã [2412.14856](https://arxiv.org/abs/2412.14856) trong bản cũ trỏ tới bài vật lý *Status of two-loop automation in OpenLoops*, hoàn toàn khác đề tài.
- **SemViQA [11]:** mã [2503.00955](https://arxiv.org/abs/2503.00955) đúng, nhưng tác giả bản cũ không khớp. Trang gốc liệt kê Dien X. Tran, Nam V. Nguyen, Thanh T. Tran, Anh T. Hoang, Tai V. Duong, Di T. Le, Phuc-Lu Le. Abstract xác nhận strict accuracy 78,97% ISE-DSC01 và 80,82% ViWikiFC. Không so trực tiếp với v6 label accuracy để tuyên bố vượt SOTA.
- Đây là kiểm tra định danh và một số thông tin abstract, chưa rà toàn bộ paper/bảng/18 tài liệu. Claude cần hoàn tất kiểm nguồn khi viết bản Word; không giữ tác giả, DOI hoặc số trang cũ chỉ vì đã có sẵn.

## Dàn bài final đề xuất

### Phần đầu

Giữ tên trường, học phần, người thực hiện và giảng viên theo bản gốc; xác nhận lại ngày nộp thay vì tự đổi thông tin cá nhân. Viết tóm tắt mới: mục tiêu, hai miền dữ liệu, QLoRA, evidence selection, 3.538 test, 85,42%/85,38%, giới hạn benchmark. Cập nhật mục lục, danh sách hình/bảng sau khi hoàn thiện nội dung.

### Chương 1 Mở đầu

Giữ bối cảnh fact verification và ý nghĩa tiếng Việt. Định nghĩa Supports/Refutes/NEI phụ thuộc bằng chứng. Đóng góp có căn cứ: pipeline dữ liệu và so sánh phiên bản, adapter QLoRA, lựa chọn k theo dev, phân tích theo miền/nhãn, mô-đun suy luận có thể dùng cho demo. Không gọi việc xây UI chưa thực hiện là đóng góp đã hoàn thành.

### Chương 2 Cơ sở lý thuyết và liên quan

Giữ BM25, dense retrieval, Qwen, LoRA/QLoRA, causal LM; bổ sung scoring token A/B/C, permutation training, log-softmax, confusion matrix và McNemar. RRF, reranker và TVC chỉ để khảo sát hoặc lịch sử nếu không nằm trong v6. RAG có thể dùng theo nghĩa tăng cường bằng evidence, nhưng không khẳng định v6 sinh rationale.

Tất cả tác giả/năm/tựa bài/số liệu baseline phải kiểm tra lại nguồn gốc. Đặc biệt không đồng nhất mô tả SemViQA ở [303] và [446] khi backbone/method khác nhau; không đồng nhất Sentence-BERT citation với bằng chứng cho model bge-reranker cụ thể. Không cần viết dài thêm nếu nguồn chưa xác minh. Nên hạn chế đối sánh số học với paper dùng protocol khác.

### Chương 3 Dữ liệu và giao thức

- Nêu schema Wiki (`claim`, `context`, `evidence`, `gold_label`) và VFC (`Statement`, `Context`, `Evidence`, `labels`). Map 0/1/2 đúng canonical labels.
- Phân biệt dataset đầy đủ, train v6 9.261, dev nội bộ 600 và test gộp 3.538.
- Nêu thứ tự test: Wiki trước 2.091, VFC sau 1.447. Không shuffle `.npy` độc lập nhãn.
- Giải thích wiki_gold/wiki_top1; VFC gold/retrieved; lưu nguồn và kiểu evidence từng hàng.
- Công bố kiểm tra exact-claim overlap=0 và shared context train/dev=499; không gọi group-independent split.
- Nêu test trước đã được dùng phân tích oracle để định hướng v6; đề xuất holdout mới để đánh giá xác nhận.

### Chương 4 Phương pháp final

Sơ đồ: claim + context đã biết → chọn evidence trong context (Wiki hybrid top1; VFC cache cũ) → tokenizer cắt evidence 600 token → prompt A/B/C → Qwen NF4 + LoRA v6 → một forward → log-softmax 3 token → nhãn và score. Khi demo evidence-in, bắt đầu ở bước claim + evidence và không nói đã chạy retrieval.

Đưa bảng tham số từ tài liệu 01. Mô tả label permutation chỉ ở train; fixed order chỉ ở inference. Mô tả loss masked prompt và token đáp án; không nhầm sequence classification head. Nêu artifact cuối là adapter, phụ thuộc base.

### Chương 5 Thực nghiệm và thảo luận

1. Cấu hình đã biết từ metadata/log và phần chưa biết.
2. Bảng v2–v6, tách hai miền và tổng.
3. Kết quả v6 chi tiết và confusion matrix.
4. Dev lựa chọn k; metric phủ gold phải ghi điều kiện lexical coverage >=0,8.
5. McNemar, báo cáo không có ý nghĩa thống kê giữa v6 và các đối chứng chính.
6. Ensemble3 và ensemble4 là nhánh riêng; ensemble4 bị loại. Số trong log chỉ để tham khảo có nguồn.
7. Oracle với gold là chẩn đoán, không thay kết quả triển khai.
8. Sáu case study đã có dự đoán thật (3 đúng/3 sai theo gold label); bổ sung lời phân tích thủ công, không giả CoT.
9. Sau khi có demo chạy thật: mô tả API, screenshots, thiết bị, độ trễ p50/p95 warm và cold start, peak VRAM. Hiện chưa có những số này.

Không tạo tên giải pháp v2/v3/v5 chi tiết nếu chưa đọc được notebook upstream. Không kết luận nhân quả từ một bảng phiên bản thay đổi đồng thời nhiều thành phần.

### Chương 6 Kết luận

Đoạn kết quả mẫu có thể dùng:

> Trên tập kiểm thử kết hợp gồm 3.538 mẫu, cấu hình QLoRA v6 đạt độ chính xác nhãn 85,42% và Macro-F1 85,38%. Độ chính xác trên ViWikiFC và ViFactCheck lần lượt là 83,69% và 87,91%. So với v5_noaug, v6 tăng nhẹ kết quả tổng hợp và cải thiện trên ViWikiFC, nhưng giảm trên ViFactCheck; kiểm định McNemar chưa cho thấy khác biệt có ý nghĩa thống kê ở mức 5%. Kết quả được đánh giá trong điều kiện bằng chứng của pipeline thí nghiệm, chưa đại diện cho kiểm chứng tin tức trên web mở. Việc phát triển phiên bản có tham khảo phân tích test và dev dùng chung nhiều ngữ cảnh với train là những giới hạn cần được xử lý bằng đánh giá trên tập độc lập trong nghiên cứu tiếp theo.

Đoạn demo chỉ ghi “đã triển khai” khi thực sự có ứng dụng và smoke test. Hiện trạng phù hợp là “đã chuẩn bị adapter, hợp đồng suy luận và bộ dữ liệu trình diễn; cần xác nhận trên GPU”.

## Danh mục hình và bảng có thể dùng

- Hai hình gốc `outputs/kaggle/tonghop/final/fig_accuracy.png`, `fig_per_label.png` (hình không có v4_wiki theo ORDER của notebook dù bảng có; chú thích rõ hoặc vẽ lại).
- Bảng v2–v6 từ JSON/CSV gốc; không nhập tay lại số nếu có thể đọc máy.
- Confusion matrix v6 từ audit_results; chú thích trục thật/dự đoán.
- Bảng cấu hình và nguồn dữ liệu; sơ đồ phương pháp v6; flow demo evidence-in.
- Bảng ví dụ đúng/sai từ demo_examples.

Khi xuất Word cần kiểm tra lại tất cả trang, công thức, tiếng Việt, heading/TOC, bảng không bị cắt, chú thích hình và đơn vị phần trăm. Không dùng hình ma trận cũ cho số mới.
