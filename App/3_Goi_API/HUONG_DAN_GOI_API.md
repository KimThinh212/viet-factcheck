# Gọi API VietFact từ Kaggle

Notebook: https://www.kaggle.com/code/kimthnhvbch/api-van-de-ai
(chủ notebook: Vo Bach Kim Thinh; người khác bấm **Copy & Edit** để chạy bản của mình).

## 1. Lấy URL API
1. Mở notebook, đặt **Accelerator = GPU (T4)** và **Internet = On**.
2. Chạy toàn bộ cell. Cell cuối in ra:
   `Public API URL: https://xxxx.trycloudflare.com`
3. Giữ cell và phiên Kaggle luôn chạy. URL **đổi sau mỗi lần khởi động lại**, nên luôn dùng URL mới nhất.
   Nếu notebook đang chạy, xem URL ở tab **Logs** của notebook.

## 2. Kiểm tra model (PowerShell)
```powershell
$api = "https://xxxx.trycloudflare.com"
Invoke-RestMethod "$api/api/health"
```
Chờ `live_available = True` (nạp model mất vài phút).

## 3. Kiểm chứng một phát biểu
```powershell
$body = @{
  claim = "Sao Kim quay quanh Mặt Trời theo chiều ngược với phần lớn hành tinh."
  evidence = "Sao Kim tự quay quanh trục theo chiều ngược với phần lớn các hành tinh trong Hệ Mặt Trời."
} | ConvertTo-Json -Compress
Invoke-RestMethod -Uri "$api/api/verify" -Method Post -ContentType "application/json; charset=utf-8" -Body ([Text.Encoding]::UTF8.GetBytes($body))
```

## 4. Python
```python
import requests
api = "https://xxxx.trycloudflare.com"
print(requests.get(f"{api}/api/health", timeout=20).json())
r = requests.post(f"{api}/api/verify", json={
    "claim": "Sao Kim quay quanh Mặt Trời theo chiều ngược với phần lớn hành tinh.",
    "evidence": "Sao Kim tự quay quanh trục theo chiều ngược với phần lớn các hành tinh trong Hệ Mặt Trời."},
    timeout=180)
r.raise_for_status(); print(r.json())
```
Hoặc chạy `python call_api.py` (cùng thư mục) rồi dán URL.

## 5. Các endpoint
| Method | Đường dẫn | Công dụng |
|---|---|---|
| GET | `/api/health` | Trạng thái model |
| POST | `/api/verify` | Nhận `claim`, `evidence`; trả `prediction`, `label_scores`, `latency_ms`, `evidence_used` |
| GET | `/api/examples`, `/api/examples/{id}` | Ví dụ đã lưu |
| GET | `/api/metrics` | Số liệu thực nghiệm |
| GET | `/docs` | Swagger UI |

Giới hạn: claim ≤ 4,000 ký tự, evidence ≤ 60,000 ký tự. API **không tự tìm nguồn**, chỉ phân loại theo evidence được gửi. Điểm là softmax chưa hiệu chỉnh.

Mã lỗi: 422 (thiếu/sai dữ liệu), 429 (GPU đang bận), 503 (model chưa nạp xong), không kết nối được (phiên Kaggle đã dừng hoặc URL cũ).

## 6. Dùng app VietFact với API này
Trong `1_VietFact_App`: chạy `RUN_BACKUP.cmd`, dán URL vào ô "URL GPU". Hoặc:
```powershell
python 1_VietFact_App\server.py --remote-url https://xxxx.trycloudflare.com --open
```
