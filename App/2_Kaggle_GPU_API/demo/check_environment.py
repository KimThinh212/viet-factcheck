"""Read-only preflight. Does not download any model or install packages."""
from pathlib import Path
import importlib.metadata as metadata
import json
import platform

root = Path(__file__).resolve().parents[1]
report = {'python': platform.python_version(), 'platform': platform.platform(), 'packages': {}}
for name in ['torch','transformers','peft','accelerate','bitsandbytes','tokenizers','fastapi','pydantic']:
    try:
        report['packages'][name] = metadata.version(name)
    except metadata.PackageNotFoundError:
        report['packages'][name] = None
try:
    import torch
    report['cuda_available'] = torch.cuda.is_available()
    report['torch_cuda_build'] = torch.version.cuda
    report['gpu'] = torch.cuda.get_device_name(0) if torch.cuda.is_available() else None
except ImportError:
    report['cuda_available'] = False
for name in ['adapter_model.safetensors','adapter_config.json','tokenizer.json','tokenizer_config.json','chat_template.jinja']:
    report[name] = (root/'models/checkpoints/v6-final/final_adapter'/name).is_file()
report['live_inference_tested'] = False
print(json.dumps(report, ensure_ascii=False, indent=2))
