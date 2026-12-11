import json
from pathlib import Path
from urllib.request import Request, urlopen

base = input("Kaggle API URL (https://....trycloudflare.com): ").strip().rstrip("/")
if not base.startswith(("https://", "http://")):
    raise SystemExit("URL phải bắt đầu bằng https:// hoặc http://")

req = Request(base + "/api/health", headers={"User-Agent": "VietFact-V6-Client/1.0"})
with urlopen(req, timeout=20) as response:
    health = json.load(response)
print("Health:", json.dumps(health, ensure_ascii=False, indent=2))
if not health.get("live_available"):
    raise SystemExit("Model chưa sẵn sàng; đợi Kaggle tải xong rồi thử lại.")

payload = json.loads(Path(__file__).with_name("sample_request.json").read_text(encoding="utf-8-sig"))
req = Request(
    base + "/api/verify",
    data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
    headers={"Content-Type": "application/json", "User-Agent": "VietFact-V6-Client/1.0"},
    method="POST",
)
with urlopen(req, timeout=180) as response:
    print("Verify:", json.dumps(json.load(response), ensure_ascii=False, indent=2))
