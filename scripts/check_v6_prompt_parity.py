"""Verify prompt parity using the saved tokenizer and original notebook function, on CPU.

Requires tokenizers + jinja2. Does not load or execute whole notebook cells.
"""
from pathlib import Path
import ast
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
# The audit used an isolated tokenizers wheel here, not a global installation.
if (ROOT/'.cache/final-audit-libs/tokenizers').is_dir():
    sys.path.insert(0, str(ROOT/'.cache/final-audit-libs'))
from tokenizers import Tokenizer
from jinja2 import Environment, StrictUndefined
from demo.inference_reference import build_prompt, LABEL_DESC, LETTERS, MAX_EVID_TOKENS


class SavedTokenizer:
    def __init__(self):
        self.path = ROOT/'models/checkpoints/v6-final/final_adapter'
        self.tokenizer = Tokenizer.from_file(str(self.path/'tokenizer.json'))

    def __call__(self, text, add_special_tokens=False):
        return {'input_ids': self.tokenizer.encode(text, add_special_tokens=add_special_tokens).ids}

    def decode(self, ids):
        return self.tokenizer.decode(ids, skip_special_tokens=False)

    def apply_chat_template(self, messages, tokenize=False, add_generation_prompt=True):
        env = Environment(undefined=StrictUndefined)
        def raise_exception(message):
            raise ValueError(message)
        env.globals['raise_exception'] = raise_exception
        return env.from_string((self.path/'chat_template.jinja').read_text(encoding='utf-8')).render(
            messages=messages, tools=None, add_generation_prompt=add_generation_prompt)


def main():
    tok = SavedTokenizer()
    assert [tok(x)['input_ids'] for x in 'ABC'] == [[32], [33], [34]]
    nb = json.loads((ROOT/'docs/claude_final/source_notebooks/v6-final.ipynb').read_text(encoding='utf-8'))
    tree = ast.parse(''.join(nb['cells'][6]['source']))
    func = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'build_prompt_perm')
    scope = {'tok': tok, 'LABEL_DESC': LABEL_DESC, 'LETTERS': LETTERS, 'MAX_EVID_TOKENS': MAX_EVID_TOKENS}
    exec(compile(ast.Module(body=[func],type_ignores=[]),'notebook_prompt','exec'), scope)
    examples = json.loads((ROOT/'docs/claude_final/evidence/demo_examples.json').read_text(encoding='utf-8'))
    for row in examples:
        prompt, _, _ = build_prompt(tok,row['claim'],row['evidence'])
        assert prompt == scope['build_prompt_perm'](row['claim'],row['evidence'],(0,1,2))
        assert prompt.endswith('<|im_start|>assistant\n')
    _, used, truncated = build_prompt(tok, 'Ví dụ', 'Bằng chứng thử nghiệm. '*1000)
    assert truncated and len(tok(used)['input_ids']) <= 600
    print('PASS: label token IDs, six exact notebook prompts, assistant prefix, 600-token truncation.')


if __name__ == '__main__':
    main()
