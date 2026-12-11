"""Chạy bộ câu ngoài lề qua API VietFact v6 và so với nhãn kỳ vọng.
Dùng: python run_ood_test.py   (đặt cùng thư mục với ood_test_set.json)
"""
import json
from pathlib import Path
from urllib.request import Request, urlopen

base = input("API URL (http://127.0.0.1:8765 hoặc https://....trycloudflare.com): ").strip().rstrip("/")
items = json.loads(Path(__file__).with_name("ood_test_set.json").read_text(encoding="utf-8"))

def call(path, payload=None):
    req = Request(base + path,
                  data=json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload else None,
                  headers={"Content-Type": "application/json", "User-Agent": "VietFact-OOD/1.0"},
                  method="POST" if payload else "GET")
    with urlopen(req, timeout=180) as r:
        return json.load(r)

health = call("/api/health")
if not health.get("live_available"):
    raise SystemExit("Model chưa sẵn sàng (live_available=false). Chế độ Replay không chạy được claim mới.")

rows, ok = [], 0
for it in items:
    res = call("/api/verify", {"claim": it["claim"], "evidence": it["evidence"]})
    pred = res.get("prediction")
    hit = pred == it["expected_label"]
    ok += hit
    rows.append({**it, "prediction": pred, "match": hit, "raw": res})
    print(f'{it["id"]:7} {it["type"]:20} kỳ vọng={it["expected_label"]:24} dự đoán={pred:24} {"OK" if hit else "SAI"}')

print(f"\nKhớp {ok}/{len(items)} = {ok/len(items):.1%}")
Path("ood_results.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
print("Đã lưu ood_results.json")
