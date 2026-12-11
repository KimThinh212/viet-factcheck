# VietFact V6 — gói gửi và chạy demo

Thư mục này là bản đóng gói riêng để gửi cho người khác. Nó gồm giao diện web, API, ví dụ replay, số liệu demo, adapter v6 và hướng dẫn kết nối GPU Kaggle. Không cần chép thư mục `VanDe_AI` gốc cùng lúc.

## Mở app trên Windows

Cần Python 3.10 trở lên và Internet ở lần cài đầu tiên. Nhấp đúp `RUN_DEMO.cmd`. Script tự tạo môi trường `.venv-demo`, cài thư viện API rồi mở trình duyệt tại `http://127.0.0.1:8765`.

Chế độ mặc định là **Replay**: xem các ví dụ và số liệu đã lưu, không cần GPU. Giữ cửa sổ terminal đang chạy mở. Đóng cửa sổ hoặc nhấn Ctrl+C để dừng.

## Bật suy luận thật bằng GPU Kaggle

### 1. Tải gói lên Kaggle

Tạo Kaggle Dataset từ toàn bộ thư mục `2_Kaggle_GPU_API` này, rồi tạo/mở Notebook và **Add Input** dataset đó. Trong Notebook, chọn **Accelerator = GPU** và bật **Internet = On** để Kaggle tải model nền Qwen lần đầu. Adapter v6 đã có trong gói này.

### 2. Chạy notebook khởi động API

Mở `kaggle/START_API_KAGGLE.ipynb` trong Kaggle (hoặc tạo notebook mới và sao chép các cell theo thứ tự), rồi **Run All**. Notebook tìm thư mục gói trong `/kaggle/input`, chép vào `/kaggle/working/Gui_App`, cài thư viện GPU/API và chạy backend.

Ở cell cuối, đợi dòng `Public API URL: https://....trycloudflare.com`. Giữ cell và phiên Kaggle chạy. URL tunnel tạm thời sẽ đổi khi khởi động lại phiên.

Có hai cách mở giao diện sau khi Kaggle in URL:

- Mở URL đó trực tiếp trong trình duyệt. Backend Kaggle phục vụ cả giao diện VietFact mới (`demo/static/index.html`, đã gồm trang So sánh AI) và API. Mỗi lần sửa giao diện phải tạo **New Version** cho Kaggle Dataset, nếu không Kaggle vẫn chạy bản cũ.
- Hoặc trên Windows chạy `RUN_REMOTE.cmd`, dán URL vào lời nhắc. Cách này mở app local và cấu hình app gọi API GPU Kaggle.

Khi dùng `RUN_REMOTE.cmd`, trước hết chạy `RUN_DEMO.cmd` một lần để cài thư viện. Nếu app local đã chạy ở chế độ khác, dừng cửa sổ đó bằng Ctrl+C hoặc `STOP_DEMO.cmd` rồi mới kết nối Remote GPU.

## Gọi API trực tiếp

URL dưới đây là URL `trycloudflare.com` vừa được notebook in ra.

- `GET /api/health` — trạng thái backend và model (`live_available` phải là `true` mới suy luận được).
- `POST /api/verify` — kiểm chứng một cặp claim/evidence.
- `GET /api/examples` và `GET /api/examples/{id}` — ví dụ lưu sẵn.
- `GET /api/metrics` — số liệu báo cáo.
- `/docs` — tài liệu API tương tác của FastAPI.

Ví dụ PowerShell:

```powershell
$api = "https://....trycloudflare.com"
Invoke-RestMethod "$api/api/health"
$body = @{
  claim = "Sao Kim quay quanh Mặt Trời theo chiều ngược với phần lớn hành tinh."
  evidence = "Sao Kim tự quay quanh trục theo chiều ngược với phần lớn các hành tinh."
} | ConvertTo-Json -Compress
Invoke-RestMethod -Uri "$api/api/verify" -Method Post -ContentType "application/json" -Body $body
```

Có ví dụ Python trong `api-examples/call_api.py`, request mẫu trong `api-examples/sample_request.json`, và lệnh mẫu cho mọi endpoint trong `api-examples/API_CALLS.md`.

## Thành phần và giới hạn

- `demo/`: giao diện, API local/remote, loader suy luận và các script hỗ trợ.
- `models/checkpoints/v6-final/final_adapter/`: tokenizer và adapter v6 (khoảng 162 MB). Model nền `Qwen/Qwen2.5-7B-Instruct` tải riêng vào cache Kaggle khi cần; không nằm trong gói vì dung lượng lớn.
- `docs/claude_final/evidence/` và `outputs/`: dữ liệu ví dụ và số liệu replay được app đọc lúc chạy.
- `kaggle/START_API_KAGGLE.ipynb`: notebook cài và mở API từ Kaggle.

Đường suy luận GPU trong dự án là triển khai tham chiếu và tài liệu gốc ghi rõ chưa được kiểm thử bằng model thật trên GPU. Vì vậy, sau khi mở, hãy đợi `/api/health` báo `live_available: true` và thử một request trước khi trình diễn. Việc Kaggle có đủ GPU/bộ nhớ, Internet để tải model và tương thích thư viện ảnh hưởng đến khởi động.

URL Cloudflare Quick Tunnel là URL công khai tạm thời; chỉ gửi URL cho người cần dùng API. Không đưa thông tin riêng tư vào claim/evidence.

## Dừng và lỗi thường gặp

- Dừng backend Kaggle: nhấn nút **Stop** ở cell khởi động API hoặc dừng phiên Notebook.
- Dừng app local: nhấn Ctrl+C ở terminal; nếu app chạy nền thì nhấp đúp `STOP_DEMO.cmd`.
- `No module named fastapi/uvicorn`: chạy lại `RUN_DEMO.cmd` để cài thư viện local.
- `/api/health` chưa `live_available`: đợi model nạp xong; xem output cell Kaggle nếu trạng thái lỗi.
- Không thấy `Public API URL`: cập nhật Kaggle Dataset để dùng `demo/colab_gpu_server.py` mới. Bản mới in log `[cloudflared]`; xem các dòng này để biết tunnel chưa tải được, không kết nối được hay Quick Tunnel bị từ chối, rồi khởi động lại cell.
- Tunnel URL đổi: cập nhật URL mới qua `RUN_REMOTE.cmd`.
- Model tải không được: kiểm tra **Internet = On** trong Notebook Settings.
- Cổng app local bận: đóng app đang chạy trước rồi thử lại.



## Bộ 20 ca so sánh

Xem [comparisons/COMPARISON_GUIDE.md](comparisons/COMPARISON_GUIDE.md) để chạy bộ 10 mẫu dataset + 10 mẫu ngoài dataset, dùng prompt ChatGPT Web và ghi điểm. Sau khi Remote GPU sẵn sàng, chạy python .\run_comparison_20.py để lưu dự đoán model. 

