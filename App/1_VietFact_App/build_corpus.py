"""Tạo kho nguồn tìm kiếm (data/corpus.json) từ ViWikiFC và ViFactCheck.

Chỉ cần chạy lại khi đổi dữ liệu gốc (cần pandas + pyarrow):
    python demo_backup/build_corpus.py [đường_dẫn_parquet_ViFactCheck]
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote, urlparse

import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
DEFAULT_VFC = Path('E:/VanDe_AI/docs/claude_final/evidence/test-00000-of-00001.parquet')
SITES = {
    'baochinhphu.vn': 'Báo Chính phủ', 'thanhnien.vn': 'Thanh Niên', 'dantri.com.vn': 'Dân trí',
    'baotintuc.vn': 'Báo Tin tức', 'plo.vn': 'Pháp Luật TP.HCM', 'tuoitre.vn': 'Tuổi Trẻ',
    'nld.com.vn': 'Người Lao Động', 'vnexpress.net': 'VnExpress', 'tienphong.vn': 'Tiền Phong',
}
SENT_SPLIT = re.compile(r'(?<=[.!?…])\s+(?=["“(]?[A-ZÀ-ỸĐ0-9])')


def sentences(text):
    text = re.sub(r'\s+', ' ', str(text)).strip()
    return [s.strip() for s in SENT_SPLIT.split(text) if s.strip()]


def wiki_url(title):
    t = str(title).strip()
    t = t[:1].upper() + t[1:]
    return 'https://vi.wikipedia.org/wiki/' + quote(t.replace(' ', '_'))


def main():
    docs = []
    wiki = pd.concat([pd.read_csv(REPO / f'data/raw/{s}.csv') for s in ('train', 'dev', 'test')])
    for i, (ctx, grp) in enumerate(wiki.groupby('context', sort=False)):
        title = str(grp['title'].iloc[0])
        docs.append({'id': f'w{i}', 'kind': 'wiki', 'site': 'Wikipedia tiếng Việt',
                     'title': title[:1].upper() + title[1:], 'topic': 'Bách khoa',
                     'url': wiki_url(title), 'sents': sentences(ctx)})
    vfc_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_VFC
    vfc = pd.read_parquet(vfc_path).drop_duplicates('Url')
    for i, row in enumerate(vfc.itertuples()):
        sents = sentences(row.Context)
        host = urlparse(row.Url).netloc
        lead = re.sub(r'^\(?[\w.À-ỹĐđ]{2,20}\)?\s*[-–]\s*', '', sents[0]) if sents else ''
        docs.append({'id': f'n{i}', 'kind': 'news', 'site': SITES.get(host, host),
                     'title': lead if len(lead) <= 140 else lead[:137].rsplit(' ', 1)[0] + '…',
                     'topic': str(row.Topic), 'url': row.Url, 'sents': sents})
    out = HERE / 'data/corpus.json'
    out.write_text(json.dumps(docs, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print(f'{len(docs)} tài liệu ({sum(d["kind"] == "wiki" for d in docs)} wiki, '
          f'{sum(d["kind"] == "news" for d in docs)} báo) -> {out} ({out.stat().st_size / 1e6:.1f} MB)')


if __name__ == '__main__':
    main()
