# Kết quả final và nguồn kiểm chứng

## Phạm vi và mức độ tin cậy

Đã đọc nội dung báo cáo `docs/TinGiaLLM_HoanChinh.docx` (490 khối văn bản/bảng), mã pipeline cũ, README và src, toàn bộ JSON/CSV/log đầu ra mới, cấu hình adapter/tokenizer và notebook Kaggle v6-final/tonghop. Trích xuất Word dùng chỉ số khối OOXML trong `old_report_extracted.txt`; chỉ số này không phải số trang. Công thức/ảnh nhúng không được kiểm định thị giác trong lần đọc nội dung này. Không sửa DOCX.

Ngày tải outputs gốc: 20/11/2026; ngày kiểm tra và lấy notebook nguồn: 26/11/2026. Log output phản ánh lần chạy đã lưu, không phải lần huấn luyện mới trên laptop. Mã notebook được pull ở thời điểm kiểm tra; không có chứng cứ khóa version ID nguồn tương ứng tuyệt đối với lần chạy cũ. Nội dung prompt, tham số và các số đếm đã đối chiếu với log. SHA-256 tệp nằm trong `evidence/source_manifest.json`.

Mức A: đã tính lại từ dự đoán + nhãn. Mức B: log hoặc bảng của Kaggle xác nhận nhưng thiếu dự đoán/mô hình gốc để chạy lại. Mức C: chỉ có mô tả cũ, cần chứng minh thêm. Không trộn ba mức này.

## Kết quả v6 đã tính lại mức A

Nhãn theo thứ tự `Supports`, `Refutes`, `Not_Enough_Information`.

| Tập | N | Đúng | Accuracy | Macro-F1 |
|---|---:|---:|---:|---:|
| Test gộp | 3.538 | 3.022 | 85,415489% | 85,381362% |
| ViWikiFC test | 2.091 | 1.750 | 83,692013% | 83,668603% |
| ViFactCheck test | 1.447 | 1.272 | 87,906012% | 87,876401% |
| Dev nội bộ | 600 | 518 | 86,333333% | 86,329011% |

Nguồn: `qlora_v6_test_1fwd.npy`, `dev_v6_1fwd.npy`, nhãn dev trong prepared JSON, `data/raw/test.csv` và snapshot ViFactCheck test đã tải từ Hugging Face vào `evidence/test-00000-of-00001.parquet`. Đã khớp toàn bộ confusion matrix với `final_results.json`. Tải snapshot hiện tại giúp tái tính; không chứng minh hash dataset ở thời điểm train là giống hệt vì notebook không khóa revision.

| Nhãn thật | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| Supports | 83,55% | 88,98% | 86,18% | 1.216 |
| Refutes | 88,38% | 84,84% | 86,57% | 1.174 |
| Not_Enough_Information | 84,59% | 82,23% | 83,39% | 1.148 |

`per_label_recall.csv` là **Recall**, không phải F1. Macro-F1 là trung bình F1 của ba lớp, không phải F1 tính từ precision/recall trung bình.

Ma trận nhầm lẫn, hàng là nhãn thật, cột là dự đoán theo thứ tự trên:

```text
1082   51   83
  89  996   89
 124   80  944
```

Có 516 lỗi; 124 mẫu NEI bị dự đoán Supports, 80 mẫu NEI bị dự đoán Refutes. Không thể viết “đã giải quyết triệt để NEI”.

## So sánh phiên bản

| Phiên bản | Wiki acc | VFC acc | Tổng acc | Macro-F1 | Dev acc |
|---|---:|---:|---:|---:|---:|
| v2 | 78,81 | 81,62 | 79,96 | 80,04 | 82,00 |
| v3 | 82,07 | 87,84 | 84,43 | 84,36 | 85,83 |
| v4_wiki | 80,30 | 72,36 | 77,05 | 77,21 | 77,50 |
| v5_noaug | 81,92 | 89,56 | 85,05 | 84,95 | 86,00 |
| v5_aug | 80,97 | 89,22 | 84,34 | 84,31 | 84,50 |
| v6 | 83,69 | 87,91 | 85,42 | 85,38 | 86,33 |

Đơn vị %. Nguồn `outputs/kaggle/tonghop/final/final_results.json`. Accuracy và Macro-F1 của mọi hàng đã kiểm lại từ confusion matrix; chỉ v6 có dự đoán từng mẫu local để tái kiểm đầy đủ. Không suy ra chi tiết train của v2/v3/v4/v5 chỉ từ tên. Nguồn upstream `v3-ca`, `v4v5c`, `v5-aug` trả 403 khi thử truy cập ngày 26/11; không tiếp tục suy đoán.

v6 hơn v5_noaug khoảng **0,37 điểm phần trăm** tổng acc, tăng Wiki khoảng 1,77 điểm nhưng giảm VFC khoảng 1,66 điểm theo số đã làm tròn (log dùng baseline 0,8956 nên ghi -1,65). Nên dùng “tăng Wiki, đánh đổi một phần VFC”. v6 là model đơn tốt nhất **trong các hàng có trong bộ tổng hợp**, không chứng minh SOTA.

McNemar exact hai phía trong notebook: v6/v3 p=0,09739; v6/v5_noaug p=0,54604; v6/v5_aug p=0,07156. Cả ba đều >0,05; chưa đủ bằng chứng khác biệt ở mức 5%. Không diễn giải thành “hai mô hình giống nhau”. P được làm tròn 5 chữ số trong JSON; giá trị 0,0 chỉ là làm tròn, không phải xác suất chính xác bằng 0. Đây là so sánh nhiều cặp không có hiệu chỉnh multiplicity trong notebook.

`tonghop` ghi bỏ qua zero-shot và v4_vfc vì thiếu tệp. Các số 55,91 và 76,94 trong biến REPORT là mốc hard-code đối chiếu, không được tính trong lần tổng hợp này; không đưa vào bảng chính như kết quả đã xác minh.

## Ensemble phải trình bày riêng

- Ensemble3 = v3 + v5_noaug + v5_aug: log acc test 85,87%, Macro-F1 85,82%, Wiki 82,88%, VFC 90,19%, dev 86,67%. Vượt model đơn tốt nhất trong nhóm thành viên trên dev (86,00%). Bootstrap accuracy CI95% [84,68; 86,94], 2.000 bootstrap, seed 0. Đây là mức B, chưa có đủ `.npy`/adapter local để tái tạo.
- Ensemble4 thêm v6: test 86,57%, Macro-F1 86,53%, dev 86,17% < 86,33% v6. **Bị loại theo quy tắc dev**. Chỉ nêu thăm dò, không chọn hậu nghiệm vì test cao hơn. Notebook v6 không tính test ensemble khi bị loại; notebook tonghop vẫn tính để tổng hợp.
- Ensemble trung bình các mảng score/log-score rồi argmax, không phải bỏ phiếu nhãn. Với đầu vào là log-probabilities, đây là trung bình log-score, không được tự thay bằng trung bình probability.
- `final_results.json` không lưu ensemble; các số ensemble nằm trong `tonghop.log` và `tonghop_stdout.txt`.
- Không tuyên bố v6 là lựa chọn tốt nhất của mọi cấu hình: ensemble3 có dev cao hơn, nhưng v6 là lựa chọn demo mô hình đơn đã có artifact. Nếu muốn kết luận thống kê v6 so ensemble3 cần dự đoán gốc để kiểm định cặp.

## Phương pháp v6 thực sự thực hiện

Nguồn: `source_notebooks/v6-final.ipynb`, code cell 3–10 và log.

1. Base `Qwen/Qwen2.5-7B-Instruct`, causal LM, LoRA rank 16, alpha 32, dropout 0,05, bias none. Target q/k/v/o/gate/up/down projections. Có 392 tensor LoRA, 40.370.176 tham số, 161.533.192 bytes (~154 MiB) cho final adapter. LoRA lưu F32 theo header; lượng tử NF4 áp dụng base khi load, không có nghĩa file adapter là model đầy đủ 4 bit.
2. Base load NF4 4 bit, double quant, compute float16, device GPU 0. Train 1 epoch, LR 2e-4, BS=1, gradient accumulation=16, 579 steps, cosine schedule, warmup 28 steps, paged_adamw_8bit, gradient checkpointing, seed 42. RNG chọn evidence dùng seed 48. Không có freeze môi trường; chỉ PEFT 0.20.0 được ghi trong model card/config.
3. Train 9.261 hàng: 4.500 Wiki và 4.761 VFC. Nhãn lần lượt Supports=3.151, Refutes=3.058, NEI=3.052. Dev 600: mỗi nguồn 300, mỗi nhãn tổng 200. Không nhầm 600 này với toàn bộ official dev của hai dataset.
4. Wiki train chọn gold với xác suất 60%, còn lại chọn top1 **nếu** phủ gold, không phủ thì quay về gold. Thực tế 2.888 wiki_gold (64,18%) + 1.612 wiki_top1 (35,82%), không phải đúng tỷ lệ 60/40. VFC giữ evidence cũ: 3.383 retrieved + 1.378 gold. Như vậy ablation không chỉ là thay model; evidence cũng thay.
5. Wiki retrieval chỉ xếp hạng câu **trong context đã biết của mẫu**: regex tách câu `(?<=[.!?])\s+`, PyVi + BM25Okapi, BGE-M3 dense, min-max mỗi nhánh và `0.5*BM25_norm + 0.5*dense_norm`. Nếu nhiều top-k thì nối theo thứ tự xuất hiện gốc. Không có RRF, FAISS toàn corpus hay reranker trong hàm `ranked` v6.
6. ViFactCheck test lấy evidence cache upstream `test_evidence.json` (phần sau 2.091 hàng Wiki). Cache này **không có trong bundle**, không biết đầy đủ retriever cũ từ hai notebook đã có. Không được lấy gold Evidence từ parquet thay vào rồi gọi đó là tái tạo benchmark v6.
7. Wiki dev thử default/top1/top2/top3: acc 83,00/86,00/83,67/82,33%; chọn k=1 theo dev. VFC dev 86,67%. Đây là k bằng chứng, không phải số lượt suy luận.
8. Prompt huấn luyện hoán vị thứ tự nhãn A/B/C; loss chỉ trên token chữ cái đáp án và `<|im_end|>`, mask prompt=-100. Suy luận dùng thứ tự cố định A/B/C và **một forward**, không TTA, không `generate` CoT, không TVC hai bước.
9. Cắt evidence 600 token bằng tokenizer, decode rồi đặt trong một user message; apply_chat_template với add_generation_prompt=True, tokenize lại không thêm special tokens. Lấy logits của A/B/C tại vị trí cuối; log-softmax chỉ trên 3 token. Token ID đã xác minh local A=32, B=33, C=34.

## Thống kê cũ đã kiểm lại và điểm cần sửa

Phân bố nhãn Wiki raw local khớp báo cáo: train 16.738 (5.594 Supports/5.573 Refutes/5.571 NEI), dev 2.090 (666/694/730), test 2.091 (708/706/677). VFC official split theo [Dataset Viewer size API](https://datasets-server.huggingface.co/size?dataset=tranthaihoa/vifactcheck) tại lần kiểm tra là **train 5.062, dev 723, test 1.447**, tổng 7.232; bản cũ 4.339/1.446/1.447 cần sửa. Snapshot response ở `evidence/vifactcheck_split_sizes.json`. Không đồng nhất train v6 4.761 với toàn official train; chưa có script upstream chọn mẫu để giải thích chính xác mẫu nào bị loại.

Chín nguồn `Author` trên VFC test khớp số trong báo cáo: Chính Phủ 234; Thanh Niên 189; Dân Trí 176; Tin Tức 165; Báo Pháp Luật HCM 156; Tuổi Trẻ 153; Người lao động 153; VnExpress 112; Tiền Phong 109. Có thể giữ các số này và dẫn snapshot. Đây là số **bản ghi claim**, không mặc nhiên là 1.447 bài báo/URL khác nhau. Không mô tả nguồn tin là “tin cậy tuyệt đối”.

VFC context: trung bình 3.164,4775 ký tự, median 2.824, max 16.403, khớp các mốc tương ứng trong báo cáo. Nhưng chỉ **67,17%** context vượt 2.200 ký tự, không phải “hơn 80%” ở [382]. Độ dài ký tự không thay phép đếm token theo tokenizer. Tệp test có **52 giá trị Topic thô** do hoa/thường/biến thể; dataset card mô tả 12 miền ngữ nghĩa. Muốn bảng 12 miền cần mapping có giải thích, không lấy value_counts thô rồi khẳng định 12 hoặc chép số nhóm từ DOCX. Các phân bố và mô tả số học ở `audit_results.json.eda_rechecked`.

## Các giới hạn cần công bố

- Đã kiểm tra trùng claim nguyên văn (strip): train–dev, train–test, dev–test đều 0 trên dữ liệu đã có. Tuy nhiên có **499 ctx_id dùng chung train/dev**: Wiki 250 context (295/300 hàng dev), VFC 249 context (298/300 hàng dev). Không phải group split độc lập theo tài liệu. Điều này không tự chứng minh rò rỉ nhãn, nhưng không được viết “không giao thoa ngữ cảnh”. Chưa kiểm tra near-duplicate ngữ nghĩa và chưa xác minh nguồn official split của toàn bộ 4.761 hàng VFC train; phải lấy upstream để kết luận sâu hơn.
- Phần mở đầu notebook v6 dùng quan sát oracle **test** của v5_noaug để quyết định sửa evidence. Dù chọn k của v6 bằng dev, thiết kế phiên bản đã chịu ảnh hưởng từ phân tích test trước đó. Trình bày là phát triển lặp trên benchmark; không khẳng định test hoàn toàn chưa từng được nhìn. Cần holdout mới/group split nếu muốn kết luận tổng quát mạnh.
- Chỉ số “Recall@k phủ gold” thực tế là điều kiện lexical coverage: tập từ regex `\w+`, lowercase, |gold ∩ evidence|/|gold| >=0,8. Wiki test top1=1.840/2.091≈88,00%; top2=2.020≈96,60%; top3=2.055≈98,28%. Không phải exact evidence match, không phải Strict FEVER, không phải truy hồi toàn web.
- Oracle Wiki v6 với gold 1 câu 87,76% nằm trong log, không có tệp dự đoán oracle để tái tính. Đây là mức B, không phải demo thực tế.
- Log test 3.538 mẫu mất khoảng 1.452 giây (~0,41 giây/mẫu throughput trung bình), đã có evidence, batching; **không phải** latency API từng request hoặc toàn pipeline. Tổng notebook ~5,9 giờ, không dùng làm thời gian train thuần.
- Adapter không học sinh giải thích. Score A/B/C chưa calibration; không diễn giải 0,95 thành “95% sự thật”. Kết luận phụ thuộc evidence đầu vào; NEI là thiếu bằng chứng, không phải tin giả.
- Base Qwen revision không được khóa; chưa có GPU smoke test ở máy này. Hash final_adapter trùng checkpoint-579; checkpoint-550 khác, nên dùng final_adapter.

## Nguồn kỹ thuật để triển khai

- [Model card Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct): base causal LM và cách load.
- [PEFT PeftModel](https://huggingface.co/docs/peft/main/en/package_reference/peft_model): nạp adapter lên base.
- [Transformers bitsandbytes](https://huggingface.co/docs/transformers/main/quantization/bitsandbytes): cấu hình NF4 và yêu cầu backend.
- [ViFactCheck dataset](https://huggingface.co/datasets/tranthaihoa/vifactcheck): nhãn test dùng kiểm lại; snapshot đi cùng bundle và có SHA-256.

Các trang main có thể thay đổi. Requirements là ứng viên triển khai được ghi rõ trạng thái, không thay thế bằng chứng môi trường Kaggle.
