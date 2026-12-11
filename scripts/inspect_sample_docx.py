import docx

doc = docx.Document(r'E:\ComputerVision\Loi_thuyet_trinh_VisionMamba_KAN.docx')
for style_name in ['Title', 'Subtitle', 'Heading 2', 'Normal']:
    try:
        st = doc.styles[style_name]
        font = st.font
        print(f'Style: {style_name} | Font: {font.name} | Size: {font.size.pt if font.size else None} | Color: {font.color.rgb if font.color else None}')
    except Exception as e:
        print(f'Style {style_name} error: {e}')

sec = doc.sections[0]
print(f'Margins: top={sec.top_margin.inches:.2f}", bottom={sec.bottom_margin.inches:.2f}", left={sec.left_margin.inches:.2f}", right={sec.right_margin.inches:.2f}"')

for i in range(10):
    p = doc.paragraphs[i]
    if p.text.strip():
        print(f'P{i} Style: {p.style.name} | SpaceBefore: {p.paragraph_format.space_before.pt if p.paragraph_format.space_before else None} | SpaceAfter: {p.paragraph_format.space_after.pt if p.paragraph_format.space_after else None} | LineSpacing: {p.paragraph_format.line_spacing}')
