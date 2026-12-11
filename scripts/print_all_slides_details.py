import json

with open(r'E:\VanDe_AI\scripts\pptx_dump.json', 'r', encoding='utf-8') as f:
    slides = json.load(f)

for s in slides:
    print(f"==================================================")
    print(f"SLIDE {s['slide_number']:02d}")
    print("TEXTS:")
    for t in s['texts']:
        print("  - " + t.replace('\n', ' '))
    if s['tables']:
        print("TABLES:")
        for t in s['tables']:
            for row in t:
                print("    [ROW] " + " | ".join(row))
    print("EXISTING NOTES:")
    print(s['notes'])
    print()
