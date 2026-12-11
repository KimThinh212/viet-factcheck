# Bàn giao final cho Claude

> **Cập nhật sau bước chuẩn bị:** giao diện test và API local đã được triển khai. Chạy `python -m demo.run --open` hoặc nhấp đúp `RUN_DEMO.cmd`; đọc `demo/README.md` và `docs/claude_final/05_DEMO_TEST_DA_TRIEN_KHAI.md`. Các đoạn bên dưới ghi “chưa có app/API” mô tả thời điểm bàn giao trước đó. GPU inference thật và DOCX final vẫn chưa được kiểm thử/hoàn thiện.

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
