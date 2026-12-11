import json

with open(r'E:\VanDe_AI\scripts\pptx_dump.json', 'r', encoding='utf-8') as f:
    slides = json.load(f)

for s in slides:
    t_preview = ' // '.join(s['texts'][:3]).replace('\n', ' ')
    print(f"Slide {s['slide_number']:02d}: {t_preview[:90]} | Tables: {len(s['tables'])} | Notes chars: {len(s['notes'])}")
