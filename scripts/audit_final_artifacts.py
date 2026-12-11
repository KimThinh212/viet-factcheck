"""Recompute the final evidence bundle without loading model weights or pickle."""
from pathlib import Path
from collections import Counter
import csv
import hashlib
import json
import struct
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/claude_final/evidence'
LABELS = ['Supports', 'Refutes', 'Not_Enough_Information']


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def metrics(y, pred):
    cm = np.zeros((3, 3), dtype=int)
    np.add.at(cm, (y, pred), 1)
    tp = cm.diagonal()
    precision = tp / cm.sum(axis=0)
    recall = tp / cm.sum(axis=1)
    f1 = 2 * tp / (cm.sum(axis=0) + cm.sum(axis=1))
    return {'n': len(y), 'correct': int(tp.sum()), 'accuracy': float(tp.sum()/len(y)),
            'macro_f1': float(f1.mean()), 'confusion': cm.tolist(),
            'per_label': {l: {'precision': float(precision[i]), 'recall': float(recall[i]),
                             'f1': float(f1[i]), 'support': int(cm[i].sum())}
                          for i, l in enumerate(LABELS)}}


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def main():
    OUT.mkdir(exist_ok=True)
    ck = ROOT / 'outputs/kaggle/v6-final/semviqa_checkpoints'
    data = read_json(ck/'qlora_v6_prepared.json')
    final = read_json(ROOT/'outputs/kaggle/tonghop/final/final_results.json')
    with (ROOT/'data/raw/test.csv').open(encoding='utf-8') as f:
        wiki = list(csv.DictReader(f))
    vfc = pd.read_parquet(OUT/'test-00000-of-00001.parquet')
    y = np.array([LABELS.index(r['gold_label']) for r in wiki] + vfc['labels'].astype(int).tolist())
    dy = np.array([LABELS.index(r['gold_label']) for r in data['dev']])
    test = np.load(ck/'qlora_v6_test_1fwd.npy', allow_pickle=False)
    dev = np.load(ck/'dev_v6_1fwd.npy', allow_pickle=False)
    assert test.shape == (3538, 3) and dev.shape == (600, 3)
    for a in [test, dev]:
        assert np.isfinite(a).all()
        assert np.allclose(np.exp(a).sum(1), 1, atol=1e-6)
    result = {'test': metrics(y, test.argmax(1)), 'dev': metrics(dy, dev.argmax(1)),
              'wiki_test': metrics(y[:2091], test[:2091].argmax(1)),
              'vfc_test': metrics(y[2091:], test[2091:].argmax(1))}
    assert result['test']['confusion'] == final['confusion']['v6']
    for row in final['table']:
        cm = np.array(final['confusion'][row['mô hình']])
        assert round(float(cm.trace()/cm.sum()*100), 2) == row['accuracy']
        assert round(float((2*cm.diagonal()/(cm.sum(0)+cm.sum(1))).mean()*100), 2) == row['macro_F1']
    result['splits'] = {s: {'n': len(data[s]), 'sources': dict(Counter(r['source'] for r in data[s])),
                           'labels': dict(Counter(r['gold_label'] for r in data[s])),
                           'evidence_types': dict(Counter(r.get('ev_type') for r in data[s]))}
                        for s in ['train', 'dev']}
    train_claim = {r['claim'].strip() for r in data['train']}
    dev_claim = {r['claim'].strip() for r in data['dev']}
    test_claim = {r['claim'].strip() for r in wiki} | set(vfc['Statement'].str.strip())
    result['overlap'] = {'exact_claim_train_dev': len(train_claim & dev_claim),
                         'exact_claim_train_test': len(train_claim & test_claim),
                         'exact_claim_dev_test': len(dev_claim & test_claim),
                         'shared_ctx_id_train_dev': len({r['ctx_id'] for r in data['train']} & {r['ctx_id'] for r in data['dev']}),
                         'note': 'Exact string checks only; shared context is not proof of label leakage. No semantic duplicate audit.'}
    result['dev_shared_context_by_source'] = {}
    for source in ['ViWikiFC', 'ViFactCheck']:
        tc = {r['ctx_id'] for r in data['train'] if r['source'] == source}
        dr = [r for r in data['dev'] if r['source'] == source]
        result['dev_shared_context_by_source'][source] = {
            'unique_shared_contexts': len(tc & {r['ctx_id'] for r in dr}),
            'dev_rows_with_train_context': sum(r['ctx_id'] in tc for r in dr)}
    result['eda_rechecked'] = {
        'vfc_test_authors': {str(k): int(v) for k,v in vfc['Author'].value_counts().items()},
        'vfc_test_raw_topics': {str(k): int(v) for k,v in vfc['Topic'].value_counts().items()},
        'vfc_test_context_chars': vfc['Context'].str.len().describe().to_dict(),
        'vfc_test_fraction_context_over_2200_chars': float((vfc['Context'].str.len()>2200).mean()),
        'wiki_test_context_chars': pd.Series([len(r['context']) for r in wiki]).describe().to_dict(),
    }
    result['adapter'] = {}
    for sub in ['checkpoint-550', 'checkpoint-579', 'final_adapter']:
        path = ROOT/'models/checkpoints/v6-final'/sub/'adapter_model.safetensors'
        with path.open('rb') as f:
            hlen = struct.unpack('<Q', f.read(8))[0]
            header = json.loads(f.read(hlen))
        tensors = [v for k,v in header.items() if k != '__metadata__']
        assert max(t['data_offsets'][1] for t in tensors) + hlen + 8 == path.stat().st_size
        result['adapter'][sub] = {'sha256': sha(path), 'bytes': path.stat().st_size,
            'tensors': len(tensors), 'parameters': int(sum(np.prod(t['shape']) for t in tensors)),
            'dtypes': sorted({t['dtype'] for t in tensors})}
    assert result['adapter']['final_adapter']['sha256'] == result['adapter']['checkpoint-579']['sha256']
    # Six deterministic examples: one correct and one error per true label, from wiki test.
    examples = []
    pred = test.argmax(1)
    for label in range(3):
        for correct in [True, False]:
            idx = next(i for i in range(2091) if y[i] == label and bool(pred[i] == y[i]) == correct)
            row = wiki[idx]
            examples.append({'id': f'wiki-test-{idx}', 'mode': 'replay', 'source': 'ViWikiFC',
                'test_index': idx, 'claim': row['claim'], 'context': row['context'],
                'evidence': data['test_wiki']['top1'][idx], 'gold_label': LABELS[int(y[idx])],
                'prediction': LABELS[int(pred[idx])], 'correct': correct,
                'label_scores': {l: float(np.exp(test[idx,j])) for j,l in enumerate(LABELS)},
                'log_scores': test[idx].tolist(), 'url': row['link'],
                'note': 'Saved Kaggle prediction, not a fresh local inference. Selected for illustration, not representative sampling.'})
    (OUT/'demo_examples.json').write_text(json.dumps(examples, ensure_ascii=False, indent=2), encoding='utf-8')
    (OUT/'audit_results.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    files = [ROOT/'docs/TinGiaLLM_HoanChinh.docx', ROOT/'data/raw/test.csv', OUT/'test-00000-of-00001.parquet']
    files += [p for p in [OUT/'vifactcheck_dataset_card.md', OUT/'vifactcheck_split_sizes.json'] if p.exists()]
    files += sorted((ROOT/'outputs/kaggle').rglob('*'))
    files += sorted((ROOT/'models/checkpoints/v6-final/final_adapter').rglob('*'))
    files += sorted((ROOT/'docs/claude_final/source_notebooks').rglob('*'))
    manifest = [{'path': str(p.relative_to(ROOT)).replace('\\','/'), 'bytes': p.stat().st_size, 'sha256': sha(p)}
                for p in files if p.is_file()]
    (OUT/'source_manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({k: result[k] for k in ['test','dev','wiki_test','vfc_test','overlap','dev_shared_context_by_source']},ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
