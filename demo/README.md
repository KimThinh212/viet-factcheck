# Chạy giao diện test VietFact v6

## Mở nhanh trên máy hiện tại

Nhấp đúp **`E:\VanDe_AI\RUN_DEMO.cmd`**. Giữ cửa sổ terminal mở khi dùng demo.
Trình duyệt sẽ mở **http://127.0.0.1:8765**.

Phiên demo được mở sẵn bởi trợ lý đang chạy nền. Muốn dừng phiên này, nhấp đúp **`STOP_DEMO.cmd`**. Những lần tự mở bằng `RUN_DEMO.cmd` chạy trong terminal và có thể dừng bằng Ctrl+C.

Hoặc mở PowerShell:

```powershell
cd E:\VanDe_AI
python -m demo.run --open
```

Mặc định chạy **replay**: đọc kết quả Kaggle thật đã lưu, không nạp Qwen, không tải model, không cần GPU hoặc Internet để dùng giao diện. Thư viện API cần được cài trước. Dừng server bằng **Ctrl+C** trong terminal.

Nếu server đã chạy, lệnh trên mở lại demo hiện có. Nếu cổng 8765 bị ứng dụng khác chiếm:

```powershell
python -m demo.run --port 8766 --open
```

## Kịch bản demo khoảng 3 phút

1. Mở **Kiểm chứng → Ví dụ Kaggle**. Nêu rõ đây là kết quả đã lưu, không suy luận mới trên laptop.
2. Chọn **01 · Ủng hộ · Dự đoán đúng**. Đọc claim và evidence rồi bấm **Xem kết quả đã lưu**. Đối chiếu dự đoán với nhãn chuẩn; điểm ba nhãn chưa calibration.
3. Chọn **Dự đoán sai** (02, 04 hoặc 06). Kết quả cũ tự biến mất. Bấm xem để minh họa giới hạn model, không trình bày như mọi ví dụ đều đúng.
4. Thử hai nhãn còn lại. Mở ngữ cảnh gốc hoặc tải JSON để xem dữ liệu đầy đủ.
5. Mở **Kết quả thực nghiệm**: 3.022/3.538 dự đoán đúng, Accuracy 85,42%, Macro-F1 85,38%. Sáu ví dụ minh họa không dùng để tính accuracy.
6. Chuyển **Nhập câu mới**: có thể soạn dữ liệu, nhưng nút kiểm chứng bị khóa khi chưa có GPU backend. Không trả lời giả bằng cache cho câu tùy ý.

## Cài trên máy mới

Python 3.10+; đã kiểm API bằng Python 3.12.10 trên Windows.

```powershell
cd E:\VanDe_AI
python -m venv .venv-demo
.\.venv-demo\Scripts\python.exe -m pip install -r demo\requirements.txt
.\.venv-demo\Scripts\python.exe -m demo.run --open
```

Giữ nguyên các tệp khi sao chép dự án:

- `docs/claude_final/evidence/demo_examples.json`
- `docs/claude_final/evidence/audit_results.json`
- `outputs/kaggle/tonghop/final/final_results.json`
- Thư mục `demo/` (gồm static HTML/CSS/JS), `RUN_DEMO.cmd`.

Replay không cần checkpoint nặng hoặc parquet. Không mở index.html bằng file://; chạy server để API hoạt động.

## Suy luận thật trên GPU

Chỉ dùng trên máy có NVIDIA CUDA, base Qwen2.5-7B-Instruct và adapter v6. Đọc `docs/claude_final/03_DAC_TA_DEMO_VA_TRIEN_KHAI.md` trước. Cài đúng build CUDA PyTorch, sau đó `demo/requirements-gpu.txt` trong venv riêng.

```powershell
python demo/check_environment.py
python -m demo.run --live --open
```

Nếu đang có server replay, dừng bằng Ctrl+C rồi mới chạy --live. Backend nạp model một lần ở nền; vẫn xem được ví dụ trong lúc chờ. Chỉ khi trạng thái **Live · Model sẵn sàng** xuất hiện mới chạy câu mới. Base có thể phải tải lần đầu. Thiếu GPU/model/thư viện thì báo lỗi, không ngầm chuyển input mới thành replay.

Đường live có API và loader tham chiếu nhưng **chưa kiểm thử model thật trên GPU**. Fake predictor trong test chỉ xác minh hợp đồng HTTP, không chứng minh tốc độ hoặc chất lượng suy luận. Cần regression với ví dụ gốc và đo latency/VRAM trên GPU trước khi bảo vệ.

## Chạy app trên Laptop kết nối Remote GPU (Colab / Kaggle)

Nếu laptop không có GPU NVIDIA nhưng muốn dùng cả **Ví dụ Kaggle** và **Nhập câu mới**:
1. Trên Google Colab / Kaggle (bật GPU T4), chạy server GPU và mở link API:
   ```bash
   python -m demo.colab_gpu_server
   ```
2. Copy link `https://xxxx.trycloudflare.com` rồi chạy trên laptop (nhớ dừng server cũ nếu đang mở bằng `STOP_DEMO.cmd` hoặc `Ctrl+C`):
   ```powershell
   python -m demo.run --remote-url https://xxxx.trycloudflare.com --open
   ```

## Kiểm thử và API

```powershell
python -m pip install -r demo/requirements-test.txt
python -m unittest demo.test_reference demo.test_api -v
```

- `GET /api/health`: mode và trạng thái model.
- `GET /api/examples`, `GET /api/examples/{id}`: dữ liệu replay.
- `GET /api/metrics`: kết quả thực nghiệm.
- `POST /api/verify`: input `{ "claim": "...", "evidence": "..." }`, chỉ live; 503 khi chưa sẵn sàng, 422 khi input sai, 429 khi model đang bận.
- OpenAPI: http://127.0.0.1:8765/docs.

App chỉ bind 127.0.0.1, không tự public. Không lưu claim vào database. Chưa crawl web, chưa có retrieval tự động, không sinh giải thích bằng LLM. Có nút tải JSON kết quả đang xem.

## Xử lý lỗi

- `No module named fastapi/uvicorn`: cài `demo/requirements.txt` bằng đúng Python đang chạy.
- Không kết nối được: kiểm tra terminal còn chạy, đúng cổng; tải lại trang sau khi khởi động.
- `FileNotFoundError`: kiểm tra ba JSON nguồn, giữ nguyên cấu trúc thư mục.
- Nhập câu mới bị khóa: đây là hành vi đúng của replay; cần --live trên máy GPU đã cài đủ, không chỉ đổi nút giao diện.
- Muốn đổi thiết kế: sửa `demo/static/index.html`, `styles.css`, `app.js`; giữ API contract và phân biệt replay/live.
