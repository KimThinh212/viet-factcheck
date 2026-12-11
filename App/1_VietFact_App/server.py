"""Server dự phòng cho VietFact v6 — chỉ dùng thư viện chuẩn Python (không FastAPI/uvicorn).

    python demo_backup/server.py                         # chỉ xem dữ liệu đã lưu
    python demo_backup/server.py --remote-url https://xxxx.trycloudflare.com --open

Phục vụ VietFact_Backup.html và chuyển tiếp /api/verify tới GPU server từ xa
(Colab/Kaggle chạy `python -m demo.colab_gpu_server`). Chỉ bind 127.0.0.1.
"""
import argparse
import json
import sys
import threading
import time
import urllib.error
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_backup  # noqa: E402

APP_ID = 'vietfact-v6-backup'
HEADERS = {'ngrok-skip-browser-warning': 'true', 'User-Agent': 'VietFact-Backup/1.0'}
MAX_BODY = 70_000


class State:
    remote_url = ''
    health = None
    checked = 0.0
    lock = threading.Lock()      # one inference at a time
    health_lock = threading.Lock()


def remote_health():
    if not State.remote_url:
        return None
    with State.health_lock:
        if time.time() - State.checked < 5:
            return State.health
        try:
            req = urllib.request.Request(State.remote_url + '/api/health', headers=HEADERS)
            with urllib.request.urlopen(req, timeout=8) as r:
                State.health = json.loads(r.read().decode('utf-8'))
        except Exception as exc:  # network / tunnel down
            State.health = {'live_available': False, 'error': str(exc)}
        State.checked = time.time()
        return State.health


class Handler(BaseHTTPRequestHandler):
    server_version = 'VietFactBackup/1.0'

    def log_message(self, fmt, *args):
        sys.stderr.write('[backup] ' + fmt % args + '\n')

    def send_json(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split('?', 1)[0]
        if path in ('/', '/index.html'):
            body = build_backup.OUT.read_bytes()
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.end_headers()
            self.wfile.write(body)
        elif path == '/api/health':
            h = remote_health()
            live = bool(h and h.get('live_available'))
            if not State.remote_url:
                msg = 'Server dự phòng đang chạy không có GPU. Khởi động lại với --remote-url <URL> để nhập câu mới.'
            elif live:
                msg = 'Đã kết nối Remote GPU.'
            elif h and h.get('model_status') == 'loading':
                msg = 'Remote GPU đang nạp model, chờ thêm…'
            else:
                msg = 'Không kết nối được Remote GPU. Kiểm tra URL và phiên Colab/Kaggle. ' + (h or {}).get('error', '')
            self.send_json(200, {'app_id': APP_ID, 'status': 'ok', 'mode': 'remote' if State.remote_url else 'offline',
                                 'live_available': live, 'remote_url': State.remote_url, 'message': msg.strip()})
        else:
            self.send_json(404, {'detail': 'Không tìm thấy.'})

    def do_POST(self):
        if self.path.split('?', 1)[0] != '/api/verify':
            return self.send_json(404, {'detail': 'Không tìm thấy.'})
        length = int(self.headers.get('Content-Length') or 0)
        if length <= 0 or length > MAX_BODY:
            return self.send_json(422, {'detail': 'Dữ liệu rỗng hoặc quá dài.'})
        try:
            data = json.loads(self.rfile.read(length).decode('utf-8'))
            claim, evidence = data.get('claim'), data.get('evidence')
            if not (isinstance(claim, str) and claim.strip() and isinstance(evidence, str) and evidence.strip()):
                raise ValueError
        except Exception:
            return self.send_json(422, {'detail': 'Cần JSON {"claim": "...", "evidence": "..."} không rỗng.'})
        if not State.remote_url:
            return self.send_json(503, {'detail': 'Chưa cấu hình GPU. Chạy server với --remote-url <URL>.'})
        if not State.lock.acquire(blocking=False):
            return self.send_json(429, {'detail': 'Model đang xử lý một yêu cầu khác. Thử lại sau.'})
        started = time.perf_counter()
        try:
            req = urllib.request.Request(
                State.remote_url + '/api/verify', method='POST',
                data=json.dumps({'claim': claim, 'evidence': evidence}, ensure_ascii=False).encode('utf-8'),
                headers={**HEADERS, 'Content-Type': 'application/json'})
            with urllib.request.urlopen(req, timeout=180) as r:
                result = json.loads(r.read().decode('utf-8'))
            result.setdefault('latency_ms', round((time.perf_counter() - started) * 1000, 1))
            self.send_json(200, result)
        except urllib.error.HTTPError as exc:
            try:
                detail = json.loads(exc.read().decode('utf-8')).get('detail')
            except Exception:
                detail = None
            self.send_json(exc.code if exc.code in (422, 429, 503) else 502,
                           {'detail': detail or f'Remote GPU trả lỗi {exc.code}.'})
        except Exception as exc:
            self.send_json(502, {'detail': f'Không gọi được Remote GPU: {exc}'})
        finally:
            State.lock.release()


def main():
    p = argparse.ArgumentParser(description='VietFact v6 – server dự phòng (stdlib)')
    p.add_argument('--port', type=int, default=8780)
    p.add_argument('--remote-url', default='')
    p.add_argument('--open', action='store_true')
    a = p.parse_args()
    url = a.remote_url.strip().rstrip('/')
    if url and not url.startswith(('http://', 'https://')):
        p.error('--remote-url phải bắt đầu bằng http:// hoặc https://')
    State.remote_url = url
    try:
        build_backup.build()
    except Exception as exc:
        if not build_backup.OUT.exists():
            raise SystemExit(f'Không build được HTML và chưa có bản cũ: {exc}')
        print(f'Không build lại được ({exc}); dùng VietFact_Backup.html có sẵn.')
    httpd = ThreadingHTTPServer(('127.0.0.1', a.port), Handler)
    local = f'http://127.0.0.1:{a.port}'
    print(f'VietFact backup: {local} | GPU: {url or "không"} | Ctrl+C để dừng')
    if a.open:
        threading.Timer(0.5, lambda: webbrowser.open(local)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
