"""Nhúng dữ liệu replay + bộ OOD vào một tệp HTML duy nhất (VietFact_Backup.html).

Chỉ dùng thư viện chuẩn. Chạy: python demo_backup/build_backup.py
"""
import datetime
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / 'data'
OUT = HERE / 'VietFact_Backup.html'


def load(name):
    return json.loads((DATA / name).read_text(encoding='utf-8'))


def build():
    audit = load('audit_results.json')
    payload = {
        'built_at': datetime.datetime.now().strftime('%d/%m/%Y %H:%M'),
        'examples': load('demo_examples.json'),
        'audit': {k: audit[k] for k in ('test', 'dev', 'wiki_test', 'vfc_test')},
        'table': load('final_results.json')['table'],
        'corpus': load('corpus.json'),
        'ood': {
            'v2': {'label': 'Bộ OOD v2 · 15 cặp (có lý do)', 'items': load('ood_test_set_v2.json')},
            'v1': {'label': 'Bộ OOD v1 · 12 cặp', 'items': load('ood_test_set_v1.json')},
        },
        'compare': load('comparison_20.json'),
    }
    blob = json.dumps(payload, ensure_ascii=False).replace('</', '<\\/')
    html = (HERE / 'template.html').read_text(encoding='utf-8')
    marker = '/*__DATA__*/null'
    if marker not in html:
        raise SystemExit('template.html thiếu marker dữ liệu')
    OUT.write_text(html.replace(marker, blob), encoding='utf-8')
    return OUT


if __name__ == '__main__':
    print(f'Đã tạo {build()}')
