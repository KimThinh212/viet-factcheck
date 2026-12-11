"""Notebook-faithful one-forward reference; GPU smoke test still required.

Run from repository root: python -m demo.inference_reference --input request.json
Input: {"claim": "...", "evidence": "..."}. No retrieval or generated reasoning.
"""
from pathlib import Path
import argparse
import json
import math

ROOT = Path(__file__).resolve().parents[1]
LABELS = ('Supports', 'Refutes', 'Not_Enough_Information')
LETTERS = ('A', 'B', 'C')
LABEL_DESC = {
    0: 'Supports (evidence xác nhận đúng chi tiết của claim)',
    1: 'Refutes (evidence mâu thuẫn rõ ràng với claim)',
    2: 'Not_Enough_Information (evidence không đủ để xác nhận hay phản bác)',
}
BASE_MODEL = 'Qwen/Qwen2.5-7B-Instruct'
MAX_EVID_TOKENS = 600


def validate_input(claim, evidence):
    for name, value, maximum in [('claim', claim, 4000), ('evidence', evidence, 60000)]:
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f'{name} must be nonempty text')
        if len(value) > maximum:
            raise ValueError(f'{name} exceeds {maximum} characters')


def build_prompt(tokenizer, claim, evidence):
    # Deliberately preserve the notebook's whitespace, wording and decode behavior.
    ids = tokenizer(evidence, add_special_tokens=False)['input_ids']
    used = tokenizer.decode(ids[:MAX_EVID_TOKENS])
    opts = '\n'.join(f'{LETTERS[i]} = {LABEL_DESC[i]}' for i in range(3))
    content = ('Bạn là chuyên gia kiểm chứng thông tin tiếng Việt. Dựa CHỈ vào evidence dưới đây, hãy phân loại claim:\n'
               f'{opts}\n\nClaim: {claim}\nEvidence: {used}\n\n'
               'Chỉ trả lời bằng một chữ cái: A, B hoặc C.')
    prompt = tokenizer.apply_chat_template([{'role': 'user', 'content': content}],
                                           tokenize=False, add_generation_prompt=True)
    return prompt, used, len(ids) > MAX_EVID_TOKENS


def scores_from_logits(logits):
    if len(logits) != 3 or not all(math.isfinite(float(x)) for x in logits):
        raise ValueError('Expected three finite logits in A/B/C order')
    exps = [math.exp(float(x) - max(logits)) for x in logits]
    total = sum(exps)
    return {label: e / total for label, e in zip(LABELS, exps)}


class V6Predictor:
    def __init__(self, adapter_path=ROOT/'models/checkpoints/v6-final/final_adapter', base_model=BASE_MODEL):
        import torch
        if not torch.cuda.is_available():
            raise RuntimeError('CUDA GPU is required for this reference path. Use explicit replay mode on this laptop.')
        from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
        from peft import PeftModel
        self.torch = torch
        self.tokenizer = AutoTokenizer.from_pretrained(str(adapter_path), local_files_only=True)
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
        self.tokenizer.padding_side = 'left'
        letter_ids = [self.tokenizer.encode(x, add_special_tokens=False) for x in LETTERS]
        if letter_ids != [[32], [33], [34]]:
            raise RuntimeError(f'Unexpected label token mapping: {letter_ids}')
        self.label_token_ids = [x[0] for x in letter_ids]
        config = json.loads((Path(adapter_path)/'adapter_config.json').read_text(encoding='utf-8'))
        if config['base_model_name_or_path'] != BASE_MODEL or config['task_type'] != 'CAUSAL_LM':
            raise ValueError('Adapter does not match the audited V6 configuration')
        base = AutoModelForCausalLM.from_pretrained(base_model, device_map={'': 0},
            quantization_config=BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type='nf4',
                bnb_4bit_compute_dtype=torch.float16, bnb_4bit_use_double_quant=True))
        self.model = PeftModel.from_pretrained(base, str(adapter_path), is_trainable=False)
        self.model.eval()
        self.model.config.use_cache = True

    def predict(self, claim, evidence):
        validate_input(claim, evidence)
        prompt, used, truncated = build_prompt(self.tokenizer, claim, evidence)
        enc = self.tokenizer([prompt], return_tensors='pt', padding=True,
                             add_special_tokens=False).to(self.model.device)
        with self.torch.inference_mode():
            logits = self.model(**enc, logits_to_keep=1).logits[0, -1, self.label_token_ids]
        scores = scores_from_logits(logits.float().cpu().tolist())
        return {'mode': 'live', 'model_id': 'qwen2.5-7b-v6-final',
                'prediction': max(scores, key=scores.get), 'label_scores': scores,
                'score_type': 'softmax_over_A_B_C_uncalibrated',
                'evidence_used': used, 'evidence_truncated': truncated,
                'explanation': None, 'retrieval_applied': False}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--base-model', default=BASE_MODEL)
    parser.add_argument('--adapter', type=Path, default=ROOT/'models/checkpoints/v6-final/final_adapter')
    args = parser.parse_args()
    request = json.loads(args.input.read_text(encoding='utf-8'))
    validate_input(request.get('claim'), request.get('evidence'))
    predictor = V6Predictor(args.adapter, args.base_model)
    print(json.dumps(predictor.predict(request['claim'], request['evidence']), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
