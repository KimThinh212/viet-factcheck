import pptx
from pptx.dml.color import RGBColor

prs = pptx.Presentation(r'E:\VanDe_AI\docs\TinGiaLLM_Presentation.pptx')
slide = prs.slides[0]
print('=== Slide 1 ===')
for s in slide.shapes:
    print(f'Shape {s.name}, left={s.left.inches:.2f}, top={s.top.inches:.2f}, width={s.width.inches:.2f}, height={s.height.inches:.2f}')
    if s.has_text_frame:
        for p in s.text_frame.paragraphs:
            for r in p.runs:
                font_name = r.font.name
                font_size = r.font.size.pt if r.font.size else None
                try:
                    color = r.font.color.rgb if r.font.color and r.font.color.type == 1 else None
                except:
                    color = None
                print(f'   Run: "{r.text[:40]}", font={font_name}, size={font_size}, color={color}')

slide3 = prs.slides[2]
print('\n=== Slide 3 Shapes ===')
for s in slide3.shapes:
    fill_color = None
    try:
        if s.fill.type == 1:
            fill_color = s.fill.fore_color.rgb
    except:
        pass
    print(f'Shape {s.name}, type={s.shape_type}, left={s.left.inches:.2f}, top={s.top.inches:.2f}, w={s.width.inches:.2f}, h={s.height.inches:.2f}, fill={fill_color}')
