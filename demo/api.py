"""Local demo API: saved Kaggle results by default, explicitly enabled GPU inference."""
import asyncio
from contextlib import asynccontextmanager
from pathlib import Path
import json
import logging
import os
import time
import uuid

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field, StrictStr, field_validator
from starlette.concurrency import run_in_threadpool

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / 'docs/claude_final/evidence'
STATIC = Path(__file__).resolve().parent / 'static'
LABELS = ('Supports', 'Refutes', 'Not_Enough_Information')


class VerifyRequest(BaseModel):
    model_config = ConfigDict(extra='forbid')
    claim: StrictStr = Field(min_length=1, max_length=4000)
    evidence: StrictStr = Field(min_length=1, max_length=60000)

    @field_validator('claim', 'evidence')
    @classmethod
    def nonempty(cls, value):
        if not value.strip():
            raise ValueError('Nội dung không được để trống.')
        return value


class RemotePredictor:
    def __init__(self, remote_url: str, timeout: float = 120.0):
        self.remote_url = remote_url.strip().rstrip('/')
        if not (self.remote_url.startswith('http://') or self.remote_url.startswith('https://')):
            raise ValueError('REMOTE_GPU_URL phải bắt đầu bằng http:// hoặc https://')
        self.timeout = timeout

    def check_health(self):
        import urllib.request
        req = urllib.request.Request(
            f'{self.remote_url}/api/health',
            headers={'ngrok-skip-browser-warning': 'true', 'User-Agent': 'VietFact-V6-Client/1.0'}
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode('utf-8'))

    def predict(self, claim: str, evidence: str):
        import urllib.error
        import urllib.request
        payload = json.dumps({'claim': claim, 'evidence': evidence}).encode('utf-8')
        req = urllib.request.Request(
            f'{self.remote_url}/api/verify',
            data=payload,
            headers={
                'Content-Type': 'application/json',
                'ngrok-skip-browser-warning': 'true',
                'User-Agent': 'VietFact-V6-Client/1.0',
            },
            method='POST',
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode('utf-8'))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode('utf-8', errors='replace')
            try:
                detail = json.loads(body).get('detail', body)
            except Exception:
                detail = body
            if exc.code == 422:
                raise ValueError(str(detail)) from exc
            raise RuntimeError(f'Remote GPU server error ({exc.code}): {detail}') from exc


def create_app(backend=None, predictor_factory=None, remote_url=None):
    mode = backend or os.environ.get('MODEL_BACKEND', 'replay')
    if mode not in ('replay', 'live', 'remote'):
        raise ValueError('MODEL_BACKEND must be replay, live, or remote')
    resolved_remote_url = (remote_url or os.environ.get('REMOTE_GPU_URL', '')).strip().rstrip('/')
    examples = json.loads((EVIDENCE/'demo_examples.json').read_text(encoding='utf-8'))
    example_map = {row['id']: row for row in examples}
    audit = json.loads((EVIDENCE/'audit_results.json').read_text(encoding='utf-8'))
    table = json.loads((ROOT/'outputs/kaggle/tonghop/final/final_results.json').read_text(encoding='utf-8'))

    @asynccontextmanager
    async def lifespan(app):
        async def load():
            try:
                if mode == 'remote' and not predictor_factory:
                    predictor = RemotePredictor(resolved_remote_url)
                    for _ in range(60):
                        health_data = await run_in_threadpool(predictor.check_health)
                        if health_data.get('live_available'):
                            app.state.predictor = predictor
                            app.state.model_status = 'ready'
                            return
                        if health_data.get('model_status') == 'error':
                            raise RuntimeError(health_data.get('message', 'Remote GPU model error'))
                        await asyncio.sleep(3)
                    raise TimeoutError('Remote GPU server nạp model quá thời gian chờ.')

                def factory():
                    if predictor_factory:
                        return predictor_factory()
                    from demo.inference_reference import V6Predictor, BASE_MODEL
                    return V6Predictor(
                        adapter_path=Path(os.environ.get('ADAPTER_PATH', str(ROOT/'models/checkpoints/v6-final/final_adapter'))),
                        base_model=os.environ.get('BASE_MODEL', BASE_MODEL))
                app.state.predictor = await run_in_threadpool(factory)
                app.state.model_status = 'ready'
            except asyncio.CancelledError:
                raise
            except Exception:
                logging.exception('Could not initialize %s backend', mode)
                app.state.model_status = 'error'
        task = asyncio.create_task(load()) if mode in ('live', 'remote') else None
        yield
        if task and not task.done():
            task.cancel()
            try:
                await task
            except asyncio.CancelledError:
                pass

    app = FastAPI(title='VietFact V6 · Demo', lifespan=lifespan)
    app.state.model_status = 'loading' if mode in ('live', 'remote') else 'disabled'
    app.state.predictor = None
    app.state.inference_busy = False

    @app.get('/api/health')
    def health():
        status = app.state.model_status
        if mode == 'remote':
            messages = {
                'disabled': 'Đang xem kết quả Kaggle đã lưu.',
                'loading': 'Đang kết nối và chờ Remote GPU server nạp model v6…',
                'ready': 'Đã kết nối Remote GPU. Có thể kiểm chứng claim với evidence mới.',
                'error': 'Không kết nối được Remote GPU server. Kiểm tra lại --remote-url và server trên Colab/Kaggle.'}
        else:
            messages = {
                'disabled': 'Đang xem kết quả Kaggle đã lưu. Model không được nạp trên máy này.',
                'loading': 'Backend đang nạp base Qwen và adapter v6. Bạn vẫn có thể xem ví dụ Kaggle.',
                'ready': 'Model v6 đã nạp. Có thể kiểm chứng claim với evidence mới.',
                'error': 'Không nạp được model. Kiểm tra CUDA, thư viện và đường dẫn adapter trong terminal.'}
        return {'app_id': 'vietfact-v6-demo', 'status': 'ok', 'mode': mode,
                'model_status': status, 'model_loaded': status == 'ready',
                'live_available': status == 'ready', 'message': messages[status],
                'model_id': 'qwen2.5-7b-v6-final', 'example_count': len(examples)}

    @app.get('/api/examples')
    def list_examples():
        return {'mode': 'replay', 'items': examples,
                'note': 'Sáu ví dụ được chọn để minh họa, không phải tập tính accuracy.'}

    @app.get('/api/examples/{example_id}')
    def example(example_id: str):
        if example_id not in example_map:
            raise HTTPException(404, 'Không tìm thấy ví dụ đã lưu.')
        return {**example_map[example_id], 'score_type': 'softmax_over_A_B_C_uncalibrated',
                'model_id': 'qwen2.5-7b-v6-final'}

    @app.get('/api/metrics')
    def metrics():
        return {'test': audit['test'], 'dev': audit['dev'], 'wiki_test': audit['wiki_test'],
                'vfc_test': audit['vfc_test'], 'models': table['table'], 'labels': LABELS,
                'source': 'Kaggle v6-final / tonghop · đối chiếu 26/11/2026',
                'metric_scope': 'Độ chính xác nhãn với evidence của thí nghiệm; không phải Strict FEVER.'}

    @app.post('/api/verify')
    async def verify(request: VerifyRequest):
        if app.state.model_status != 'ready':
            raise HTTPException(503, 'Suy luận mới chưa sẵn sàng. Cần bật backend GPU; kết quả Kaggle chỉ dùng cho ví dụ có sẵn.')
        # The check and assignment happen without an await on the same event loop.
        if app.state.inference_busy:
            raise HTTPException(429, 'Model đang xử lý một yêu cầu. Vui lòng thử lại sau.')
        app.state.inference_busy = True
        started = time.perf_counter()
        try:
            result = await run_in_threadpool(app.state.predictor.predict, request.claim, request.evidence)
            return {**result, 'mode': 'live', 'request_id': str(uuid.uuid4()),
                    'claim': request.claim,
                    'latency_ms': round((time.perf_counter()-started)*1000, 1)}
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from exc
        except Exception as exc:
            logging.exception('V6 inference failed')
            raise HTTPException(503, 'Không thể hoàn tất suy luận. Kiểm tra bộ nhớ GPU và terminal backend.') from exc
        finally:
            app.state.inference_busy = False

    @app.get('/')
    def index():
        return FileResponse(STATIC/'index.html')

    app.mount('/static', StaticFiles(directory=STATIC), name='static')
    return app


app = create_app()
