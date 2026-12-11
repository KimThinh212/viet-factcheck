import pptx, json

prs = pptx.Presentation(r'E:\VanDe_AI\docs\HUIT_TinGiaLLM_TienDo.pptx')
slides_info = []

for idx, slide in enumerate(prs.slides):
    s_dict = {
        'slide_number': idx + 1,
        'texts': [],
        'tables': [],
        'notes': ''
    }
    for s in slide.shapes:
        if s.has_text_frame:
            for p in s.text_frame.paragraphs:
                txt = p.text.strip()
                if txt:
                    s_dict['texts'].append(txt)
        elif s.has_table:
            table_rows = []
            for row in s.table.rows:
                table_rows.append([c.text.strip().replace('\n', ' ') for c in row.cells])
            s_dict['tables'].append(table_rows)
            
    if slide.has_notes_slide:
        s_dict['notes'] = slide.notes_slide.notes_text_frame.text.strip()
        
    slides_info.append(s_dict)

with open(r'E:\VanDe_AI\scripts\pptx_dump.json', 'w', encoding='utf-8') as f:
    json.dump(slides_info, f, ensure_ascii=False, indent=2)

print(f'Dumped {len(slides_info)} slides to pptx_dump.json!')
