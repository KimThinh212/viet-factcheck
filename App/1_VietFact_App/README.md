# VietFact: bản demo dự phòng

Ứng dụng kiểm chứng phát biểu tiếng Việt theo 4 bước, độc lập với app chính (`demo/`, FastAPI). Toàn bộ giao diện và dữ liệu nằm trong một tệp `VietFact_Backup.html`. Server chỉ dùng thư viện chuẩn Python.

## Luồng sử dụng

1. **Phát biểu.** Nhập một câu. Bộ lọc cảnh báo câu hỏi, lời chào hoặc đề nghị, ý kiến cá nhân, dự đoán tương lai, chuỗi vô nghĩa và câu ra lệnh cho model.
2. **Nguồn.** Tìm bằng BM25 ngay trên máy (không cần GPU) trong 2.239 tài liệu: 758 bài báo ViFactCheck và 1.481 đoạn Wikipedia ViWikiFC. Mỗi nguồn có link **Mở bài gốc**. Nguồn ít khớp từ khóa khóa quan trọng bị gắn cảnh báo "Nguồn này có vẻ không nói về chủ đề của câu". Câu viết không dấu vẫn tìm được. Nếu kho không có bài phù hợp, dán đoạn văn riêng (khi đó chỉ đoạn này được dùng). Khi mọi nguồn đều ra "Chưa đủ thông tin", bước 4 gợi ý dán đoạn văn.
3. **Bằng chứng.** Đọc bài gốc, câu liên quan được tô sẵn. Bấm để thêm hoặc bỏ câu, tối đa khoảng 1.500 ký tự cho mỗi nguồn.
4. **Kết luận.** Model v6 trên GPU trả nhãn cho từng nguồn (tối đa 3 nguồn). Nếu các nguồn nói ngược nhau, app báo **Các nguồn mâu thuẫn**. Kết quả tự lưu vào **Lịch sử**, xuất được JSON hoặc CSV.

Các trang khác: **Ví dụ mẫu** (6 kết quả Kaggle đã lưu, đi qua đủ 4 bước), **Đánh giá model** (chỉ số v6 và bộ OOD, chạy hàng loạt qua model), **So sánh AI** (20 ca chung cho VietFact và ChatGPT Web, ghi mức đồng ý/độ đúng), **Hướng dẫn**.

## So sánh VietFact và ChatGPT

Trong app, mở **So sánh AI**. Kết nối Remote GPU như bên dưới, chọn một ca rồi chạy VietFact. Bấm **Sao chép prompt ChatGPT**, mở ChatGPT Web, bắt đầu chat mới, không bật Search, dán prompt và nhập đúng một trong ba nhãn. Chọn nhãn ChatGPT trong app để lưu và xem hai model có đồng ý không. Dữ liệu lưu trong localStorage của trình duyệt; dùng **Tải kết quả JSON** để xuất.

Cả hai model nhận cùng claim/evidence và chỉ được chấm dựa trên evidence. Bộ 20 ca gồm 10 mẫu test ViWikiFC và 10 mẫu ngoài dataset. Không dùng nhãn chuẩn trong prompt. Accuracy và mức đồng ý là kết quả demo trên bộ nhỏ, không đại diện cho năng lực tổng quát. ChatGPT được nhập thủ công từ giao diện web; app không gửi dữ liệu tới OpenAI API.

## Chạy

| Cách | Cần gì | Dùng được |
|---|---|---|
| Nhấp đúp `VietFact_Backup.html` | Chỉ trình duyệt | Bước 1–3, ví dụ mẫu, đánh giá, lịch sử |
| Nhấp đúp `RUN_BACKUP.cmd`, dán URL GPU | Python 3 | Tất cả, kể cả bước 4 và chạy bộ OOD |

```powershell
python demo_backup\server.py --remote-url https://xxxx.trycloudflare.com --open
```

GPU chạy trên Kaggle/Colab bằng `python -m demo.colab_gpu_server`. Server dự phòng chạy ở cổng 8780, nên dùng song song được với app chính (8765).

## Cập nhật dữ liệu hoặc giao diện

- Giao diện: sửa `template.html`.
- Dữ liệu: các tệp trong `data/`. Kho nguồn tạo bằng `python demo_backup\build_corpus.py` (cần pandas và pyarrow).
- Sau khi sửa: chạy `python demo_backup\build_backup.py` để nhúng lại vào HTML. `server.py` cũng tự build lại mỗi lần khởi động.
