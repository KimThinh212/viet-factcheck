"""python -m demo.run [--port 8765] [--open] [--live | --remote-url URL]"""
import argparse
import json
import os
import threading
import urllib.request
import webbrowser


def main():
    parser = argparse.ArgumentParser(description='VietFact V6 local demo')
    parser.add_argument('--port', type=int, default=8765)
    parser.add_argument('--open', action='store_true')
    parser.add_argument('--live', action='store_true', help='Explicitly load Qwen + adapter on a CUDA GPU')
    parser.add_argument('--remote-url', type=str, default='', help='URL of Remote GPU server (e.g. from Colab/Kaggle)')
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error('port must be 1..65535')
    if args.live and args.remote_url.strip():
        parser.error('Use either --live or --remote-url, not both.')
    if args.live:
        os.environ['MODEL_BACKEND'] = 'live'
    elif args.remote_url.strip():
        os.environ['MODEL_BACKEND'] = 'remote'
        os.environ['REMOTE_GPU_URL'] = args.remote_url.strip().rstrip('/')
    else:
        os.environ['MODEL_BACKEND'] = 'replay'
    url = f'http://127.0.0.1:{args.port}'
    try:
        with urllib.request.urlopen(url+'/api/health', timeout=1) as response:
            existing = json.load(response)
        if existing.get('app_id') == 'vietfact-v6-demo':
            print(f'Demo already running ({existing["mode"]}): {url}')
            if args.live and existing['mode'] != 'live':
                print('Stop the current server (Ctrl+C or STOP_DEMO.cmd) before starting --live.')
            elif args.remote_url.strip() and existing['mode'] != 'remote':
                print('Stop the current server (Ctrl+C or STOP_DEMO.cmd) before starting --remote-url.')
            if args.open:
                webbrowser.open(url)
            return
    except Exception:
        pass
    if args.open:
        def open_when_ready():
            import time
            for _ in range(50):
                try:
                    with urllib.request.urlopen(url+'/api/health',timeout=1) as response:
                        if json.load(response).get('app_id') == 'vietfact-v6-demo':
                            webbrowser.open(url)
                            return
                except Exception:
                    time.sleep(0.2)
        threading.Thread(target=open_when_ready,daemon=True).start()
    import uvicorn
    print(f'VietFact V6: {url} | mode={os.environ["MODEL_BACKEND"]} | Ctrl+C to stop')
    uvicorn.run('demo.api:app', host='127.0.0.1', port=args.port, workers=1)


if __name__ == '__main__':
    main()
