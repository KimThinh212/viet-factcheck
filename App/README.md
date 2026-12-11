# VietFact v6 — gói gửi nhóm trưởng

| Thư mục | Nội dung | Dùng khi |
|---|---|---|
| `1_VietFact_App` | App VietFact (một file HTML + server Python thuần, cổng 8780) | Chạy giao diện trên máy; nhấp đúp `VietFact_Backup.html` (bước 1–3, ví dụ, lịch sử) hoặc `RUN_BACKUP.cmd` (đủ 4 bước, cần URL GPU) |
| `2_Kaggle_GPU_API` | Backend FastAPI + adapter LoRA v6 (~162 MB) + notebook `kaggle/START_API_KAGGLE.ipynb` | Tạo Kaggle Dataset từ thư mục này, Add Input vào notebook, Run All để mở API |
| `3_Goi_API` | `HUONG_DAN_GOI_API.md`, `call_api.py`, `sample_request.json` | Gọi API từ notebook `https://www.kaggle.com/code/kimthnhvbch/api-van-de-ai` |

Cần: Python 3 (chạy server local), tài khoản Kaggle có GPU T4 + Internet (model nền Qwen2.5-7B-Instruct tải từ Hugging Face lúc chạy, không nằm trong gói).
Thứ tự: (1) bật notebook Kaggle lấy URL `trycloudflare.com` → (2) chạy `RUN_BACKUP.cmd` và dán URL, hoặc gọi API theo `3_Goi_API/HUONG_DAN_GOI_API.md`.
