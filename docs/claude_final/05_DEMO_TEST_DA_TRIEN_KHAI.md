# Bản test giao diện đã triển khai

Đây là cập nhật sau bộ chuẩn bị 00–04. Hướng dẫn chạy hiện hành là `demo/README.md`.

## Chạy ngay

Từ `E:\VanDe_AI`: `python -m demo.run --open`, hoặc nhấp đúp `RUN_DEMO.cmd`.
Địa chỉ mặc định: http://127.0.0.1:8765. Dừng server bằng Ctrl+C trong terminal.

## Đã có

- FastAPI phục vụ giao diện và API health/examples/metrics/verify.
- HTML/CSS/JS local, responsive, không CDN/font ngoài, không build Node.
- Sáu ví dụ Kaggle thật: claim, evidence, ngữ cảnh, nguồn, ba score và nhãn chuẩn; cả mẫu đúng và sai.
- Không hiển thị kết quả cũ sau khi đổi ví dụ, đổi chế độ hoặc sửa input.
- Tải kết quả JSON, màn hình kết quả thực nghiệm, hướng dẫn demo trong app.
- Replay mặc định không import torch/nạp Qwen/tải base. Chế độ nhập mới khóa khi chưa có GPU backend.
- Live loader một lần ở nền, trạng thái loading/ready/error; một request inference mỗi lúc; lỗi 422/429/503 rõ ràng. Chỉ bật bằng --live.

## Đã kiểm tra

Tám unit/API tests pass. Browser Chrome headless trên desktop 1440×1050 và mobile 390×844: replay đúng/sai, clear stale results, live input guard, tải JSON, bảng thực nghiệm, navigation; không lỗi JavaScript, không tràn ngang ở mobile. Test giả predictor chỉ xác minh HTTP/lifecycle, không phải chạy mô hình thật.

## Chưa xác nhận

Model thật trên GPU, độ trễ/VRAM, timeout remote, frontend thiết kế cuối và báo cáo Word final. Không gọi app hiện tại là demo suy luận live chạy trên laptop. Giao diện mặc định đọc kết quả đã lưu, có nhãn rõ ràng.

## Tệp để tiếp tục chỉnh

`demo/api.py`, `demo/run.py`, `demo/static/index.html`, `demo/static/styles.css`, `demo/static/app.js`, `demo/test_api.py`, `demo/README.md`, `RUN_DEMO.cmd`.

API runtime dùng requirements đã kiểm trên máy này: FastAPI 0.135.1, Pydantic 2.12.5, Uvicorn 0.42.0. Phụ thuộc GPU vẫn là ứng viên chưa kiểm end-to-end. Không đổi thuật toán nhãn/prompt để chỉ làm đẹp giao diện.
