"""Chạy backend GPU trên Google Colab / Kaggle và mở link API công khai qua Cloudflare Tunnel.

Cách dùng trên Colab / Kaggle (GPU T4):
1. Cài đặt thư viện GPU:
   pip install -q fastapi uvicorn pydantic transformers peft accelerate bitsandbytes
2. Chạy script:
   python -m demo.colab_gpu_server
3. Copy link https://xxxx.trycloudflare.com in ra màn hình, dán vào lệnh trên laptop:
   python -m demo.run --remote-url https://xxxx.trycloudflare.com --open
"""
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import urllib.request


def _ensure_cloudflared():
    path = shutil.which('cloudflared')
    if path:
        return path
    local_bin = '/tmp/cloudflared'
    if os.path.exists(local_bin):
        return local_bin
    print('Đang tải cloudflared để tạo tunnel HTTPS miễn phí...')
    url = 'https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64'
    urllib.request.urlretrieve(url, local_bin)
    os.chmod(local_bin, 0o755)
    return local_bin


def _start_tunnel(port: int):
    proc = None
    found_url = False
    try:
        bin_path = _ensure_cloudflared()
        print(f'Đang khởi động Cloudflare Tunnel tới http://127.0.0.1:{port} ...', flush=True)
        proc = subprocess.Popen(
            [bin_path, 'tunnel', '--url', f'http://127.0.0.1:{port}', '--no-autoupdate'],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
        )
        pattern = re.compile(r'https://[a-zA-Z0-9-]+\.trycloudflare\.com')
        for line in proc.stdout:
            # Surface tunnel errors/status in Kaggle output instead of silently
            # swallowing them while waiting for a URL.
            print('[cloudflared] ' + line.rstrip(), flush=True)
            match = pattern.search(line)
            if match and not found_url:
                found_url = True
                public_url = match.group(0)
                print('\n' + '=' * 64)
                print('REMOTE GPU SERVER ĐANG CHẠY!')
                print(f'Public API URL: {public_url}')
                print('Trên laptop của bạn, chạy lệnh sau:')
                print(f'  python -m demo.run --remote-url {public_url} --open')
                print('=' * 64 + '\n', flush=True)
        return_code = proc.wait()
        if not found_url:
            print(f'Không nhận được URL trycloudflare.com (cloudflared exit code {return_code}). Xem các dòng [cloudflared] phía trên.', flush=True)
        elif return_code:
            print(f'Cloudflare Tunnel đã dừng với mã lỗi {return_code}.', flush=True)
    except Exception as exc:
        print(f'Không khởi động được Cloudflare Tunnel: {type(exc).__name__}: {exc}', flush=True)
        if proc is not None and proc.poll() is None:
            proc.terminate()


def main():
    port = int(os.environ.get('PORT', '8765'))
    os.environ['MODEL_BACKEND'] = 'live'
    if sys.platform.startswith('linux'):
        threading.Thread(target=_start_tunnel, args=(port,), daemon=True).start()
        time.sleep(1)
    else:
        print(f'Chạy server GPU local trên cổng {port}. Dùng ngrok/cloudflared để mở ra ngoài nếu cần.')
    import uvicorn
    uvicorn.run('demo.api:app', host='127.0.0.1', port=port, workers=1)


if __name__ == '__main__':
    main()
