# Trạng thái kiểm thử và hướng dẫn bàn giao

> **Cập nhật sau bước chuẩn bị:** giao diện test và API local đã được triển khai. Chạy `python -m demo.run --open` hoặc nhấp đúp `RUN_DEMO.cmd`; đọc `demo/README.md` và `docs/claude_final/05_DEMO_TEST_DA_TRIEN_KHAI.md`. Các đoạn bên dưới ghi “chưa có app/API” mô tả thời điểm bàn giao trước đó. GPU inference thật và DOCX final vẫn chưa được kiểm thử/hoàn thiện.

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
