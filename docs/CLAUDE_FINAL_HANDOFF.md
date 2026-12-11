# Hồ sơ bàn giao báo cáo final và demo v6 cho Claude

> **Cập nhật sau bước chuẩn bị:** giao diện test và API local đã được triển khai. Chạy `python -m demo.run --open` hoặc nhấp đúp `RUN_DEMO.cmd`; đọc `demo/README.md` và `docs/claude_final/05_DEMO_TEST_DA_TRIEN_KHAI.md`. Các đoạn bên dưới ghi “chưa có app/API” mô tả thời điểm bàn giao trước đó. GPU inference thật và DOCX final vẫn chưa được kiểm thử/hoàn thiện.

Bản gộp ngày 26/11/2026. Chỉ cần đưa tệp này cho Claude để đọc đầy đủ hướng dẫn; chạy mã vẫn cần các artifact được liệt kê bên dưới. Các bản chuyên đề nằm trong `docs/claude_final/`.


---

<!-- Source: 00_BAT_DAU_VA_PROMPT_CLAUDE.md -->

# Bàn giao final cho Claude

Ngày đối chiếu: 26/11/2026. Workspace: `E:\VanDe_AI`.

## Kết luận để bắt đầu

**Có thể xây dựng demo từ adapter v6**, với đầu vào tối thiểu là claim và evidence. Adapter đã có cấu hình, trọng số và tokenizer; chưa có mô hình gốc Qwen2.5-7B trong bộ tải Kaggle. Máy hiện tại có Intel Iris Xe, RAM khoảng 16 GB, PyTorch CPU, không có CUDA được phát hiện. Vì vậy hãy làm giao diện/API trên máy này và chạy suy luận thật trên máy GPU NVIDIA đã kiểm thử. Chế độ xem lại kết quả có thể chạy ngay bằng dữ liệu đã lưu, nhưng phải ghi rõ `replay`.

Kết quả chính của **mô hình đơn v6**: Accuracy **85,42%**, Macro-F1 **85,38%**, đúng **3.022/3.538** mẫu. Đây là độ chính xác nhãn với cách chuẩn bị evidence của notebook, **không phải Strict FEVER Score**, cũng không phải độ chính xác khi tự tìm tin tức trên Internet.

Không dùng báo cáo cũ làm nguồn chân lý cho kiến trúc final. Báo cáo có các phần không nhất quán và nhiều số liệu chưa có đầu ra thực nghiệm kèm theo. Bản DOCX gốc được giữ nguyên.

## Thứ tự đọc

1. `01_KET_QUA_VA_BANG_CHUNG.md`: kết quả, thuật toán thực tế, giới hạn kiểm chứng.
2. `02_KE_HOACH_SUA_BAO_CAO.md`: sửa báo cáo cũ theo chương và đoạn cụ thể.
3. `03_DAC_TA_DEMO_VA_TRIEN_KHAI.md`: phạm vi MVP, API, triển khai và nghiệm thu.
4. `04_KIEM_THU_VA_TEP_BAN_GIAO.md`: những gì đã kiểm tra, tệp cần chuyển, các bước còn thiếu.
5. `evidence/audit_results.json`, `evidence/demo_examples.json`, mã `demo/inference_reference.py`.

## Prompt để dán vào Claude Code

```text
Bạn tiếp tục dự án tại E:\VanDe_AI. Đọc docs/claude_final/00_BAT_DAU_VA_PROMPT_CLAUDE.md
và toàn bộ 01..04 trước khi sửa mã hoặc viết báo cáo.

Mục tiêu: chuẩn bị bản báo cáo final đúng thực nghiệm và xây dựng phần chức năng demo
kiểm chứng claim tiếng Việt theo evidence, dùng adapter QLoRA v6. Giao diện đẹp sẽ được
người dùng thiết kế sau; trước tiên hoàn thiện backend, hợp đồng API, kiểm thử và hướng dẫn chạy.

Nguồn chân lý: outputs/kaggle/tonghop/final/final_results.json, các .npy v6,
docs/claude_final/evidence/audit_results.json và hai notebook nguồn đã tải.
DOCX docs/TinGiaLLM_HoanChinh.docx chỉ là báo cáo cũ cần chỉnh; không kế thừa máy móc
số liệu hoặc tuyên bố thành công của bản này. Không ghi đè DOCX gốc.

Mặc định dùng v6 single model: Qwen/Qwen2.5-7B-Instruct +
models/checkpoints/v6-final/final_adapter. AutoModelForCausalLM + PeftModel,
NF4 double quant, float16 compute; một forward, A=Supports B=Refutes C=NEI.
Dùng đúng prompt và cắt evidence 600 token như demo/inference_reference.py.
Không dùng src/infer.py (sequence classifier), không generate tự do để gán nhãn,
không chuyển sang Qwen3/model 3B/GGUF rồi giữ nguyên con số benchmark.

Máy này chưa chạy được đường CUDA. Xây backend với backend interface và chế độ
replay hoạt động từ các ví dụ đã lưu, gắn nhãn rõ. Live phải trả lỗi 503 nếu thiếu GPU/model,
không fallback thành dự đoán giả. Không gửi claim tùy ý vào replay để tra kết quả gần giống.
Đường GPU có mã tham chiếu, nhưng chưa smoke-test; đừng tuyên bố đã chạy thật nếu chưa đo.

Đầu vào MVP là claim + evidence. Truy xuất từ context là giai đoạn sau và phải ghi cấu hình;
85,42% không bảo đảm cho evidence tùy ý hay retriever mới. Không có test_evidence.json của
ViFactCheck trong bundle; gọi Kaggle upstream đã trả 403. Điều này không cản MVP evidence-in,
nhưng cản tái tạo inference toàn bộ test ViFactCheck.

Làm: API theo 03, test contract và lỗi, chế độ replay, loader GPU một lần với concurrency 1,
README chạy local/GPU, ghi phiên bản thực tế sau smoke test. Giao diện chức năng tối thiểu
nếu cần, không tự thiết kế giao diện cuối cùng. Sau đó cập nhật báo cáo theo 02 ra tệp mới,
phân biệt kết quả đã xác minh và phần chưa kiểm chứng. Tôn trọng dữ liệu và thay đổi có sẵn.

Không gọi 86,57% ensemble4 là thành tích của v6: ensemble4 thất bại quy tắc dev.
Ensemble3 85,87% là nhánh khác chưa có đủ adapter để triển khai local.
Không gọi 85,42% là Strict FEVER; không khẳng định v6 tốt hơn v5 có ý nghĩa thống kê
(p=0,54604). Nêu rõ dev dùng chung ngữ cảnh train và thiết kế v6 đã tham khảo oracle
test của phiên bản trước. Không bịa loss cuối, p-value chính xác bằng 0, độ trễ hoặc giải thích.

Đầu ra cần: mã chạy được trong chế độ được ghi rõ, requirements tách CPU/API và GPU,
test report trung thực, hướng dẫn triển khai, báo cáo final có nguồn cho mỗi bảng số liệu.
Tiếp tục những việc độc lập nếu chưa có GPU; ghi rành mạch việc cần kiểm tra trên GPU.
```

## Quyết định đã chốt để tránh hỏi lại

- Backend đề xuất FastAPI, Python; frontend tách riêng, chưa chốt thiết kế mỹ thuật.
- Mô hình demo ưu tiên v6 đơn vì đã có adapter và chi phí vận hành thấp hơn nhiều adapter.
- Không huấn luyện lại trong phạm vi xây MVP; không triển khai dịch vụ trả phí hoặc public khi chưa có yêu cầu.
- Không cam kết Claude hoàn thành hoàn hảo trong một lượt: bộ này giảm suy đoán, nhưng GPU smoke test và bằng chứng upstream còn thiếu vẫn là điều kiện thực tế.


---

<!-- Source: 01_KET_QUA_VA_BANG_CHUNG.md -->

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


---

<!-- Source: 02_KE_HOACH_SUA_BAO_CAO.md -->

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


---

<!-- Source: 03_DAC_TA_DEMO_VA_TRIEN_KHAI.md -->

# Đặc tả demo và điều kiện triển khai

## Có làm demo được không

**Được về artifact và thuật toán**, chưa xác nhận chạy live trên máy hiện tại. Final adapter có 392 tensor, 40.370.176 tham số, kích thước 161.533.192 bytes; hash trùng checkpoint-579. Tokenizer và template có đủ, A/B/C là các token đơn 32/33/34. Prompt tham chiếu đã đối chiếu với hàm gốc trên 6 ví dụ.

Máy kiểm tra: Windows 11, Python 3.12.10, RAM 16.890.978.304 bytes (~15,73 GiB), Intel Iris Xe; PyTorch 2.9.1 CPU, `cuda_available=False`. Không kết luận bitsandbytes nói chung không hỗ trợ Intel; kết luận đường CUDA NF4 đã dùng trong notebook **không chạy trên cấu hình đang được kiểm tra**. Không tải base nhiều GB chỉ để thử trên máy này.

Lựa chọn triển khai mặc định: backend GPU NVIDIA trên máy riêng/remote và frontend/API điều phối local. T4 16 GB là cấu hình mục tiêu hợp lý theo metadata notebook, không bảo đảm VRAM/latency cho mọi input; phải đo. Log load base ~5,56 GB là allocated memory tại một thời điểm, không phải peak toàn pipeline. BGE-M3 nếu thêm retrieval cũng tốn bộ nhớ.

Nếu cần chạy hoàn toàn CPU: có thể nghiên cứu merge adapter rồi chuyển GGUF/quantize, nhưng đây là **nhánh khác**, cần quy trình chuyển đổi và benchmark lại. Không tự đổi sang model base nhỏ hoặc gọi API Qwen chung vì như vậy không dùng fine-tune v6.

## Phạm vi MVP ưu tiên

Người dùng nhập **claim + evidence**. Backend trả nhãn, ba score, evidence thực tế sau cắt token, model ID, mode và thời gian đo. Kèm màn hình kết quả thí nghiệm và sáu ví dụ replay. Đây là “kiểm chứng theo bằng chứng được cung cấp”. Giao diện chưa thiết kế cuối cùng, dùng API contract ổn định để thay UI sau.

Không cần login/database/vector DB/crawl web trong MVP. Không trả lịch sử nhạy cảm ra log mặc định; nếu lưu lịch sử thì do người dùng chủ động bật. Dữ liệu đánh giá có gold chỉ dùng hiển thị đối chiếu/replay, không đưa gold_label vào suy luận.

Chức năng `claim + context` để hệ thống tự chọn câu là giai đoạn tiếp theo. Wiki có thể port đúng ranked() của notebook (BM25+PyVi+BGE-M3, weight 0,5/0,5, top1). Không dùng module BM25 cũ rồi coi là retriever v6. Với bài báo tùy ý chưa biết domain, không có căn cứ áp dụng một câu cho mọi trường hợp hoặc cam kết benchmark 85,42%.

## Ba chế độ phải phân biệt

1. **Replay**: đọc bằng ID trong `docs/claude_final/evidence/demo_examples.json`. Hiển thị “Kết quả đã lưu từ thí nghiệm Kaggle”. Chỉ hỗ trợ các ví dụ đã có; không nhận claim tùy ý rồi trả kết quả cache gần giống. Chạy trên laptop không cần model.
2. **Live evidence-in**: base + adapter nạp một lần trên CUDA; suy luận thực sự cho input mới. Thiếu model/GPU thì 503, không ngầm chuyển sang replay. Sử dụng `demo/inference_reference.py` làm hợp đồng kỹ thuật.
3. **Live context retrieval**: giai đoạn sau có cấu hình riêng, phải trả sentence/source và đánh dấu retriever_version. Chưa có baseline latency/accuracy cho chế độ này trong app.

Replay chỉ là phương án trình bày dự phòng, không thay thế demo tương tác tùy ý. Nếu buổi bảo vệ yêu cầu nhập câu mới, bắt buộc chuẩn bị GPU trước.

## Kiến trúc backend đề xuất cho Claude

```text
demo/
  api.py                 # Claude tạo FastAPI app
  schemas.py             # request/response và enum labels
  backends.py            # ReplayBackend, GPUBackend hoặc RemoteGPUBackend
  inference_reference.py # đã có, prompt/scoring theo notebook
  check_environment.py   # đã có, không tải model
  test_reference.py      # đã có unit tests CPU
  requirements.txt       # API dependencies
  requirements-gpu.txt   # inference dependencies ứng viên
  requirements-audit.txt # tái tính artifact
  .env.example           # cấu hình đề xuất, chưa được tự load bởi reference CLI
  sample_request.json    # input thực từ bộ test, để smoke test
frontend/                # tạo khi triển khai, thiết kế mỹ thuật sau
```

Không sửa `src/infer.py` để trỏ bừa vào adapter: mã cũ dùng `AutoModelForSequenceClassification`, khác task và format input. Không `torch.load` các optimizer/training_args để inference. Không cần checkpoint-550, optimizer.pt hoặc trainer state khi deploy.

## Hợp đồng API để UI không phụ thuộc cách nạp model

### GET /api/health

Trả HTTP 200 khi API sống với `status`, `mode`, `model_loaded`, `cuda_available`, `model_id`. `model_loaded=false` không được trình bày như live đã sẵn sàng. Không nạp model ở mỗi request health.

### POST /api/verify

Input chỉ dùng live evidence-in:

```json
{"claim":"Phát biểu cần kiểm chứng","evidence":"Văn bản bằng chứng"}
```

Yêu cầu: trim để kiểm tra rỗng nhưng không tự viết lại nội dung trước prompt; claim tối đa 4.000 ký tự, evidence tối đa 60.000 ký tự (giới hạn app mới, không phải tham số train). Từ chối kiểu không phải string, field thừa như `gold_label`, dữ liệu quá dài. Không bịa nhãn NEI khi input trống: đó là lỗi 422.

Output thành công, ví dụ schema **minh họa**, không phải kết quả chạy thật:

```json
{
  "request_id": "uuid",
  "mode": "live",
  "model_id": "qwen2.5-7b-v6-final",
  "prediction": "Supports",
  "label_scores": {"Supports": 0.7, "Refutes": 0.2, "Not_Enough_Information": 0.1},
  "score_type": "softmax_over_A_B_C_uncalibrated",
  "evidence_used": "Nội dung thực sự đi vào prompt",
  "evidence_truncated": false,
  "retrieval_applied": false,
  "explanation": null,
  "latency_ms": 0
}
```

`latency_ms` phải đo thật khi triển khai, không dùng giá trị minh họa 0. Có thể tách model_ms/request_ms để phân biệt chờ queue/network. UI dịch nhãn thành “Ủng hộ”, “Bác bỏ”, “Chưa đủ thông tin”, nhưng giữ canonical label trong API. Score là độ ưu tiên tương đối giữa ba đáp án, chưa hiệu chỉnh; không gọi là xác suất tin đúng tuyệt đối.

### GET /api/examples và GET /api/examples/{id}

Trả ví dụ replay đã lưu, có gold_label, predicted label, đúng/sai và nguồn. Nếu sửa nội dung ví dụ để chạy live phải gọi /verify, bỏ kết quả cũ khỏi màn hình trong khi chờ.

### GET /api/metrics

Đọc `audit_results.json` và `final_results.json` theo schema công khai; whitelist nội dung, không endpoint tùy ý đọc filesystem. Hiển thị v6=85,42% là single-model; ensemble3/4 nếu thêm phải có chú thích và nguồn log riêng.

### Lỗi và vận hành

- 422: input không hợp lệ; 503: chưa có GPU/model hoặc load thất bại; 429: queue đầy; 504: backend timeout.
- Một worker GPU, một model instance, serialize inference bằng semaphore=1; cấu hình queue hữu hạn. Không dùng `--workers 4` vì sẽ nạp model nhiều lần.
- API bất đồng bộ cần đẩy tác vụ blocking sang worker/thread phù hợp; tránh khóa event loop.
- OOM thì trả lỗi có hướng xử lý, dọn tài nguyên request; không trả kết quả thành công giả. Không hứa chạy đồng thời nhiều model trên T4.
- Bind loopback mặc định. Nếu dùng remote GPU, bảo vệ token phía backend và TLS; không gửi token qua frontend. CORS chỉ origin cần thiết. Đây là yêu cầu triển khai cụ thể cho đường remote, không phải điều kiện của replay local.

## Cách suy luận bắt buộc giữ

`AutoTokenizer.from_pretrained(final_adapter, local_files_only=True)`; xác nhận class và template dùng được với môi trường target. Base đúng Qwen2.5-7B-Instruct, `AutoModelForCausalLM`, NF4 double quant, float16 compute; `PeftModel.from_pretrained` gắn final adapter, eval, inference_mode. Prompt user duy nhất như notebook. Cắt evidence bằng tokenizer về 600 token; không cắt tổng prompt xuống 600. Mã reference giữ nguyên wording và không bổ sung system prompt riêng.

Lấy logits cuối cho 32/33/34, softmax **chỉ trên ba logits này**. Không dùng softmax toàn vocab rồi trình bày ba score chưa chuẩn hóa; không nhầm log-probability trong `.npy` là probability. Nhãn argmax theo Supports/Refutes/NEI. Không dùng `generate`, regex dò chữ A trong văn bản hoặc confidence do LLM tự viết.

Giải thích: MVP chỉ trình bày evidence và mô tả ý nghĩa nhãn; chưa có model sinh explanation được đánh giá. Nếu thêm giải thích sau, phải tách khỏi quyết định nhãn và ghi nguồn là phần giải thích bổ sung, không gọi là chuỗi suy luận thực đã quan sát từ model.

## Cài đặt và bước chạy

Từ thư mục gốc, môi trường mới cho API:

```powershell
python -m venv .venv-demo
.\.venv-demo\Scripts\python.exe -m pip install -r demo\requirements.txt
.\.venv-demo\Scripts\python.exe -m unittest demo.test_reference -v
```

`api.py` chưa được tạo trong bước chuẩn bị này. Sau khi Claude hiện thực contract:

```powershell
.\.venv-demo\Scripts\python.exe -m uvicorn demo.api:app --host 127.0.0.1 --port 8000
```

Trên máy NVIDIA, tạo venv riêng, cài build CUDA PyTorch phù hợp driver theo [hướng dẫn chính thức PyTorch](https://pytorch.org/get-started/locally/), kiểm tra `torch.cuda.is_available()` trước. Sau đó:

```bash
python -m pip install -r demo/requirements-gpu.txt
python -m pip check
python demo/check_environment.py
python -m demo.inference_reference --input demo/sample_request.json
```

Base sẽ được tải lần đầu nếu chưa có cache, cần mạng và dung lượng trống đủ cho checkpoint cùng cache. Có thể dùng `--base-model /path/to/Qwen2.5-7B-Instruct` cho snapshot local đúng base. Không cần upload toàn bộ repo, báo cáo cá nhân hay optimizer lên GPU; chỉ artifact và mã cần thiết.

Các version trong requirements-gpu là ứng viên hiện hữu khi kiểm tra, **chưa cài và smoke-test cả bộ trên GPU**. Phiên bản PEFT 0.20.0 khớp adapter metadata; các version khác không biết chắc môi trường train. Không dùng requirements root cũ để kết luận môi trường v6 đủ. Sau khi smoke-test đạt, lưu `pip freeze`, PyTorch/CUDA/driver, GPU và model revision thành lock/evidence mới; nếu xung đột, sửa trong venv và test lại, không xóa trường config adapter tùy tiện.

## Nghiệm thu trước khi làm UI đẹp

1. Replay hiển thị sáu ví dụ đúng dữ liệu, gold không tác động prediction; không nhận input tùy ý.
2. Live model nạp thành công, prompt đúng, token đúng, score hữu hạn/tổng≈1.
3. Chạy lại sáu mẫu từ `demo_examples.json` bằng evidence đã lưu; so nhãn và log-score với Kaggle, báo mọi lệch. Khác quantization/version có thể gây lệch số nhỏ; nếu nhãn khác, phải điều tra, không sửa expected để cho pass.
4. Chạy thêm một tập Wiki lớn hơn (ví dụ 100 mẫu đầu và sau đó toàn bộ Wiki test nếu có tài nguyên) với `test_wiki.top1`; ghi chỉ số thực, không lựa mẫu theo kết quả.
5. /health, /verify, lỗi input, OOM/unavailable, queue và request timeout được test; không trả traceback/secrets cho UI.
6. Đo cold start, warm p50/p95 và peak VRAM, ghi rõ số mẫu/batch/thiết bị, retrieval có bật hay không.
7. Chỉ sau đó kết nối giao diện cuối và chụp ảnh cho báo cáo. Không lấy phép tính lại `.npy` làm bằng chứng đã chạy live app.


---

<!-- Source: 04_KIEM_THU_VA_TEP_BAN_GIAO.md -->

# Trạng thái kiểm thử và hướng dẫn bàn giao

## Đã thực hiện

- Đọc báo cáo cũ và lưu bản trích nội dung có chỉ số khối. Notebook pipeline cũ có 23 code cells, không có cell output đã lưu; không đủ để chứng minh các số trong báo cáo.
- Tải mã notebook `krisev/v6-final` và `krisev/tonghop`, kèm metadata. Tệp `.py` trong source_notebooks là bản đọc thuận tiện, có cả Markdown/magic; **không chạy như script Python**.
- Đọc safetensors header an toàn, kiểm tra kích thước vùng tensor và SHA-256. Final adapter trùng checkpoint-579, khác checkpoint-550; không chạy pickle trong optimizer/training_args.
- Tính lại mọi metric v6 từ `.npy` và nhãn, khớp confusion matrix 3.538 mẫu; tính lại 6 hàng accuracy/F1 từ confusion matrices tổng hợp.
- Xác nhận mảng dev 600×3 và test 3538×3, float32, hữu hạn; exp(log-score) tổng≈1.
- Kiểm tra exact claim overlap và shared context train/dev; ghi kết quả và giới hạn trong 01.
- Dùng tokenizer thực để kiểm A/B/C, kiểm prompt khớp hàm notebook trên 6 case, prefix assistant và cắt 600 token.
- Ba unit tests CPU về input, softmax ổn định và thứ tự nhãn đều pass.
- Chuẩn bị mã tham chiếu inference, preflight, sample request, yêu cầu thư viện và contract app. Không thay src cũ, không sửa báo cáo gốc.

## Chưa thực hiện hoặc chưa có bằng chứng

- **Chưa chạy live base+adapter trên GPU ở phiên này.** Chưa benchmark latency/VRAM app. Không có API/web app hoàn chỉnh; đây là bộ chuẩn bị để Claude xây.
- Chưa cài và kiểm thử toàn bộ `requirements-gpu.txt`; chưa có lock file của môi trường Kaggle. Phiên bản tham khảo đã kiểm tra tồn tại, không phải bảo đảm tương thích end-to-end.
- Chưa có upstream `test_evidence.json`, các adapter/dự đoán v2–v5. Thử truy cập các notebook upstream đã trả 403 (không xác định được vì private/quyền/slug). MVP claim+evidence không phụ thuộc chúng; tái chạy đầy đủ VFC và ensemble có phụ thuộc.
- Chưa xác minh official split provenance/near-duplicate của train v6, chưa có holdout độc lập, chưa kiểm chứng mọi trích dẫn/baseline học thuật cũ.
- Chưa tạo báo cáo Word final hoặc thiết kế giao diện.

## Tệp quan trọng và vai trò

| Đường dẫn từ workspace | Vai trò |
|---|---|
| docs/claude_final/00_BAT_DAU_VA_PROMPT_CLAUDE.md | Điểm bắt đầu và prompt chuyển giao |
| docs/claude_final/01_KET_QUA_VA_BANG_CHUNG.md | Kết quả và thuật toán đã đối chiếu |
| docs/claude_final/02_KE_HOACH_SUA_BAO_CAO.md | Hướng sửa báo cáo theo từng phần |
| docs/claude_final/03_DAC_TA_DEMO_VA_TRIEN_KHAI.md | MVP, hợp đồng API, chạy GPU và nghiệm thu |
| docs/claude_final/evidence/audit_results.json | Metrics chính xác, dữ liệu train/dev, overlap, hash adapter |
| docs/claude_final/evidence/source_manifest.json | Hash các tệp nguồn đã đọc |
| docs/claude_final/evidence/demo_examples.json | 6 dự đoán test thật, cả đúng và sai |
| docs/claude_final/evidence/test-00000-of-00001.parquet | Snapshot VFC test để kiểm lại nhãn, không phải cache evidence v6 |
| docs/claude_final/old_report_extracted.txt | Nội dung báo cáo cũ theo khối Word |
| docs/claude_final/old_pipeline_source.txt | Mã pipeline cũ để tham chiếu, không có kết quả chạy |
| docs/claude_final/v6-final_stdout.txt | Log v6 đã bỏ ký tự terminal/progress không cần thiết |
| docs/claude_final/tonghop_stdout.txt | Log có ensemble và các cảnh báo thiếu model |
| docs/claude_final/source_notebooks/ | Hai notebook gốc và metadata |
| scripts/audit_final_artifacts.py | Tái tính artifact và tạo audit/examples/manifest |
| scripts/check_v6_prompt_parity.py | Kiểm prompt với tokenizer đã lưu |
| demo/ | Reference inference, requirements, preflight, unit tests, sample request |
| models/checkpoints/v6-final/final_adapter/ | Adapter thực để triển khai (6 tệp) |
| outputs/kaggle/v6-final/semviqa_checkpoints/ | Prepared JSON + predictions + kết quả v6 |
| outputs/kaggle/tonghop/final/ | JSON/CSV/bảng/hình tổng hợp |

Tất cả đường dẫn trên được hiểu tương đối với `E:\VanDe_AI`. Mã mới dùng đường dẫn dựa vào vị trí tệp/repo để di chuyển sang Linux dễ hơn.

## Cách chuyển sang Claude

**Claude Code dùng cùng máy:** mở đúng `E:\VanDe_AI`, dán prompt trong 00. Claude có thể đọc toàn bộ artifact tại chỗ. Không cần tải lại 675 MB.

**Claude chat hoặc máy khác chỉ hỗ trợ upload:** gửi trước 5 tệp Markdown 00–04, `audit_results.json`, `demo_examples.json`, 2 notebook nguồn, báo cáo DOCX cũ và thư mục demo/scripts. Chỉ gửi Markdown không đủ để chạy model. Khi triển khai GPU, chuyển thêm nguyên thư mục `final_adapter` (trọng số + tokenizer/config/template) và nạp base Qwen đúng tên. Không cần gửi optimizer hoặc 2 checkpoint trung gian. Không gửi thông tin đăng nhập Kaggle/Hugging Face.

Để tái tính số liệu đầy đủ, chuyển thêm test.csv Wiki, snapshot parquet VFC, prepared JSON, hai `.npy` v6 và thư mục tonghop/final, giữ đúng cấu trúc đường dẫn. Tệp `.npy` là dự đoán đã lưu, không thay thế mô hình và không cho dự đoán input mới.

## Lệnh kiểm tra từ thư mục gốc

```powershell
python scripts/audit_final_artifacts.py
python scripts/check_v6_prompt_parity.py
python -m unittest demo.test_reference -v
python demo/check_environment.py
```

Audit cần numpy/pandas/pyarrow. Prompt parity cần tokenizers/jinja2; phiên này tokenizers 0.23.3 được cài riêng trong `.cache/final-audit-libs`, không phải thư viện model toàn hệ thống. Máy khác có thể cài `demo/requirements-audit.txt` trong venv. Audit không tải dữ liệu/mô hình qua mạng; snapshot VFC đã đi kèm.

## Cổng nghiệm thu cuối

- Báo cáo: mọi con số có nguồn; ensemble và oracle phân biệt; số cũ chưa xác minh không nằm trong bảng kết quả chính; không gọi metric nhãn là FEVER.
- MVP laptop: replay/API contract hoạt động, nhận lỗi rõ khi live unavailable, không ngầm giả lập dự đoán.
- Live GPU: load đúng adapter, inference sample và regression đạt, dependency lock thực, measured latency/VRAM, không đổi base/prompt tùy tiện.
- UI: nối backend đã kiểm thử, phân biệt mode, thể hiện cả failure và NEI, không dùng score như xác suất sự thật.
- Chỉ đánh dấu “hoàn tất triển khai live” khi cổng GPU đã đạt. Nếu không có GPU, hoàn thành những phần độc lập và ghi bước bị chặn cụ thể.

