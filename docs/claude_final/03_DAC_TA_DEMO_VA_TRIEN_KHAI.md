# Đặc tả demo và điều kiện triển khai

> **Cập nhật sau bước chuẩn bị:** giao diện test và API local đã được triển khai. Chạy `python -m demo.run --open` hoặc nhấp đúp `RUN_DEMO.cmd`; đọc `demo/README.md` và `docs/claude_final/05_DEMO_TEST_DA_TRIEN_KHAI.md`. Các đoạn bên dưới ghi “chưa có app/API” mô tả thời điểm bàn giao trước đó. GPU inference thật và DOCX final vẫn chưa được kiểm thử/hoàn thiện.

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
