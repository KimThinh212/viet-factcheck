"""Build the final evidence-based HUIT report without modifying its source DOCX.

Run with the task's bundled-runtime-derived Python environment. Then update fields
and export through tmp/report_final/word_export.ps1 before visual QA.
"""
from pathlib import Path
from copy import deepcopy
import json,hashlib,zipfile
from docx import Document
from docx.shared import Cm,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'docs/TinGiaLLM_HoanChinh.docx'
OUTPUT=ROOT/'docs/TinGiaLLM_final.docx'
FIG=ROOT/'docs/figures'
EVID=ROOT/'docs/claude_final/evidence'
AUDIT=json.loads((EVID/'audit_results.json').read_text(encoding='utf-8'))
RESULTS=json.loads((ROOT/'outputs/kaggle/tonghop/final/final_results.json').read_text(encoding='utf-8'))
EXAMPLES=json.loads((EVID/'demo_examples.json').read_text(encoding='utf-8'))
RUN=json.loads((EVID/'final_report_demo_run.json').read_text(encoding='utf-8'))
SOURCE_HASH='7311f20d6643c873f5615c399d846b8b5a209c012ab5918b3a519ec240b03163'
assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SOURCE_HASH
doc=Document(SOURCE)
body=doc.element.body
original=list(body)
front_section=deepcopy(original[211])
end_section=deepcopy(original[-1])
def replace_block(i,text):
 from docx.text.paragraph import Paragraph
 p=Paragraph(original[i],doc)
 props=deepcopy(p.runs[0]._r.rPr) if p.runs and p.runs[0]._r.rPr is not None else None
 p.clear();r=p.add_run(text)
 if props is not None:r._r.insert(0,props)
 return p

replace_block(39,'•  2. Tính trung thực dữ liệu: Các chỉ số Accuracy và Macro-F1 của mô hình v6 được đối chiếu từ dự đoán lưu trên ViWikiFC và ViFactCheck. Báo cáo phân biệt kết quả đã tính lại, thông tin từ log và phần chưa đo; không xem độ chính xác nhãn là Strict FEVER Score, không tuyên bố đã thực nghiệm trên ReINTEL khi chưa có đầu ra tương ứng.')
replace_block(40,'•  3. Trích dẫn học thuật: Các phương pháp và bộ dữ liệu sử dụng trong báo cáo được dẫn nguồn. Kết quả công bố của nghiên cứu khác được tách khỏi thực nghiệm của nhóm; những giao thức đánh giá khác nhau không được dùng để kết luận trực tiếp mô hình nào vượt trội.')
replace_block(48,'Nhóm chúng em xin chân thành cảm ơn Thầy TS. Trần Khải Thiện, giảng viên phụ trách học phần, đã hướng dẫn và góp ý về cách xác định bài toán, lựa chọn phương pháp và trình bày kết quả nghiên cứu. Những kiến thức và định hướng chuyên môn từ học phần giúp nhóm triển khai mô hình kiểm chứng thông tin tiếng Việt, đối chiếu bằng chứng thực nghiệm và nhận diện các giới hạn của hệ thống.')
from docx.table import Table
assignment=Table(original[87],doc)
assignments=[
 'Xác định bài toán, mục tiêu và phạm vi; phân biệt phát hiện tin giả với kiểm chứng claim theo evidence; khảo sát công trình liên quan và thiết kế giao thức so sánh.',
 'Khảo sát ViWikiFC và ViFactCheck; tổng hợp schema, cách chia tập, EDA và bảng kết quả; đối chiếu nguồn số liệu, hình ảnh và tài liệu tham khảo.',
 'Triển khai pipeline Qwen2.5-7B + QLoRA v6, lựa chọn evidence theo miền; tích hợp FastAPI, giao diện demo và Remote GPU; tổng hợp, kiểm tra báo cáo.'
]
for row,text in zip(assignment.rows[1:],assignments):
 cell=row.cells[-1];cell.text=text
 for p in cell.paragraphs:
  for run in p.runs:run.font.name='Times New Roman';run.font.size=Pt(12)
for i in (39,40):
 from docx.text.paragraph import Paragraph
 for run in Paragraph(original[i],doc).runs:run.font.bold=False
# Retain both covers and all required source front matter through the assignment table.
for e in list(body)[88:]:body.remove(e)
body.append(end_section)

def font(run,size=13,bold=False,italic=False):
 run.font.name='Times New Roman';run.font.size=Pt(size);run.font.bold=bold;run.font.italic=italic;run.font.color.rgb=RGBColor(0,0,0)
 rpr=run._r.get_or_add_rPr();rf=rpr.find(qn('w:rFonts'))
 if rf is not None:
  for k in ('ascii','hAnsi','eastAsia','cs'):rf.set(qn('w:'+k),'Times New Roman')
 return run
def style(name,size=13,bold=False):
 s=doc.styles[name] if name in doc.styles else doc.styles.add_style(name,WD_STYLE_TYPE.PARAGRAPH)
 s.font.name='Times New Roman';s.font.size=Pt(size);s.font.bold=bold;s.font.color.rgb=RGBColor(0,0,0)
 return s
for name in ['BaoCaoBody','BaoCaoNote','HinhBaoCao','BangBaoCao','BaoCaoCode','BaoCaoFront','TOC 1','TOC 2','TOC 3','Table of Figures']:
 style(name,11.5 if name in ['BaoCaoNote','HinhBaoCao','BangBaoCao','TOC 1','TOC 2','TOC 3','Table of Figures'] else 13)
style('BaoCaoFront',14,True)
for name in ['TOC 1','TOC 2','TOC 3','Table of Figures']:
 s=doc.styles[name];s.paragraph_format.space_after=Pt(3);s.paragraph_format.line_spacing=1.05
 s.paragraph_format.first_line_indent=Cm(0)
 s.paragraph_format.keep_with_next=False
for n in ['HinhBaoCao','BangBaoCao']:
 doc.styles[n].paragraph_format.space_before=Pt(4);doc.styles[n].paragraph_format.space_after=Pt(6)
 doc.styles[n].paragraph_format.line_spacing=1.05

headings=[];captions=[]
def p(text='',note=False):
 pp=doc.add_paragraph(style='BaoCaoNote' if note else 'BaoCaoBody')
 pp.alignment=WD_ALIGN_PARAGRAPH.LEFT if note else WD_ALIGN_PARAGRAPH.JUSTIFY
 pf=pp.paragraph_format;pf.first_line_indent=Cm(0 if note else 1.27);pf.line_spacing=1.15 if note else 1.3;pf.space_after=Pt(6);pf.widow_control=True
 font(pp.add_run(text),11 if note else 13,italic=note)
 return pp
def h(text,level=2,newpage=False):
 pp=doc.add_paragraph(style=f'Heading {level}');pp.alignment=WD_ALIGN_PARAGRAPH.CENTER if level==1 else WD_ALIGN_PARAGRAPH.LEFT
 pf=pp.paragraph_format;pf.first_line_indent=Cm(0);pf.left_indent=Cm(0);pf.line_spacing=1.15;pf.space_before=Pt(12 if level==1 else 8);pf.space_after=Pt(6);pf.keep_with_next=True;pf.page_break_before=newpage
 for el in pp._p.xpath('./w:pPr/w:numPr'):el.getparent().remove(el)
 font(pp.add_run(text),14 if level==1 else 13,bold=True);headings.append(text);return pp
def chapter(n,title):return h(f'CHƯƠNG {n}: {title.upper()}',1,True)
def front(text):
 pp=doc.add_paragraph(style='BaoCaoFront');pp.alignment=WD_ALIGN_PARAGRAPH.CENTER
 pp.paragraph_format.page_break_before=True;pp.paragraph_format.space_after=Pt(12);pp.paragraph_format.keep_with_next=True
 font(pp.add_run(text),14,True);return pp
def field(pp,code):
 r=pp.add_run();b=OxmlElement('w:fldChar');b.set(qn('w:fldCharType'),'begin');r._r.append(b)
 instr=OxmlElement('w:instrText');instr.set(qn('xml:space'),'preserve');instr.text=' '+code+' ';r._r.append(instr)
 s=OxmlElement('w:fldChar');s.set(qn('w:fldCharType'),'separate');r._r.append(s)
 font(pp.add_run('Cập nhật trường trong Microsoft Word'),11.5)
 e=OxmlElement('w:fldChar');e.set(qn('w:fldCharType'),'end');pp.add_run()._r.append(e)
def caption(text,kind):
 pp=doc.add_paragraph(style='HinhBaoCao' if kind=='figure' else 'BangBaoCao');pp.alignment=WD_ALIGN_PARAGRAPH.CENTER;pp.paragraph_format.keep_with_next=kind=='table'
 font(pp.add_run(text),11.5,italic=True);captions.append({'kind':kind,'text':text});return pp
def table(title,headers,rows,widths=None,source=None):
 if title:caption(title,'table')
 t=doc.add_table(rows=1,cols=len(headers));t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.autofit=False
 widths=widths or [16/len(headers)]*len(headers)
 for col,w in zip(t.columns,widths):col.width=Cm(w)
 for cell,head,w in zip(t.rows[0].cells,headers,widths):cell.text=str(head);cell.width=Cm(w)
 for row in rows:
  for cell,v,w in zip(t.add_row().cells,row,widths):cell.text=str(v);cell.width=Cm(w)
 pr=t._tbl.tblPr
 borders=OxmlElement('w:tblBorders')
 for side in ['top','left','bottom','right','insideH','insideV']:
  b=OxmlElement('w:'+side);b.set(qn('w:val'),'single');b.set(qn('w:sz'),'4');b.set(qn('w:color'),'B8B8B8');borders.append(b)
 pr.append(borders)
 margins=OxmlElement('w:tblCellMar')
 for side,v in [('top',75),('bottom',75),('left',85),('right',85)]:
  m=OxmlElement('w:'+side);m.set(qn('w:w'),str(v));m.set(qn('w:type'),'dxa');margins.append(m)
 pr.append(margins)
 for i,row in enumerate(t.rows):
  trPr=row._tr.get_or_add_trPr();nosplit=OxmlElement('w:cantSplit');trPr.append(nosplit)
  if i==0:rep=OxmlElement('w:tblHeader');trPr.append(rep)
  for j,c in enumerate(row.cells):
   c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
   if i==0:
    shd=OxmlElement('w:shd');shd.set(qn('w:fill'),'E7EDF3');c._tc.get_or_add_tcPr().append(shd)
   for pp in c.paragraphs:
    pp.alignment=WD_ALIGN_PARAGRAPH.LEFT if (j==0 or len(str(c.text))>25) else WD_ALIGN_PARAGRAPH.CENTER
    pf=pp.paragraph_format;pf.first_line_indent=Cm(0);pf.space_before=Pt(0);pf.space_after=Pt(2);pf.line_spacing=1.05;pf.keep_with_next=(i < len(t.rows)-1 if len(t.rows)<=7 else i==0)
    for rr in pp.runs:font(rr,11.5,bold=i==0)
 if source:p('Nguồn: '+source,True)
 else:p('',True)
 return t
def figure(name,title,width=15.7,source=None):
 from PIL import Image
 iw,ih=Image.open(FIG/name).size
 width=min(width,20.0*iw/ih)
 pp=doc.add_paragraph();pp.alignment=WD_ALIGN_PARAGRAPH.CENTER;pp.paragraph_format.space_after=Pt(2);pp.paragraph_format.keep_with_next=True
 pp.add_run().add_picture(str(FIG/name),width=Cm(width))
 pic=pp._p.xpath('.//wp:docPr')
 if pic:pic[0].set('descr',title)
 caption(title,'figure')
 if source:p('Nguồn: '+source,True)
def code(text):
 pp=doc.add_paragraph(style='BaoCaoCode');pf=pp.paragraph_format;pf.first_line_indent=Cm(0);pf.space_before=Pt(3);pf.space_after=Pt(6);pf.line_spacing=1.1
 font(pp.add_run(text),11);return pp
def pct(x):return f'{x*100:.2f}'.replace('.',',')
def num(x):return f'{x:,}'.replace(',','.')
def dec(x):return f'{x:.2f}'.replace('.',',')
short={'Supports':'Supports','Refutes':'Refutes','Not_Enough_Information':'NEI'}

front('TÓM TẮT BÁO CÁO')
p('Đồ án nghiên cứu kiểm chứng phát biểu tiếng Việt theo bằng chứng được cung cấp. Hệ thống phân loại mỗi cặp claim–evidence vào một trong ba nhãn Supports, Refutes hoặc Not_Enough_Information. Phạm vi này cho phép kiểm tra mức độ nhất quán giữa phát biểu và bằng chứng, nhưng không tự xác nhận độ tin cậy của nguồn hay tính đúng sai của mọi thông tin trên Internet.')
p('Cấu hình final sử dụng mô hình đơn Qwen2.5-7B-Instruct với adapter v6, tinh chỉnh bằng QLoRA trên mô hình nền lượng tử hóa 4-bit NF4. Phương pháp lựa chọn evidence phụ thuộc miền: ViWikiFC xếp hạng câu trong context đã biết bằng BM25 kết hợp BGE-M3 và chọn top 1 theo dev; ViFactCheck dùng evidence cache của pipeline trước. Sau khi giới hạn evidence ở 600 token, mô hình thực hiện một lượt forward và chấm điểm ba token A, B, C.')
p('Trên 3.538 mẫu test gộp, v6 dự đoán đúng 3.022 mẫu, đạt Accuracy 85,42% và Macro-F1 85,38%. Accuracy trên ViWikiFC và ViFactCheck lần lượt là 83,69% và 87,91%. Đây là độ chính xác nhãn trong điều kiện evidence của thí nghiệm, không phải Strict FEVER Score. So với v5_noaug, chênh lệch tổng Accuracy là khoảng 0,37 điểm phần trăm; kiểm định McNemar chưa cho thấy khác biệt có ý nghĩa thống kê ở mức 5%.')
p('Bản hoàn thiện bổ sung ứng dụng FastAPI và giao diện VietFact, ba chế độ replay, live, remote, cùng ảnh chụp từ trình duyệt. Ngày 27/11/2026, bốn ca nhập mới đã chạy qua Remote GPU và sáu ca Kaggle được chạy lại để đối chiếu. Phần so sánh ChatGPT Web đã có giao thức và dữ liệu đầu vào; kết quả ChatGPT Web chưa được đo, theo xác nhận của người thực hiện.')
p('Những giới hạn chính gồm dev có nhiều context dùng chung với train, thiết kế v6 đã tham khảo phân tích test của phiên bản trước, thiếu cache evidence test ViFactCheck và chưa khóa đầy đủ môi trường GPU. Báo cáo đề xuất đánh giá trên holdout độc lập theo tài liệu, hiệu chỉnh score và khảo sát truy xuất cho dữ liệu mới trước khi mở rộng phạm vi ứng dụng.')
p('Bản cập nhật nội dung và kiểm tra demo: 27/11/2026. Thông tin cá nhân và mốc tháng 09/2026 trên bìa được giữ theo tài liệu gốc.',True)

front('MỤC LỤC')
field(doc.add_paragraph(),'TOC \\o "1-2" \\t "BaoCaoFront,1" \\h \\z')
front('DANH MỤC CÁC KÝ HIỆU VÀ CHỮ VIẾT TẮT')
table(None,['Ký hiệu','Ý nghĩa'],[
 ('Claim','Phát biểu cần kiểm chứng'),('Evidence','Bằng chứng dùng để đối chiếu claim'),('Context','Ngữ cảnh nguồn chứa các câu có thể làm evidence'),('Supports / S','Bằng chứng ủng hộ phát biểu'),('Refutes / R','Bằng chứng mâu thuẫn với phát biểu'),('NEI','Not_Enough_Information; chưa đủ thông tin'),('LLM','Large Language Model; mô hình ngôn ngữ lớn'),('LoRA','Low-Rank Adaptation; cập nhật trọng số hạng thấp'),('QLoRA / NF4','Tinh chỉnh LoRA trên base lượng tử hóa / NormalFloat 4-bit'),('BM25 / BGE-M3','Truy xuất từ vựng / mô hình biểu diễn ngữ nghĩa đa ngôn ngữ'),('Accuracy / Macro-F1','Tỷ lệ nhãn đúng / trung bình F1 không trọng số ba lớp'),('Dev / Test','Tập phát triển để chọn cấu hình / tập kiểm thử'),('API / REST / JSON','Giao diện lập trình / kiểu kiến trúc API / định dạng trao đổi dữ liệu'),('GPU / CUDA / VRAM','Bộ xử lý đồ họa / nền tảng tính toán NVIDIA / bộ nhớ GPU'),('RAG / SER / TVC','Tăng cường bằng truy xuất / truy xuất ngữ nghĩa / phân loại hai bước'),('p50 / p95','Phân vị 50% / 95% của các phép đo độ trễ'),('A / B / C','Token đáp án cố định khi suy luận, ứng với S / R / NEI')],[3.4,12.6])
front('DANH MỤC HÌNH ẢNH')
field(doc.add_paragraph(),'TOC \\t "HinhBaoCao,1" \\h \\z')
front('DANH MỤC BẢNG BIỂU')
field(doc.add_paragraph(),'TOC \\t "BangBaoCao,1" \\h \\z')
# End preliminary section using the source's lower-Roman section properties.
body.insert(len(body)-1,front_section)

chapter(1,'Mở đầu')
h('1.1. Bối cảnh và bài toán nghiên cứu')
p('Thông tin tiếng Việt trên các trang bách khoa, báo điện tử và nền tảng trực tuyến thường chứa nhiều phát biểu cần được đối chiếu với nguồn. Một văn bản có cách diễn đạt tự nhiên vẫn có thể sai ở con số, thực thể, thời điểm hoặc quan hệ nhân quả. Vì vậy, đánh giá độ trôi chảy của văn bản không đủ để xác nhận nội dung của nó.')
p('Đồ án tập trung vào fact verification: nhận một phát biểu và bằng chứng, sau đó xác định bằng chứng có ủng hộ, bác bỏ hay chưa đủ để kết luận. Lựa chọn này phù hợp với các dữ liệu có cặp claim–evidence và nhãn chuẩn, đồng thời giúp tổ chức một quy trình đánh giá có thể kiểm tra lại. Hệ thống VietFact là bản trình diễn của mô hình v6 trong phạm vi đó.')
h('1.2. Phân biệt phát hiện tin giả và kiểm chứng theo bằng chứng')
p('Phát hiện tin giả có thể dùng nhiều tín hiệu như phong cách viết, tác giả, lịch sử lan truyền hoặc đặc trưng mạng xã hội. Kiểm chứng theo bằng chứng đặt câu hỏi hẹp hơn: thông tin đầu vào có đủ xác nhận hoặc mâu thuẫn với phát biểu hay không. Do đó, một nhãn Refutes trong đồ án phản ánh quan hệ với evidence đã cho; nó không tự chứng minh ý định lừa dối của người viết.')
table('Bảng 1.1: Phạm vi phân loại và cách đọc ba nhãn',['Nhãn','Điều kiện diễn giải','Giới hạn'],[
 ('Supports','Evidence xác nhận chi tiết cần thiết trong claim.','Không tự xác thực độ tin cậy của evidence.'),('Refutes','Evidence mâu thuẫn rõ với nội dung claim.','Cần cùng đối tượng, thời điểm và đơn vị đối chiếu.'),('Not_Enough_Information','Evidence chưa đủ để xác nhận hoặc phản bác.','Thiếu bằng chứng không đồng nghĩa với tin giả.')],[3.5,6.4,6.1],source='Định nghĩa nhiệm vụ trong prompt v6 và giao diện demo; quy ước nhãn được dùng xuyên suốt báo cáo.')
h('1.3. Mục tiêu và câu hỏi nghiên cứu')
p('Mục tiêu thứ nhất là xây dựng bộ phân loại tiếng Việt dựa trên Qwen2.5-7B-Instruct, với chi phí tinh chỉnh phù hợp bằng QLoRA. Mục tiêu thứ hai là khảo sát tác động của cách chuẩn bị evidence giữa miền Wikipedia và miền tin tức. Mục tiêu thứ ba là chuyển adapter đã có thành ứng dụng có API rõ ràng, hiển thị được cả dự đoán đúng, dự đoán sai và trạng thái chưa sẵn sàng.')
p('Các câu hỏi nghiên cứu gồm: cấu hình v6 đạt mức độ chính xác nhãn nào trên từng miền; thay đổi evidence mang lại đánh đổi gì giữa hai miền; lớp NEI còn gặp những lỗi nào; và các điểm số thực nghiệm có thể chuyển thành giao diện trình diễn với mức độ tái lập nào. Bảng phiên bản được dùng để mô tả kết quả, không được xem như một ablation chỉ thay đổi duy nhất một yếu tố.')
h('1.4. Đối tượng và phạm vi')
p('Dữ liệu định lượng chính là ViWikiFC và ViFactCheck. Train v6 gồm 9.261 hàng, dev nội bộ gồm 600 hàng, test gộp gồm 3.538 hàng. Suy luận demo nhận claim và evidence do người dùng cung cấp; chưa có crawler, chỉ mục tìm kiếm toàn corpus hoặc truy xuất web trong đường API đang triển khai.')
p('Những mô tả SER, TVC, RRF và reranker trong tài liệu trước được xem là khảo sát hoặc thiết kế lịch sử. Pipeline final được mô tả lại từ notebook và mã suy luận hiện có, sử dụng một forward với ba token đáp án. Không giữ lại các số liệu lịch sử chưa tìm thấy artifact tương ứng như một thành tích đã được kiểm chứng của v6.')
h('1.5. Đóng góp và cấu trúc báo cáo')
p('Đóng góp có bằng chứng gồm bộ đối chiếu số liệu và confusion matrix, adapter v6 với cấu hình suy luận xác định, phân tích theo miền và theo nhãn, cùng ứng dụng FastAPI có ba chế độ vận hành. Bộ ví dụ có cả trường hợp sai giúp thảo luận ảnh hưởng của evidence và giới hạn của score chưa hiệu chỉnh. Việc kiểm thử Remote GPU bổ sung bằng chứng chạy ứng dụng, tách biệt với phép tính lại benchmark từ tệp dự đoán.')
p('Báo cáo gồm tám chương: mở đầu; cơ sở lý thuyết; dữ liệu và giao thức; phương pháp v6; thực nghiệm; hệ thống demo và API; giao thức so sánh ChatGPT Web; kết luận và hướng phát triển. Các bảng và hình đều ghi nguồn dữ liệu hoặc cách tạo, giúp người đọc lần lại bằng chứng của từng kết luận.')

chapter(2,'Cơ sở lý thuyết và công trình liên quan')
h('2.1. Kiểm chứng phát biểu và giao thức FEVER')
p('Bài toán FEVER tổ chức việc xác minh phát biểu bằng nhãn và bằng chứng nguồn [1]. Khi đánh giá phân loại nhãn, một mẫu được tính đúng nếu nhãn dự đoán khớp nhãn chuẩn. Giao thức yêu cầu đồng thời nhãn và tập bằng chứng có điều kiện chặt hơn. Vì vậy, độ chính xác nhãn và điểm đánh giá toàn trình theo FEVER phải được báo cáo riêng.')
p('Trong đồ án, ma trận nhầm lẫn v6 được tính từ ba nhãn. Việc evidence đầu vào được chuẩn bị bằng top 1 hoặc cache không làm phép đo này tự trở thành Strict FEVER. Khi trích số liệu của SemViQA, báo cáo giữ nguyên tên strict accuracy của công bố và không xếp chung với label accuracy của v6 để tuyên bố hơn kém.')
h('2.2. Truy xuất từ vựng và biểu diễn ngữ nghĩa')
p('BM25 xếp hạng văn bản dựa trên các từ truy vấn, có cơ chế điều chỉnh tần suất xuất hiện và độ dài văn bản [2]. Với tiếng Việt, bước phân đoạn từ giúp biểu diễn các đơn vị nhiều âm tiết nhất quán hơn. Trong notebook v6, PyVi được dùng trước BM25Okapi; đối tượng xếp hạng là các câu thuộc context của chính mẫu đang xét.')
p('BGE-M3 cung cấp biểu diễn cho truy xuất đa ngôn ngữ [3]. Nhánh dense trong v6 bổ sung thông tin ngữ nghĩa cho nhánh BM25. Điểm hai nhánh được chuẩn hóa min-max trong tập câu ứng viên rồi cộng với trọng số 0,5 và 0,5. Đây là tổ hợp điểm đã chuẩn hóa, không phải Reciprocal Rank Fusion. Việc kết hợp không bảo đảm câu đứng đầu chứa toàn bộ chi tiết cần thiết cho suy luận.')
code('s(c, q) = 0,5 × BM25_norm(c, q) + 0,5 × dense_norm(c, q)')
h('2.3. Qwen và tinh chỉnh hạng thấp')
p('Qwen2.5-7B-Instruct là mô hình ngôn ngữ nhân quả được phát hành với tokenizer và chat template tương ứng [4]. Đồ án sử dụng mô hình này làm base, gắn adapter v6 thay vì thêm một classification head riêng. Dự đoán được suy ra từ logits token ở cuối prompt, nên lớp mô hình cần dùng là AutoModelForCausalLM.')
p('LoRA giữ trọng số nền và học phần cập nhật hạng thấp, thường được viết dưới dạng ΔW = BA, với hạng r nhỏ hơn kích thước ma trận gốc [5]. Cách này giảm số tham số phải tối ưu cho tác vụ. QLoRA tiếp tục giảm yêu cầu bộ nhớ bằng cách lượng tử hóa base, đồng thời huấn luyện adapter; NF4, double quantization và paged optimizer là các thành phần của phương pháp [6].')
p('Cấu hình v6 dùng r = 16, alpha = 32 và dropout = 0,05. NF4 4-bit áp dụng khi nạp base, không có nghĩa toàn bộ adapter được lưu dưới dạng 4-bit. Kiểm tra artifact cho thấy final adapter chứa 392 tensor F32 và 40.370.176 tham số. Base cùng tokenizer vẫn là các phụ thuộc cần thiết khi triển khai.')
h('2.4. Chấm điểm token và giới hạn của score')
p('Trong suy luận, A ánh xạ tới Supports, B tới Refutes, C tới Not_Enough_Information. Mô hình lấy ba logits tương ứng tại vị trí cuối của prompt. Softmax chỉ được tính trên ba giá trị này; nhãn là phần tử có score lớn nhất. Khi lưu ở dạng log-score, cần lấy hàm mũ hoặc softmax thích hợp trước khi trình bày tỷ lệ phần trăm.')
code('s_j = exp(z_j − max(z)) / Σ_k exp(z_k − max(z)),  j, k ∈ {A, B, C}\nNhãn dự đoán = argmax_j s_j')
p('Score biểu thị mức ưu tiên tương đối của ba đáp án trong mô hình tại đầu vào đang xét. Vì chưa có bước calibration, giá trị 0,95 không được diễn giải thành xác suất 95% rằng thông tin đúng trong thế giới thực. Demo không sinh giải thích bằng LLM; các mô tả “ủng hộ”, “bác bỏ” và “chưa đủ thông tin” trên màn hình là văn bản giao diện theo nhãn.')
h('2.5. Thước đo và kiểm định')
p('Accuracy bằng số mẫu dự đoán đúng chia cho tổng số mẫu. Với mỗi nhãn, precision là tỷ lệ đúng trong các dự đoán mang nhãn đó, recall là tỷ lệ tìm đúng trong các mẫu thực sự thuộc nhãn đó, và F1 là trung bình điều hòa của precision và recall. Macro-F1 là trung bình không trọng số của ba F1 theo nhãn; không thay bằng F1 tính từ precision và recall trung bình.')
code('Accuracy = số dự đoán đúng / N\nF1_j = 2 × Precision_j × Recall_j / (Precision_j + Recall_j)\nMacro-F1 = (F1_Supports + F1_Refutes + F1_NEI) / 3')
p('Kiểm định McNemar xét các mẫu mà hai mô hình có kết quả đúng/sai bất đồng, phù hợp cho so sánh theo cặp trên cùng tập test. Báo cáo sử dụng p-value exact hai phía được notebook tổng hợp lưu lại. p > 0,05 chỉ cho biết chưa đủ bằng chứng về khác biệt theo phép kiểm định và ngưỡng đã chọn; nó không chứng minh hai mô hình tương đương. Các p-value được làm tròn và các phép so sánh nhiều cặp chưa có hiệu chỉnh multiplicity.')
h('2.6. Nghiên cứu liên quan và nguyên tắc đối sánh')
p('ViFactCheck do Tran Thai Hoa, Tran Quang Duy, Khanh Quoc Tran và Kiet Van Nguyen công bố, được chấp nhận tại AAAI 2025; mã bài đúng là arXiv:2412.15308 [7]. Bộ dữ liệu cung cấp các cặp claim–evidence từ nhiều miền tin tức tiếng Việt. Khi sử dụng bài báo, báo cáo tách số liệu gốc của tác giả khỏi số liệu mô hình v6 do nhóm thực nghiệm.')
p('SemViQA của Dien X. Tran, Nam V. Nguyen, Thanh T. Tran, Anh T. Hoang, Tai V. Duong, Di T. Le và Phuc-Lu Le có mã arXiv:2503.00955 [8]. Công trình mô tả SER và TVC, công bố strict accuracy 78,97% trên ISE-DSC01 và 80,82% trên ViWikiFC. Các con số này là kết quả theo protocol của công bố, không phải baseline chạy lại trong đồ án.')
table('Bảng 2.1: Phạm vi sử dụng kết quả của các công trình',['Nguồn','Phạm vi được sử dụng','Cách đối chiếu với v6'],[
 ('FEVER [1]','Định nghĩa bài toán và yêu cầu bằng chứng.','Phân biệt nhãn đúng với đánh giá toàn trình.'),('ViFactCheck [7, 9]','Nguồn dữ liệu, schema và thông tin công bố.','Không dùng gold evidence mới thay cache để gọi là tái tạo v6.'),('SemViQA [8]','Khảo sát SER/TVC và strict accuracy đã công bố.','Không so số học trực tiếp với label accuracy 85,42%.'),('Qwen, LoRA, QLoRA [4–6]','Cơ sở mô hình và phương pháp tinh chỉnh.','Cấu hình thực tế của v6 phải lấy từ artifact và notebook.')],[3.1,6.4,6.5],source='Các nguồn [1], [4]–[9], kiểm tra định danh ngày 27/11/2026.')
p('Các mốc cũ như 46,52%, Macro-F1 83,85%, Hits@5 92,40% hoặc MRR 0,824 không được đưa vào bảng kết quả final vì chưa tìm thấy đầu ra tương ứng trong bộ tệp đã đối chiếu. Điều này là giới hạn bằng chứng của báo cáo hiện tại, không phải kết luận rằng các phép đo lịch sử không từng tồn tại.')

chapter(3,'Dữ liệu thực nghiệm và giao thức đánh giá')
h('3.1. Nguồn dữ liệu và schema')
p('ViWikiFC trong workspace có các trường claim, context, evidence và gold_label. ViFactCheck có Statement, Context, Evidence, labels cùng thông tin Topic, Author và Url. Sau chuẩn hóa, hai miền được quy về cùng ba nhãn. Thứ tự số dùng trong các mảng đánh giá là 0 = Supports, 1 = Refutes, 2 = Not_Enough_Information.')
table('Bảng 3.1: Quy mô các tập gốc và tập sử dụng trong v6',['Tập dữ liệu','Train','Dev','Test','Ghi chú'],[
 ('ViWikiFC gốc local','16.738','2.090','2.091','Tệp CSV raw trong workspace.'),('ViFactCheck official','5.062','723','1.447','Snapshot split size; tổng 7.232.'),('v6 từ ViWikiFC','4.500','300','2.091','Lấy mẫu và chuẩn bị evidence theo notebook.'),('v6 từ ViFactCheck','4.761','300','1.447','Chưa đủ provenance lựa chọn toàn bộ train.'),('v6 gộp','9.261','600','3.538','Dev nội bộ khác official dev.')],[4.0,1.7,1.5,1.7,7.1],source='audit_results.json; vifactcheck_split_sizes.json; dữ liệu raw ViWikiFC. Số official ViFactCheck là 5.062/723/1.447, thay cho split cũ.')
p('Không đồng nhất 4.761 hàng ViFactCheck được dùng khi huấn luyện v6 với toàn bộ 5.062 hàng official train. Bộ tệp hiện có chưa giải thích đầy đủ nguồn upstream của thao tác chọn mẫu này. Dev nội bộ 600 mẫu gồm mỗi nguồn 300 và mỗi nhãn tổng 200; không phải toàn bộ tập dev official của hai bộ dữ liệu.')
h('3.2. Chuẩn hóa và thứ tự dữ liệu')
p('Các trường được đưa về claim, evidence, nguồn dữ liệu và nhãn canonical. Việc tái tính metric phải giữ đúng thứ tự test: 2.091 hàng ViWikiFC đứng trước, tiếp đến 1.447 hàng ViFactCheck. Không được xáo trộn độc lập mảng score và nhãn, vì điều đó làm sai phép ghép cặp dù tổng số mẫu vẫn khớp.')
p('Đối chiếu hiện có sử dụng tệp dự đoán v6, nhãn ViWikiFC trong CSV và snapshot test ViFactCheck ở định dạng parquet. Snapshot mới hỗ trợ kiểm lại nhãn và số đếm, nhưng không chứng minh dataset revision tại thời điểm train giống hệt, do notebook không khóa revision. Nguồn và hash được lưu trong bộ evidence của lần audit.')
h('3.3. Phân bố nhãn và nguồn evidence')
table('Bảng 3.2: Nhãn và evidence trong tập train v6',['Thành phần','Số hàng','Diễn giải'],[
 ('Supports / Refutes / NEI','3.151 / 3.058 / 3.052','Tổng 9.261 hàng train.'),('Wiki gold','2.888','64,18% trong 4.500 hàng Wiki train.'),('Wiki top 1','1.612','35,82% trong 4.500 hàng Wiki train.'),('ViFactCheck retrieved','3.383','Giữ evidence cũ của pipeline upstream.'),('ViFactCheck gold','1.378','Evidence gold trong phần train VFC.')],[4.4,3.8,7.8],source='audit_results.json.splits.train; notebook v6-final. Tỷ lệ thực tế khác xác suất chọn gold 60% vì có bước quay về gold khi coverage không đạt.')
figure('eda_test_labels_v6.png','Hình 3.1: Phân bố ba nhãn trên hai miền test',source='Support theo nhãn trong audit_results.json; 2.091 Wiki và 1.447 VFC; biểu đồ 300 DPI.')
p('Test gộp có 1.216 mẫu Supports, 1.174 Refutes và 1.148 NEI. Các lớp có quy mô tương đối gần nhau, nhưng số lượng mẫu giữa hai miền khác nhau. Accuracy gộp do đó được tính trên toàn bộ 3.538 mẫu, không phải trung bình đơn giản của hai Accuracy theo miền.')
h('3.4. Độ dài ngữ cảnh và phân bố nguồn')
table('Bảng 3.3: Thống kê độ dài context trên test',['Thống kê ký tự','ViWikiFC','ViFactCheck'],[
 ('Số mẫu','2.091','1.447'),('Trung bình','718,87','3.164,48'),('Trung vị','636','2.824'),('Q1 / Q3','421,5 / 925','1.979 / 3.950,5'),('Nhỏ nhất / Lớn nhất','134 / 2.385','314 / 16.403')],[6.4,4.8,4.8],source='audit_results.json.eda_rechecked. Độ dài ký tự không tương đương số token Qwen.')
figure('eda_context_lengths.png','Hình 3.2: Tóm tắt độ dài context theo miền',source='Các phân vị trong audit_results.json; râu biểu đồ là min/max, không phải quy tắc 1,5 IQR; 300 DPI.')
p('ViFactCheck có context dài hơn rõ rệt theo các thống kê này. Tỷ lệ context VFC vượt 2.200 ký tự là 67,17%, không phải hơn 80% như mô tả trước. Chỉ số ký tự chỉ phản ánh kích thước văn bản; để xác định cắt evidence ở 600 token cần dùng tokenizer của mô hình.')
figure('eda_vfc_authors.png','Hình 3.3: Chín giá trị Author trong ViFactCheck test',source='audit_results.json.eda_rechecked.vfc_test_authors; số đếm bản ghi claim, không mặc nhiên là số bài báo độc lập; 300 DPI.')
p('Chín nguồn Author có tổng số đếm 1.447, gồm Chính Phủ, Thanh Niên, Dân Trí, Tin Tức, Báo Pháp Luật HCM, Tuổi Trẻ, Người lao động, VnExpress và Tiền Phong. Nguồn tin là thông tin xuất xứ, không được xem là bằng chứng bảo đảm mọi claim đúng. Trường Topic có 52 giá trị thô do khác biệt hoa thường và cách ghi; việc đưa về 12 miền ngữ nghĩa cần một mapping được giải thích, nên báo cáo không tự dựng bảng 12 nhóm từ các giá trị chưa chuẩn hóa.')
h('3.5. Kiểm tra giao thoa và giới hạn chia tập')
table('Bảng 3.4: Kiểm tra trùng lặp trên các dữ liệu đã có',['Phép kiểm tra','Kết quả','Diễn giải'],[
 ('Claim nguyên văn train–dev','0','So sánh chuỗi sau strip.'),('Claim nguyên văn train–test','0','Chưa kiểm tra tương đồng ngữ nghĩa.'),('Claim nguyên văn dev–test','0','Không chứng minh độc lập theo tài liệu.'),('ctx_id chung train–dev','499','Wiki 250; VFC 249 context.'),('Hàng dev có context trong train','593/600','Wiki 295/300; VFC 298/300.')],[6.0,2.7,7.3],source='audit_results.json.overlap và dev_shared_context_by_source.')
p('Kết quả không có claim trùng nguyên văn là một phép kiểm tra hẹp. Có 499 context ID dùng chung giữa train và dev, nên không thể mô tả đây là group split độc lập theo tài liệu. Sự trùng context không tự chứng minh rò rỉ nhãn, nhưng làm giới hạn sức mạnh của kết luận tổng quát hóa từ dev. Việc phát triển v6 còn tham khảo phân tích oracle test của v5_noaug; cần thừa nhận benchmark đã được dùng trong quá trình phát triển lặp.')
h('3.6. Mức độ bằng chứng và khả năng tái lập')
p('Báo cáo phân biệt ba mức bằng chứng. Mức A là các chỉ số có thể tính lại từ dự đoán và nhãn, áp dụng cho v6. Mức B là thông tin có trong log hoặc bảng tổng hợp nhưng chưa đủ artifact để chạy lại toàn bộ, ví dụ các nhánh ensemble hoặc oracle. Mức C là mô tả lịch sử chưa tìm thấy đầu ra tương ứng; các số thuộc mức này không được đưa vào bảng thành tích final.')
p('Cache test_evidence.json của ViFactCheck không nằm trong bundle. Vì vậy có thể kiểm tra score và nhãn lưu, nhưng chưa tái tạo toàn bộ quá trình inference test VFC từ evidence ban đầu. Dùng Evidence gold trong parquet thay thế cache là một protocol khác; kết quả mới cần được đặt tên và đánh giá riêng.')

chapter(4,'Phương pháp final với mô hình đơn v6')
h('4.1. Kiến trúc và hai đường đầu vào')
figure('pipeline_v6.png','Hình 4.1: Pipeline đánh giá v6 theo miền dữ liệu',source='Notebook v6-final và tài liệu đối chiếu 01_KET_QUA_VA_BANG_CHUNG.md. Demo evidence-in bắt đầu từ claim và evidence, bỏ qua khâu chọn câu.')
p('Pipeline benchmark chuẩn bị evidence theo từng miền trước khi gọi bộ phân loại. Với Wiki, claim và context có sẵn được dùng để xếp hạng câu; với VFC, evidence cache đã được tạo ở pipeline trước. Các evidence này sau đó đi qua cùng tokenizer, prompt và model v6. Nhờ tách hai giai đoạn, có thể phân tích lỗi do bằng chứng chưa đủ và lỗi phân loại trên bằng chứng đã có.')
p('Đường demo đang triển khai là evidence-in. Người dùng nhập hai chuỗi claim và evidence, backend không nhận nhãn gold, không thực hiện retrieval và không gọi tìm kiếm web. Giá trị retrieval_applied=false trong phản hồi cho biết phạm vi này. Do khác điều kiện evidence, không lấy Accuracy benchmark 85,42% làm cam kết cho mọi văn bản nhập tùy ý.')
h('4.2. Lựa chọn evidence ViWikiFC')
p(r'Notebook tách context thành câu bằng biểu thức chính quy (?<=[.!?])\s+. Các câu được chấm điểm BM25 sau phân đoạn từ PyVi và bằng nhánh dense BGE-M3. Mỗi nhánh được chuẩn hóa min-max trong các câu ứng viên; tổng điểm lấy trọng số bằng nhau. Nếu chọn nhiều câu, các câu được ghép lại theo thứ tự xuất hiện trong context, giúp giữ thứ tự trình bày ban đầu.')
p('Ở tập train Wiki, xác suất chọn gold ban đầu là 60%; khi nhánh còn lại chọn top 1, câu đó chỉ được dùng nếu đạt điều kiện phủ gold. Nếu không đạt, pipeline quay về gold. Kết quả thực tế 2.888 gold và 1.612 top 1 vì vậy không đúng tỷ lệ 60/40. Đây là sự thay đổi phân phối evidence của dữ liệu huấn luyện, cần được xem xét khi so sánh các phiên bản.')
p('Ở dev Wiki, cấu hình top 1 đạt Accuracy cao nhất trong các lựa chọn đã thử. Kết quả đó được dùng chọn k = 1 cho Wiki test. Việc xếp hạng chỉ diễn ra bên trong context đã biết, nên không được mô tả thành FAISS toàn corpus, kho 18.828 tài liệu hoặc truy hồi tin tức trên web mở.')
h('4.3. Giữ nguyên evidence ViFactCheck')
p('Phần VFC train gồm 3.383 hàng retrieved và 1.378 hàng gold từ dữ liệu chuẩn bị trước. Với test VFC, notebook đọc evidence cache upstream. Hai notebook có sẵn không đủ để xác định đầy đủ retriever cũ của cache; vì vậy báo cáo giữ cách gọi “evidence cache upstream”, không suy đoán thêm một cơ chế RRF hoặc reranker chưa được xác nhận.')
p('Sự khác biệt này giải thích vì sao v6 cần được trình bày là mô hình kết hợp quy trình evidence theo miền. Đổi sang một retriever thống nhất mới có thể thay đổi đầu vào đáng kể. Một bước cải tiến hợp lý là lưu version và hash từng evidence cache, sau đó đánh giá lại trên cùng thứ tự mẫu trước khi thay đổi ứng dụng.')
h('4.4. Cấu hình QLoRA và quá trình huấn luyện')
table('Bảng 4.1: Cấu hình huấn luyện và artifact v6',['Thành phần','Giá trị được xác nhận'],[
 ('Base / task','Qwen/Qwen2.5-7B-Instruct / CAUSAL_LM'),('Lượng tử base','4-bit NF4, double quantization, float16 compute'),('LoRA','r = 16; alpha = 32; dropout = 0,05; bias = none'),('Target modules','q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj'),('Dữ liệu train / số epoch','9.261 hàng / 1 epoch'),('Batch / gradient accumulation','1 / 16'),('Learning rate / scheduler','2 × 10⁻⁴ / cosine'),('Warmup / số bước','28 / 579'),('Optimizer','paged_adamw_8bit; bật gradient checkpointing'),('Seed','Train 42; RNG chọn evidence 48'),('Adapter final','392 tensor; 40.370.176 tham số; F32'),('Kích thước trọng số adapter','161.533.192 byte, khoảng 154 MiB'),('Checkpoint tương ứng','Hash final_adapter trùng checkpoint-579')],[5.2,10.8],source='Notebook/log v6-final, adapter_config.json và audit_results.json.adapter. Không có bộ khóa đầy đủ môi trường train.')
p('Huấn luyện hoán vị ánh xạ nhãn A/B/C giữa các prompt nhằm tránh phụ thuộc cố định vào vị trí đáp án. Loss chỉ tính trên token chữ cái đáp án và token kết thúc <|im_end|>; phần prompt được mask bằng −100. Khi suy luận, ánh xạ trở về thứ tự cố định A = Supports, B = Refutes, C = NEI. Không dùng test-time augmentation hoặc sinh câu trả lời tự do để gán nhãn.')
p('Artifact triển khai cần final_adapter với tokenizer và cấu hình, cùng base Qwen đúng dòng. Không cần optimizer checkpoint để inference. Việc thay base bằng Qwen3, mô hình 3B, GGUF hoặc một endpoint Qwen chung tạo ra cấu hình khác và phải benchmark lại; không được giữ nguyên con số kết quả v6.')
h('4.5. Hợp đồng prompt và suy luận một lượt')
p('Mã demo/inference_reference.py token hóa riêng evidence với add_special_tokens=False, giữ tối đa 600 token rồi decode. Chuỗi này cùng claim và ba mô tả nhãn được đưa vào một user message. apply_chat_template được gọi với add_generation_prompt=True; khi token hóa prompt kết quả, không thêm special tokens lần nữa. Hạn mức 600 áp dụng cho evidence, không phải cho toàn bộ prompt.')
code('Bạn là chuyên gia kiểm chứng thông tin tiếng Việt. Dựa CHỈ vào evidence dưới đây, hãy phân loại claim:\nA = Supports (evidence xác nhận đúng chi tiết của claim)\nB = Refutes (evidence mâu thuẫn rõ ràng với claim)\nC = Not_Enough_Information (evidence không đủ để xác nhận hay phản bác)\n\nClaim: {claim}\nEvidence: {evidence_used}\n\nChỉ trả lời bằng một chữ cái: A, B hoặc C.')
p('Tokenizer local đã được kiểm tra với A = 32, B = 33, C = 34. Model nạp qua AutoModelForCausalLM và PeftModel, chuyển eval và chạy trong inference_mode. Sau một forward, mã lấy logits tại vị trí cuối cho đúng ba token này, chuẩn hóa thành ba score và chọn argmax. Không dùng temperature hoặc max_new_tokens trong quyết định nhãn của đường này.')
h('4.6. Giới hạn phương pháp')
p('Cắt evidence có thể loại bỏ thông tin quyết định ở cuối đoạn; phản hồi API vì vậy cần nêu evidence_truncated và evidence_used. Việc nhãn trả về có score cao không xóa được rủi ro evidence không đầy đủ, không cùng thời điểm hoặc chỉ trích một quan điểm. Các ca sai ở Chương 5 cho thấy phải xem cả input thực tế, context gốc và nhãn chuẩn khi phân tích lỗi.')
p('Mô hình không được huấn luyện để sinh một lời giải thích có kiểm định chất lượng trong cấu hình này. Phần bình luận trong báo cáo là phân tích của nhóm dựa trên nội dung ví dụ, không phải chuỗi suy luận đã quan sát từ mô hình. Tương tự, nhãn NEI biểu thị thiếu căn cứ theo đầu vào chứ không tự quy kết phát biểu là sai.')

chapter(5,'Kết quả thực nghiệm và thảo luận')
h('5.1. Nguồn phép đo và môi trường đã biết')
p('Kết quả benchmark được đọc từ outputs Kaggle đã lưu và kiểm lại bằng audit_results.json cùng các mảng dự đoán. Metadata notebook chỉ ra GPU T4; các tham số huấn luyện chính đã được nêu ở Bảng 4.1. Bộ môi trường train không được khóa đầy đủ, nên không giữ các mô tả Python 3.10, PyTorch 2.2 hoặc sampling từ tài liệu cũ khi thiếu bằng chứng tương ứng.')
p('Các số về thời gian notebook cần được đọc đúng phạm vi. Log test 3.538 mẫu ghi khoảng 1.452 giây, tương đương khoảng 0,41 giây/mẫu về throughput trung bình khi đã có evidence và có batching. Đó không phải latency từng request API hoặc thời gian toàn pipeline. Tổng notebook khoảng 5,9 giờ cũng không đồng nhất thời gian train thuần. Phép đo ứng dụng ngày 27/11 được trình bày riêng ở Chương 6.')
h('5.2. So sánh các phiên bản v2 đến v6')
table('Bảng 5.1: So sánh mô hình đơn trên cùng test gộp',['Phiên bản','Wiki','VFC','Accuracy','Macro-F1','Dev'],[
 [row['mô hình'],*[dec(row[k]) for k in ['ViWikiFC','ViFactCheck','accuracy','macro_F1','dev']]] for row in RESULTS['table']
],[3.2,2.2,2.2,2.8,2.9,2.7],source='final_results.json.table; đơn vị %. Test 3.538 = 2.091 Wiki + 1.447 VFC; dev nội bộ 600. Evidence theo từng phiên bản; không phải ablation chỉ đổi model.')
figure('comparison_v2_v6.png','Hình 5.1: Accuracy theo miền và toàn bộ test của v2–v6',source='final_results.json.table; bao gồm cả v4_wiki; biểu đồ 300 DPI.')
p('v6 có Accuracy test cao nhất trong các hàng mô hình đơn của bảng tổng hợp hiện có. So với v5_noaug, v6 tăng khoảng 1,77 điểm phần trăm ở Wiki nhưng giảm khoảng 1,66 điểm ở VFC theo số làm tròn; Accuracy gộp tăng 0,37 điểm. Cách diễn đạt phù hợp là cải thiện Wiki với đánh đổi một phần VFC. Không từ kết quả này suy ra v6 đạt SOTA hoặc là lựa chọn tốt nhất của mọi cấu hình.')
p('Bảng thay đổi đồng thời nhiều yếu tố liên quan dữ liệu và evidence. Tên phiên bản không đủ để khẳng định chi tiết kiến trúc train khi chưa có notebook nguồn tương ứng. Các mốc zero-shot và v4_vfc bị bỏ qua trong lần tổng hợp do thiếu tệp; báo cáo không đưa các hằng số hard-code của notebook vào bảng như kết quả vừa tính.')
h('5.3. Kết quả v6 theo miền và theo nhãn')
table('Bảng 5.2: Kết quả v6 đã tính lại từ score và nhãn',['Tập','N','Đúng','Accuracy','Macro-F1'],[
 [name,num(AUDIT[key]['n']),num(AUDIT[key]['correct']),pct(AUDIT[key]['accuracy']),pct(AUDIT[key]['macro_f1'])] for name,key in [('Test gộp','test'),('ViWikiFC test','wiki_test'),('ViFactCheck test','vfc_test'),('Dev nội bộ','dev')]
],[4.4,2.2,2.2,3.6,3.6],source='audit_results.json; đơn vị %; v6 single model với evidence của thí nghiệm. Nhãn thứ tự Supports, Refutes, NEI.')
table('Bảng 5.3: Precision, Recall và F1 từng nhãn v6',['Nhãn','Precision','Recall','F1','Support'],[
 [short[k],pct(v['precision']),pct(v['recall']),pct(v['f1']),num(v['support'])] for k,v in AUDIT['test']['per_label'].items()
],[4.0,3,3,3,3],source='audit_results.json.test.per_label; test gộp N = 3.538; đơn vị % trừ Support. per_label_recall.csv là Recall, không phải F1.')
figure('confusion_matrix_v6.png','Hình 5.2: Ma trận nhầm lẫn v6 trên 3.538 mẫu test',width=14.5,source='audit_results.json.test.confusion. Hàng là nhãn thật; cột là dự đoán; phần trăm trong ô tính theo hàng; 300 DPI.')
p('Đường chéo có 1.082 Supports, 996 Refutes và 944 NEI được dự đoán đúng, tổng 3.022 mẫu. Có 516 lỗi; riêng 124 mẫu NEI bị dự đoán Supports và 80 mẫu NEI bị dự đoán Refutes. F1 của NEI là 83,39%, thấp hơn hai lớp còn lại trong lần đánh giá này. Kết quả không hỗ trợ cách mô tả “đã giải quyết triệt để NEI”.')
h('5.4. Lựa chọn số câu evidence và chẩn đoán coverage')
table('Bảng 5.4: Chọn evidence theo Wiki dev và phủ gold trên Wiki test',['Cấu hình','Wiki dev acc (%)','Wiki test phủ gold','Phạm vi'],[
 ('Mặc định','83,00','Không ghi ở bảng này','300 Wiki dev'),('Top 1','86,00','1.840/2.091 = 88,00%','Chọn cho Wiki v6'),('Top 2','83,67','2.020/2.091 = 96,60%','Thử nghiệm chẩn đoán'),('Top 3','82,33','2.055/2.091 = 98,28%','Thử nghiệm chẩn đoán')],[3.2,4.2,5.1,3.5],source='Notebook/log v6-final; phủ gold là lexical coverage ≥ 0,8 với tập từ regex, không phải exact evidence match hoặc Strict FEVER.')
figure('dev_evidence_selection.png','Hình 5.3: Accuracy Wiki dev khi thay số câu evidence',source='Log v6-final; 300 Wiki dev; chỉ lựa chọn k theo dev, không chọn theo test; 300 DPI.')
p('Thêm câu làm tăng coverage từ vựng trên test nhưng không đồng thời làm tăng Accuracy trên dev. Coverage được tính bằng tỷ lệ từ gold xuất hiện trong evidence sau lowercase và regex, ngưỡng 0,8. Nó không bảo đảm chứa đủ quan hệ ngữ nghĩa, cũng không chứng minh evidence là một tập đầy đủ theo FEVER. Oracle Wiki v6 dùng một câu gold đạt 87,76% theo log; do thiếu dự đoán oracle để tái tính, số này chỉ được dùng như chẩn đoán mức B.')
h('5.5. Kiểm định và các nhánh ensemble')
table('Bảng 5.5: McNemar exact hai phía của v6 với đối chứng chính',['Cặp so sánh','p-value','Diễn giải tại α = 0,05'],[
 ('v6 / v3','0,09739','Chưa đủ bằng chứng khác biệt.'),('v6 / v5_noaug','0,54604','Chưa đủ bằng chứng khác biệt.'),('v6 / v5_aug','0,07156','Chưa đủ bằng chứng khác biệt.')],[5,3,8],source='final_results.json.mcnemar_p; p được làm tròn 5 chữ số; chưa hiệu chỉnh nhiều phép so sánh. Không xem 0,0 trong JSON là xác suất chính xác bằng 0.')
table('Bảng 5.6: Ensemble là nhánh riêng với quy tắc chọn theo dev',['Cấu hình','Dev acc','Test acc','Macro-F1','Trạng thái'],[
 ('Ensemble3','86,67','85,87','85,82','Vượt thành viên tốt nhất trên dev; chưa đủ adapter local.'),('Ensemble4','86,17','86,57','86,53','Bị loại: dev thấp hơn v6 đơn 86,33%.')],[3.0,2.3,2.3,2.4,6.0],source='tonghop.log và tonghop_stdout.txt; đơn vị %; mức B, không nằm trong final_results.json.table.')
p('Ensemble3 gồm v3, v5_noaug và v5_aug; Ensemble4 thêm v6. Notebook kết hợp score hoặc log-score rồi argmax, không bỏ phiếu nhãn. Khi đầu vào là log-probability, trung bình log-score khác trung bình probability. Ensemble4 không được chọn chỉ vì test đạt 86,57%, do không qua quy tắc dev. v6 được chọn để demo vì là mô hình đơn có artifact triển khai; báo cáo không gán kết quả ensemble cho model này.')
p('Log Ensemble3 có khoảng bootstrap Accuracy 95% là [84,68%; 86,94%], với 2.000 lần lấy mẫu và seed 0. Đây là thông tin từ log, không phải một khoảng tin cậy mới được tính cho v6. Chưa có đủ dự đoán gốc các nhánh để thực hiện trong báo cáo một kiểm định cặp mới giữa v6 và Ensemble3.')
h('5.6. Sáu trường hợp có kết quả Kaggle đã lưu')
table('Bảng 5.7: Tổng hợp sáu ca trình diễn từ ViWikiFC test',['ID mẫu','Gold','Dự đoán','S / R / NEI (%)','Khớp'],[
 [ex['id'],short[ex['gold_label']],short[ex['prediction']],' / '.join(pct(ex['label_scores'][k]) for k in ['Supports','Refutes','Not_Enough_Information']),'Có' if ex['correct'] else 'Không'] for ex in EXAMPLES
],[3.4,2.2,2.2,6.3,1.9],source='demo_examples.json; v6 đã lưu, evidence Wiki top 1. Sáu ca được chọn để minh họa, không phải mẫu ngẫu nhiên dùng ước lượng Accuracy.')
analyses=[
 'Evidence trực tiếp nêu cả chủ quyền và tính tự trị cao, nên dự đoán Supports phù hợp gold. Score Supports lớn nhất phản ánh độ ưu tiên của mô hình trên evidence này; không phải một phép kiểm chứng độc lập về nguồn ngoài bộ dữ liệu.',
 'Claim dùng điều kiện tuyệt đối “chỉ khi tận mắt chứng kiến”, trong khi evidence được chọn nói về trải nghiệm tham quan và cách nhìn trước đó. Mô hình trả NEI và sai so với gold Supports. Ca này minh họa khoảng cách giữa câu top 1, ngữ cảnh rộng hơn và nhãn chuẩn; không được tự sửa gold để làm mẫu trở thành đúng.',
 'Claim dùng mốc “so với mặt đất”, trong khi evidence ghi “so với mực nước biển”. Dự đoán Refutes khớp gold cho thấy mô hình có thể chú ý đến chuẩn đo độ cao, ngay cả khi con số 9,003 ft được giữ nguyên.',
 'Evidence top 1 chỉ nói về sự khác biệt của y phục theo vùng, khí hậu và đức tin; nó không chứa câu liệt kê dhoti hay lungi. Mô hình trả NEI với score cao nhưng gold là Refutes. Đây là ví dụ rõ về mất thông tin khi chọn câu và lý do không coi score cao là bảo đảm đúng.',
 'Evidence nói châu Âu bị chia rẽ giữa các nước chiến quốc, nhưng không đủ để xác lập toàn bộ quan hệ nhân quả và mức độ “đẫm máu” trong claim. Dự đoán NEI khớp gold; lời bình này là phân tích của người viết, không phải giải thích do model sinh.',
 'Evidence trích một ý kiến cho rằng lòng mộ đạo gia tăng; claim lại nói số lượng người sùng đạo giảm. Mô hình dự đoán Refutes, trái với gold NEI. Số người sùng đạo và mức độ mộ đạo là hai đại lượng khác nhau, còn evidence chỉ là một quan điểm trong context có nhiều cách giải thích. Đây là phân tích khả dĩ, không phải bằng chứng về cơ chế nội tại của model.'
]
for i,(ex,analysis) in enumerate(zip(EXAMPLES,analyses),1):
 h(f'5.6.{i}. Ca {ex["id"]}',3,True)
 p('Phát biểu: '+ex['claim'])
 p(analysis)
 figure(f'demo_replay_{ex["id"]}.png',f'Hình 5.{i+3}: Replay {ex["id"]} với dự đoán '+('đúng' if ex['correct'] else 'sai'),source='Chụp Chromium ngày 27/11/2026 từ ứng dụng local; dữ liệu replay là kết quả Kaggle đã lưu.')
h('5.7. Tổng hợp lỗi và giới hạn kết luận')
p('Các ví dụ cho thấy cần đọc ba tầng thông tin: claim, evidence thực sự đưa vào prompt và context nguồn. Một câu top 1 có thể mất chi tiết phủ định hoặc liệt kê cần thiết; một phát biểu có thể dùng lượng từ tuyệt đối hay suy diễn nhân quả vượt quá evidence. Mô hình có thể trả score cao cho một nhãn không khớp gold, nên giao diện cần giữ chức năng xem nhãn chuẩn và tải phản hồi để người trình bày kiểm tra.')
p('Từ benchmark và phân tích ca, kết luận được hỗ trợ là v6 có chất lượng phân loại nhãn tốt trong phạm vi dữ liệu đã đánh giá, đồng thời vẫn có lỗi ở cả ba lớp. Khả năng khái quát sang tin mới, sang một retriever khác hoặc sang cách cắt evidence khác cần thí nghiệm độc lập. Không suy ra thành công toàn trình trên Internet hoặc khả năng giải thích tự động từ kết quả hiện tại.')

chapter(6,'Triển khai hệ thống demo và API')
h('6.1. Kiến trúc backend và frontend')
p('Ứng dụng trong demo/ dùng FastAPI để phục vụ giao diện HTML, CSS, JavaScript và các endpoint JSON cùng origin. Frontend được đặt trong demo/static/; không cần bước build Node hoặc CDN. Backend đọc ba tệp số liệu đã xác minh cho ví dụ và trang kết quả; với inference mới, nó sử dụng V6Predictor local hoặc RemotePredictor để gọi một server GPU riêng.')
figure('architecture_demo_v6.png','Hình 6.1: Kiến trúc VietFact với Remote GPU Kaggle',source='demo/api.py, demo/run.py, demo/colab_gpu_server.py và demo/static/. Mũi tên thể hiện đường yêu cầu; phản hồi JSON quay lại qua cùng kết nối.')
table('Bảng 6.1: Ba chế độ đã triển khai trong ứng dụng',['Chế độ','Cách chạy','Nguồn kết quả','Điều kiện'],[
 ('replay','python -m demo.run','JSON ví dụ Kaggle theo ID.','Không nạp base; không nhận câu tùy ý để dự đoán.'),('live','python -m demo.run --live','V6Predictor nạp một lần trên CUDA local.','Cần GPU, base và adapter.'),('remote','python -m demo.run --remote-url <URL>','Laptop chuyển claim/evidence tới API GPU.','Cần URL hoạt động và remote báo ready.')],[2.1,5.0,4.5,4.4],source='create_app và lifespan trong demo/api.py; CLI demo/run.py. Đây là ba mode hiện hành; context retrieval chưa được triển khai.')
p('Trên giao diện, hai nút “Ví dụ Kaggle” và “Nhập câu mới” là cách chọn tác vụ. “Nhập câu mới” có thể được phục vụ bằng backend live hoặc remote. Vì vậy không được nhầm số nút giao diện với số chế độ backend. Health ở laptop có mode=remote, còn phản hồi /verify dùng mode=live để biểu thị đây là suy luận mới; request_id nhận ở laptop do API local tạo.')
h('6.2. Hợp đồng REST API')
table('Bảng 6.2: Các endpoint và nội dung phản hồi chính',['Endpoint','Mục đích và trường dữ liệu','Kết quả hoặc lỗi'],[
 ('GET /api/health','app_id, status, mode, model_status, model_loaded, live_available, message, model_id, example_count.','200; status=ok chỉ xác nhận app. Xem live_available/model_status trước khi gọi mới.'),('GET /api/examples','mode=replay, items chứa sáu ví dụ, note về chọn mẫu.','200; ví dụ có claim, context, evidence, gold_label, prediction, scores.'),('GET /api/examples/{id}','Một ví dụ theo ID, thêm model_id và score_type.','200 nếu có; 404 nếu ID không tồn tại.'),('GET /api/metrics','test, dev, wiki_test, vfc_test, models, labels, source, metric_scope.','200; schema công khai, không nhận đường dẫn file tùy ý.'),('POST /api/verify','JSON đầu vào chỉ gồm claim và evidence.','200 khi thành công; 422/429/503 theo tình huống.')],[4.2,7.6,4.2],source='Mã route trong demo/api.py và OpenAPI của ứng dụng. Contract mô tả phiên bản đang được kiểm tra ngày 27/11/2026.')
p('VerifyRequest dùng StrictStr: claim dài 1–4.000 ký tự, evidence dài 1–60.000 ký tự và cả hai không được chỉ chứa khoảng trắng. extra=forbid loại bỏ đầu vào có trường ngoài schema, kể cả gold_label. Hạn mức ký tự API và hạn mức 600 token evidence phục vụ hai mục đích khác nhau: kiểm tra request và kiểm soát đầu vào model.')
code('POST /api/verify\nContent-Type: application/json\n{\n  "claim": "Thư viện khoa mở cửa lúc 8 giờ vào thứ Hai.",\n  "evidence": "Theo thông báo của khoa, thư viện mở cửa từ 8 giờ đến 17 giờ vào thứ Hai."\n}')
table('Bảng 6.3: Schema phản hồi suy luận thành công',['Trường','Kiểu và ý nghĩa'],[
 ('mode / model_id','"live" / "qwen2.5-7b-v6-final" trong phản hồi hiện hành.'),('request_id / claim','ID request local và claim đầu vào.'),('prediction','Một trong Supports, Refutes, Not_Enough_Information.'),('label_scores','Ba số hữu hạn, tổng xấp xỉ 1, softmax trên A/B/C.'),('score_type','softmax_over_A_B_C_uncalibrated.'),('evidence_used','Chuỗi sau giới hạn 600 token và decode.'),('evidence_truncated','Boolean cho biết evidence vượt giới hạn token.'),('retrieval_applied','false trong đường evidence-in.'),('explanation','null; không có mô hình sinh giải thích trong đường này.'),('latency_ms','Thời gian từ lúc nhận xử lý tới kết quả ở backend local; remote gồm mạng và xử lý server GPU.')],[5.1,10.9],source='V6Predictor.predict và route verify trong demo/api.py. Không nhầm latency_ms này với thời gian thuần GPU hoặc cold start.')
h('6.3. Bảo vệ lỗi và điều phối tài nguyên')
table('Bảng 6.4: Xử lý lỗi theo mã đã triển khai',['Mã','Điều kiện','Hành vi hiện có'],[
 ('422','Sai kiểu, rỗng, quá dài hoặc có trường thừa; ValueError ở predictor.','Trả lỗi xác thực; không dựng kết quả thay thế.'),('429','Local đang có một inference xử lý.','Từ chối request tiếp theo; không có hàng đợi tích lũy.'),('503','Model chưa ready, load lỗi hoặc exception khi suy luận.','Thông báo chưa sẵn sàng/thất bại; không fallback sang replay.'),('404','Không có ID ví dụ.','Báo không tìm thấy ví dụ đã lưu.')],[1.4,6.3,8.3],source='demo/api.py; kiểm thử contract ngày 27/11/2026. Các exception GPU chỉ được giả lập/đối chiếu mã khi không có phép thử trực tiếp.')
p('Model được nạp một lần trong lifespan ở tác vụ nền. Các trạng thái loading, ready và error được đưa ra health; replay dùng disabled. Inference chạy trong threadpool để tránh khóa event loop. Cờ inference_busy được kiểm tra và gán trước await trong một worker; một request được phục vụ tại một thời điểm. Đây là guard đơn giản, không phải semaphore có hàng đợi như một số mô tả thiết kế trước.')
p('RemotePredictor đặt timeout health 10 giây và timeout predict 120 giây. Vòng chờ model kiểm tra tối đa 60 lần, cách nhau 3 giây khi server còn phản hồi đang nạp. Nếu lần kiểm tra health ném exception, load hiện tại chuyển error; mã chưa tự nối lại bền vững sau mất mạng. HTTP 422 từ remote được chuyển thành ValueError và trả 422; các lỗi remote khác và timeout hiện bị gộp thành 503. Chưa có đường 504 riêng và không nên mô tả rằng đã kiểm chứng đầy đủ timeout hoặc OOM thực tế.')
p('Server chỉ bind 127.0.0.1 và chạy một worker. Khi dùng Cloudflare Tunnel, API GPU có thể được truy cập qua URL công khai của phiên; code hiện chưa triển khai token xác thực. HTTPS bảo vệ đường truyền nhưng không thay thế kiểm soát truy cập. Vì vậy phạm vi vận hành hiện tại là demo tạm thời với dữ liệu phù hợp, chưa phải dịch vụ nhiều người dùng đã được gia cố bảo mật.')
h('6.4. Quy trình chạy trên Kaggle và laptop')
p('Bước 1. Bật Internet và GPU T4 trong phiên Kaggle; đưa mã demo và final_adapter vào thư mục có thể đọc. Giữ đủ ba JSON nguồn để create_app khởi tạo. Nếu adapter không nằm ở đường mặc định models/checkpoints/v6-final/final_adapter, đặt biến ADAPTER_PATH trỏ đúng thư mục. Base Qwen được tải ở lần đầu nếu chưa có cache.')
code('python -m pip install -r demo/requirements-gpu.txt\npython -m pip check\npython demo/check_environment.py\npython -m demo.colab_gpu_server')
p('Bước 2. colab_gpu_server.py đặt MODEL_BACKEND=live, khởi động uvicorn một worker và mở Cloudflare Tunnel tới cổng local 8765. Trên Linux, script tìm cloudflared hoặc tải binary vào /tmp/cloudflared. Sao chép URL HTTPS vừa in, giữ tiến trình và phiên notebook hoạt động. URL có thể xuất hiện trước khi model nạp xong; chỉ chạy kiểm chứng khi /api/health báo live_available=true.')
p('Bước 3. Trên laptop, mở terminal trong thư mục dự án và cài phụ thuộc API nếu cần. Dừng server đang chạy ở sai chế độ hoặc chọn cổng khác; demo.run sẽ mở lại phiên đang có trên cổng, không tự thay thế cấu hình của nó.')
code('python -m pip install -r demo/requirements.txt\npython -m demo.run --remote-url <URL> --open')
p('URL đã dùng trong lần kiểm tra này là https://agencies-rides-liz-sells.trycloudflare.com. Đây là địa chỉ của phiên, không phải tên miền cố định. Khi URL hết hiệu lực, lấy URL mới từ notebook và khởi động lại kết nối laptop. Nếu không có GPU, chạy python -m demo.run --open để dùng replay; tab nhập mới vẫn cho soạn input nhưng nút suy luận bị khóa theo health.')
p('Bước 4. Chọn một ví dụ đúng và một ví dụ sai để trình bày replay; sau đó chuyển sang nhập câu mới và chạy ca đã chuẩn bị. Theo dõi nhãn, ba score và evidence_used trong JSON. Để kết thúc, dừng tiến trình bằng Ctrl+C và đóng phiên tunnel/GPU do người trình diễn quản lý. Việc đặt requirements không thay cho kiểm tra phiên bản thư viện thực tế bằng pip freeze trên GPU.')
h('6.5. Kiểm thử ứng dụng và bằng chứng chạy mới')
lat=[c['response']['latency_ms'] for c in RUN['cases']]+[c['response']['latency_ms'] for c in RUN['regression']]
import numpy as np
table('Bảng 6.5: Kết quả kiểm tra ứng dụng ngày 27/11/2026',['Hạng mục','Quan sát','Giới hạn'],[
 ('Unit/API contract','9 tests đạt với demo.test_reference và demo.test_api.','Fake predictor kiểm HTTP/lifecycle; không thay test GPU.'),('Bốn ca nhập mới','4/4 nhãn khớp kỳ vọng; HTTP 200 qua remote.','Ca nhỏ do nhóm biên soạn; không là benchmark.'),('Chạy lại sáu mẫu','6/6 nhãn trùng dự đoán Kaggle đã lưu.','3/6 khớp gold; không sửa các mẫu sai.'),('Chênh score lớn nhất','Khoảng 1,92 điểm phần trăm ở wiki-test-51.','Chưa khóa môi trường GPU để quy nguyên nhân.'),('10 request tuần tự sau ready',f'p50 {dec(float(np.percentile(lat,50)))} ms; p95 {dec(float(np.percentile(lat,95)))} ms.','Thời gian API local có mạng remote; mẫu ít.'),('Browser','Chromium headless, desktop 1440×1080; mobile 390×844.','Ảnh DPR=2; không lỗi JavaScript được ghi nhận.'),('Mobile','Không tràn ngang toàn trang trong phép kiểm tra.','Chưa bao phủ mọi thiết bị/trình duyệt.'),('Cold start / peak VRAM','Chưa đo trong lần kiểm tra ứng dụng này.','Server đã ready khi bắt đầu; không suy từ health.')],[4.1,6.3,5.6],source='final_report_demo_run.json và final_report_api_tests.txt. p50/p95 dùng nội suy tuyến tính trên 10 latency_ms; không là SLA.')
p('Sáu ca hồi quy được gửi lại nguyên claim và evidence mà không đưa gold vào request. Việc giữ cả sáu nhãn cho thấy đường triển khai nhất quán ở mức nhãn trên tập nhỏ này. Chênh lệch score có thể liên quan điều kiện tính toán, batch hoặc phiên bản thư viện, nhưng chưa có đủ bằng chứng để kết luận nguyên nhân. Chưa chạy lại toàn bộ Wiki test hoặc toàn bộ test gộp qua API trong lần hoàn thiện báo cáo.')
p('Ảnh dưới đây là chụp từ giao diện thật sau khi phản hồi hoàn tất. Claim và evidence không bị thay bằng nội dung giả lập trong DOM. Chiều cao ô văn bản được giãn để toàn bộ nội dung nhìn thấy trong ảnh; nhãn, score và thời gian lấy nguyên từ phản hồi API. Các tệp PNG nguồn có độ phân giải gấp đôi viewport.')
for i,c in enumerate(RUN['cases'][:3],2):
 h(f'6.5.{i-1}. Suy luận mới cho {short[c["expected"]]}',3,True)
 p('Đầu vào do nhóm biên soạn để kiểm tra chức năng. Nhãn kỳ vọng: '+c['expected']+'. Kết quả thực tế: '+c['response']['prediction']+'.')
 figure(f'demo_live_{c["id"]}.png',f'Hình 6.{i}: Nhập câu mới với kết quả {short[c["response"]["prediction"]]}',source='Chạy Remote GPU và chụp ngày 27/11/2026; response gốc trong final_report_demo_run.json.')
h('6.6. Trang kết quả và hướng dẫn sử dụng',2,True)
figure('demo_metrics.png','Hình 6.5: Trang kết quả thực nghiệm và confusion matrix',source='Giao diện đọc audit_results.json và final_results.json; chụp ngày 27/11/2026.')
p('Trang kết quả hiển thị đồng thời các chỉ số tổng, bảng phiên bản và ma trận nhầm lẫn. Phần chú thích giữ rõ khác biệt giữa label accuracy và Strict FEVER, giúp người xem không suy diễn kết quả của demo thành khả năng tìm kiếm và xác minh web toàn trình.')
h('6.6.1. Hướng dẫn trình diễn',3,True)
figure('demo_guide.png','Hình 6.6: Trang hướng dẫn demo và kết nối backend',source='Chụp giao diện sau khi bổ sung lệnh kết nối Remote GPU. Hướng dẫn phù hợp chế độ hiện hành.')
p('Trang hướng dẫn mô tả luồng chọn ví dụ, đọc evidence và xem kết quả, đồng thời nêu cách chạy live hoặc nối Kaggle. Không dùng các thông báo “chưa kiểm thử trong bản bàn giao” làm trạng thái vĩnh viễn; người trình diễn vẫn cần kiểm tra health trước mỗi phiên.')
h('6.6.2. Hiển thị trên màn hình di động',3,True)
figure('demo_mobile.png','Hình 6.7: Bố cục nhập liệu và kết quả trên viewport di động',width=7.0,source='Chromium viewport 390×844, DPR=2; ảnh vùng workbench đầy đủ, nội dung được xếp dọc.')

chapter(7,'Giao thức so sánh với ChatGPT Web Demo')
h('7.1. Mục đích và trạng thái thực nghiệm')
p('Phép so sánh kiểm tra khả năng bám sát evidence của VietFact v6 và ChatGPT Web trên cùng bốn cặp Claim + Evidence, cùng ba nhãn và không tra cứu web. Các ca được chọn trước để kiểm tra xác nhận trực diện, mâu thuẫn số liệu, suy diễn quá đà và ảnh hưởng kiến thức nền.')
p('VietFact đã chạy thật bốn ca ngày 27/11/2026. Theo xác nhận của người thực hiện, chưa có kết quả ChatGPT Web, nên cột tương ứng ghi “Chưa đo”. Nhãn kỳ vọng và câu trả lời của trợ lý biên tập không được dùng thay phản hồi từ một phiên Web được ghi nhận.')
h('7.2. Điều kiện so sánh công bằng')
p('Mở cuộc trò chuyện mới cho mỗi ca; ghi model hiển thị, ngày giờ, chế độ và trạng thái công cụ. Không bật web, không đưa gold hay dự đoán v6 vào prompt. Giữ nguyên claim và evidence; với ca dài, dùng evidence_used của v6 cho cả hai phía.')
p('VietFact chấm logits A/B/C; Web có thể không cho kiểm soát cùng tokenizer hoặc sampling. Tham số không được cung cấp phải ghi “không hiển thị”. So sánh nhãn và tuân thủ định dạng; bốn ca minh họa chưa đủ để kết luận hệ thống nào chính xác hơn trên toàn miền.')
h('7.3. Prompt chuẩn và phiếu ghi kết quả')
code('Bạn đang thực hiện bài kiểm tra phân loại theo bằng chứng.\nChỉ sử dụng Evidence được cung cấp dưới đây. Không tra cứu web, không bổ sung kiến thức nền và không coi một phát biểu quen thuộc là đủ căn cứ.\nSupports: Evidence xác nhận đúng chi tiết của Claim.\nRefutes: Evidence mâu thuẫn rõ ràng với Claim.\nNot_Enough_Information: Evidence chưa đủ để xác nhận hoặc bác bỏ Claim.\nNếu thiếu thông tin cần thiết, chọn Not_Enough_Information.\nClaim: {CLAIM}\nEvidence: {EVIDENCE}\nChỉ trả lời đúng một nhãn: Supports, Refutes hoặc Not_Enough_Information.')
p('Nhãn kỳ vọng do nhóm xác định trước khi chạy. Lưu phản hồi nguyên văn, model, thời điểm, screenshot và trạng thái công cụ; chấm riêng lỗi trả nhiều nhãn hoặc sai định dạng. Không chọn lọc câu trả lời thuận lợi từ nhiều lần chạy.')
p('Giải thích tự nhiên được đánh giá ở nhánh riêng, nếu có, bằng yêu cầu dẫn đoạn evidence hỗ trợ. Không xem confidence tự viết là xác suất, không yêu cầu VietFact sinh rationale khi đường triển khai không có chức năng đó.')
h('7.4. Bốn ca đối chiếu có đầu vào cố định',2,True)
for i,c in enumerate(RUN['cases'],1):
 h(f'7.4.{i}. {c["type"]}',3,newpage=i==3)
 table(f'Bảng 7.{i}: Ca {i} và kết quả đối chiếu',['Trường','Nội dung'],[
 ('Claim',c['claim']),('Evidence',c['evidence']),('Nhãn kỳ vọng',c['expected']),('VietFact v6 đã đo',c['response']['prediction']),('Score S / R / NEI',' / '.join(pct(c['response']['label_scores'][k])+'%' for k in ['Supports','Refutes','Not_Enough_Information'])),('Thời gian API local',dec(c['response']['latency_ms'])+' ms, gồm gọi remote.'),('ChatGPT Web','Chưa đo; chưa có tên mô hình và phản hồi phiên Web.'),('Tiêu chí chấm',[
 'Evidence nêu trực tiếp giờ mở cửa thứ Hai; cần chọn Supports.',
 'Đối chiếu cùng hội thảo và số người: evidence ghi đúng 80, trái với 120; cần chọn Refutes.',
 'Một buổi hướng dẫn không xác nhận thành tích của tất cả người tham gia; cần chọn NEI.',
 'Evidence chỉ nêu sông và bảo tàng, không xác nhận vai trò thủ đô; cần chọn NEI theo phạm vi evidence.'
 ][i-1])],[4.1,11.9],source='Ca do nhóm biên soạn; response v6 trong final_report_demo_run.json, ngày 27/11/2026. Kết quả ChatGPT Web chưa được thu thập.')
h('7.4.5. Quan sát ca bẫy kiến thức nền',3,True)
figure('demo_live_case-4-background.png','Hình 7.1: V6 trả NEI cho ca bẫy kiến thức nền',source='Remote GPU, ngày 27/11/2026; chỉ chấm theo evidence trong hình, không dùng kiến thức ngoài đoạn văn.')
p('Ở ca Paris, mô hình v6 trả NEI với score tương đối khoảng 99,59%. Quan sát này phù hợp với yêu cầu bám sát evidence cho đúng một ca, nhưng không chứng minh mô hình luôn bỏ qua kiến thức nền ở mọi đầu vào. Khi chạy ChatGPT Web, bất kỳ câu trả lời Supports chỉ dựa vào tri thức phổ thông đều là lỗi theo giao thức đã chọn, dù phát biểu có thể đúng ngoài đời.')
h('7.5. Phân tích ưu điểm và giới hạn theo tiêu chí sử dụng')
table('Bảng 7.5: Tiêu chí so sánh VietFact v6 và ChatGPT Web',['Tiêu chí','VietFact v6','ChatGPT Web trong giao thức'],[
 ('Bám sát evidence','Prompt cố định; 4 ca nhỏ đạt nhãn kỳ vọng; vẫn có 516 lỗi benchmark.','Cần đo bằng cùng 4 ca; chưa có bằng chứng kết luận tốt hơn hoặc kém hơn.'),('Đầu ra định lượng','Có softmax ba token; chưa calibration.','Ghi nhãn/câu trả lời hiển thị; không dùng confidence tự viết như logit ba nhãn.'),('Giải thích','explanation=null; UI hiển thị định nghĩa nhãn.','Có thể yêu cầu văn bản giải thích ở nhánh riêng; chất lượng chưa được đánh giá ở đây.'),('Tái lập','Có base ID, adapter hash, code prompt; thiếu lock GPU đầy đủ.','Cần lưu tên model, ngày, mode và phản hồi; giao diện/dịch vụ có thể thay đổi.'),('Dữ liệu','Live tự quản cho phép kiểm soát nơi chạy; remote gửi dữ liệu qua tunnel tới Kaggle.','Nội dung được nhập vào dịch vụ Web; cần xem cấu hình và chính sách áp dụng.'),('Chi phí vận hành','Cần GPU, tải base, lưu artifact, bảo trì API và mạng; chưa có phép đo chi phí.','Phụ thuộc gói và điều kiện dịch vụ; chưa đo chi phí trong so sánh này.')],[3.1,6.45,6.45],source='Mã VietFact, phép chạy nhỏ đã lưu và giao thức đề xuất. Cột ChatGPT nêu cách kiểm tra, không phải kết quả thực nghiệm đã quan sát.')
p('Lợi thế thực dụng của v6 là đầu ra nhãn có schema rõ, score có nguồn từ logits và artifact có thể kiểm tra. Đổi lại, người vận hành phải quản lý base, adapter, GPU và kết nối. Giao diện Web thuận tiện cho tương tác bằng văn bản và có thể được yêu cầu giải thích, nhưng sự tiện dụng không tự chứng minh độ chính xác nhãn. Không có dữ liệu chi phí hay phép đo bảo mật trong đồ án để kết luận một bên rẻ hơn hoặc riêng tư tuyệt đối.')
h('7.6. Cách hoàn tất phép so sánh sau báo cáo')
p('Sau khi có quyền truy cập phiên ChatGPT Web, chạy lần lượt bốn ca đúng prompt, ghi đầy đủ metadata và lưu phản hồi nguyên văn. Điền các ô “Chưa đo” bằng kết quả quan sát, rồi thống kê số nhãn đúng và số lần vi phạm điều kiện evidence. Nếu mở rộng nghiên cứu, cần một tập mới đủ lớn, chọn mẫu trước khi xem kết quả và giữ giao thức cố định; chỉ khi đó mới xem xét các phép so sánh định lượng có ý nghĩa.')

chapter(8,'Kết luận và hướng phát triển')
h('8.1. Kết quả đạt được')
p('Đồ án đã triển khai cấu hình mô hình đơn v6 với Qwen2.5-7B-Instruct và QLoRA NF4, kết hợp quy trình chuẩn bị evidence theo miền. Trên tập test 3.538 mẫu, v6 đúng 3.022 mẫu, đạt Accuracy 85,42% và Macro-F1 85,38%. Kết quả theo miền là 83,69% trên ViWikiFC và 87,91% trên ViFactCheck. Đây là kết quả phân loại nhãn của pipeline thí nghiệm, không phải hiệu quả kiểm chứng web mở.')
p('So với v5_noaug, v6 tăng nhẹ kết quả tổng hợp và cải thiện Wiki, nhưng giảm VFC. Kiểm định McNemar chưa cho thấy khác biệt có ý nghĩa thống kê ở mức 5%. Ensemble được báo cáo như nhánh riêng; không lấy kết quả 86,57% của Ensemble4 làm thành tích của mô hình demo. Các chỉ số theo nhãn và ca sai cho thấy NEI vẫn là thách thức cần tiếp tục nghiên cứu.')
p('Ứng dụng VietFact đã có giao diện, API và ba chế độ replay, live, remote. Phiên kiểm tra ngày 27/11/2026 ghi nhận suy luận mới qua Remote GPU, bốn ca chức năng đúng kỳ vọng và sáu ca hồi quy giữ nguyên nhãn Kaggle. Các ảnh trình diễn và phản hồi gốc giúp kết nối phần nghiên cứu với vận hành thực tế. Giao thức so sánh ChatGPT Web đã sẵn sàng, nhưng chưa có kết quả phía ChatGPT để đưa ra kết luận thực nghiệm giữa hai hệ thống.')
h('8.2. Hạn chế')
p('Độ độc lập của đánh giá bị giới hạn bởi 499 context dùng chung train–dev và việc phân tích test trước đó đã định hướng thiết kế v6. Chưa có audit near-duplicate ngữ nghĩa, chưa rõ đầy đủ provenance phần train VFC và chưa có test_evidence.json để chạy lại toàn bộ VFC theo evidence cũ. Các yếu tố này cần được công bố cùng số Accuracy, không chỉ đặt ở phần phụ lục.')
p('Hệ thống demo chưa truy xuất tự động từ web, chưa hiệu chỉnh score, chưa có mô hình giải thích được đánh giá và chưa đo cold start/peak VRAM trong phiên kiểm tra này. Đường remote còn phụ thuộc phiên tunnel, chưa có xác thực token và chưa xử lý mọi mã lỗi từ upstream theo từng loại. Những giới hạn đó phân định rõ một bản demo phục vụ đồ án với một dịch vụ triển khai lâu dài.')
h('8.3. Hướng phát triển')
p('Ưu tiên tiếp theo là tạo holdout mới độc lập theo context hoặc tài liệu nguồn, khóa dataset/model revision và lưu đầy đủ evidence cache. Việc đánh giá nên bao gồm chất lượng truy xuất, chất lượng nhãn và thời gian end-to-end theo cùng protocol. Thay đổi retriever cần có thí nghiệm kiểm soát để tách ảnh hưởng của evidence khỏi ảnh hưởng của model.')
p('Về mô hình, có thể khảo sát calibration trên dev độc lập, phân tích sai số theo lượng từ, số liệu, đơn vị và quan hệ nhân quả. Nếu thêm sinh giải thích, cần đánh giá riêng độ bám sát evidence và tránh trình bày lời giải thích như bằng chứng cho quyết định nhãn. Việc chuyển sang định dạng hoặc lượng tử khác phải kèm benchmark lại.')
p('Về triển khai, cần bổ sung xác thực cho remote, cơ chế nối lại và timeout có phân loại, ghi version môi trường GPU, đo p50/p95 trên số request lớn hơn cùng cold start và peak VRAM. Sau khi những điều kiện này được kiểm chứng, có thể mở rộng API cho context retrieval và hoàn tất đối sánh ChatGPT Web trên dữ liệu mới với đầu vào được kiểm soát.')

h('TÀI LIỆU THAM KHẢO',1,True)
refs=[
 '[1] J. Thorne, A. Vlachos, C. Christodoulopoulos và A. Mittal, “FEVER: a Large-scale Dataset for Fact Extraction and VERification,” NAACL-HLT, 2018. https://aclanthology.org/N18-1074/',
 '[2] S. Robertson và H. Zaragoza, “The Probabilistic Relevance Framework: BM25 and Beyond,” Foundations and Trends in Information Retrieval, tập 3, số 4, tr. 333–389, 2009. DOI: 10.1561/1500000019.',
 '[3] J. Chen, S. Xiao, P. Zhang, K. Luo, D. Lian và Z. Liu, “M3-Embedding: Multi-Linguality, Multi-Functionality, Multi-Granularity Text Embeddings Through Self-Knowledge Distillation,” arXiv:2402.03216, 2024. https://arxiv.org/abs/2402.03216',
 '[4] Qwen Team, “Qwen2.5-7B-Instruct,” model card. https://huggingface.co/Qwen/Qwen2.5-7B-Instruct',
 '[5] E. J. Hu, Y. Shen, P. Wallis, Z. Allen-Zhu, Y. Li, S. Wang, L. Wang và W. Chen, “LoRA: Low-Rank Adaptation of Large Language Models,” arXiv:2106.09685, 2021. https://arxiv.org/abs/2106.09685',
 '[6] T. Dettmers, A. Pagnoni, A. Holtzman và L. Zettlemoyer, “QLoRA: Efficient Finetuning of Quantized LLMs,” arXiv:2305.14314, 2023. https://arxiv.org/abs/2305.14314',
 '[7] Tran Thai Hoa, Tran Quang Duy, Khanh Quoc Tran và Kiet Van Nguyen, “ViFactCheck: A New Benchmark Dataset and Methods for Multi-domain News Fact-Checking in Vietnamese,” arXiv:2412.15308, 2024; chấp nhận tại AAAI 2025. https://arxiv.org/abs/2412.15308',
 '[8] Dien X. Tran, Nam V. Nguyen, Thanh T. Tran, Anh T. Hoang, Tai V. Duong, Di T. Le và Phuc-Lu Le, “SemViQA: A Semantic Question Answering System for Vietnamese Information Fact-Checking,” arXiv:2503.00955, 2025. https://arxiv.org/abs/2503.00955',
 '[9] Tran Thai Hoa và cộng sự, “tranthaihoa/vifactcheck,” dataset card và snapshot split. https://huggingface.co/datasets/tranthaihoa/vifactcheck',
 '[10] Nhóm đồ án, “Kết quả và bằng chứng final,” bộ tài liệu đối chiếu ngày 26/11/2026: docs/claude_final/01_KET_QUA_VA_BANG_CHUNG.md; evidence/audit_results.json và demo_examples.json.',
 '[11] Nhóm đồ án, “Kaggle v6-final và tổng hợp kết quả,” outputs/kaggle/tonghop/final/final_results.json; log tonghop và notebook nguồn trong docs/claude_final/source_notebooks/.',
 '[12] Nhóm đồ án, “Mã và bằng chứng triển khai VietFact,” demo/api.py, inference_reference.py, run.py, colab_gpu_server.py, static/; evidence/final_report_demo_run.json và final_report_api_tests.txt, 27/11/2026.'
]
for ref in refs:
 pp=p(ref);pp.alignment=WD_ALIGN_PARAGRAPH.LEFT;pp.paragraph_format.first_line_indent=Cm(-.6);pp.paragraph_format.left_indent=Cm(.6);pp.paragraph_format.line_spacing=1.1
 for rr in pp.runs:font(rr,12)
p('Nguồn trực tuyến [1]–[9] được kiểm tra định danh ngày 27/11/2026. Nguồn [10]–[12] là artifact nội bộ của đồ án; đường dẫn rút gọn trong bảng và hình được hiểu tương đối với workspace E:/VanDe_AI.',True)

h('PHỤ LỤC A: TỆP VÀ LỆNH ĐỐI CHIẾU',1,True)
table('Bảng A.1: Các artifact phục vụ tái kiểm tra báo cáo',['Tệp hoặc nhóm tệp','Vai trò'],[
 ('docs/TinGiaLLM_HoanChinh.docx','Bản gốc giữ nguyên, không ghi đè.'),('docs/TinGiaLLM_final.docx','Bản báo cáo hoàn thiện.'),('docs/figures/*.png','Ảnh chụp giao diện và biểu đồ 300 DPI.'),('docs/claude_final/evidence/audit_results.json','Metric, split, overlap, EDA và hash adapter.'),('docs/claude_final/evidence/demo_examples.json','Sáu ca với gold, prediction và score Kaggle.'),('outputs/kaggle/tonghop/final/final_results.json','Bảng v2–v6, confusion và McNemar.'),('docs/claude_final/evidence/final_report_demo_run.json','Phản hồi live, hồi quy, số đo và thông tin ảnh.'),('docs/claude_final/evidence/final_report_api_tests.txt','Kết quả 9 kiểm thử unit/API.'),('scripts/build_tingia_final.py','Mã dựng báo cáo từ bản gốc và evidence.')],[8.0,8.0],source='Các tệp có trong workspace tại lần hoàn thiện báo cáo.')
code('python -m unittest demo.test_reference demo.test_api -v\npython -m demo.run --open\npython -m demo.run --remote-url <URL_GPU_HIEN_TAI> --open')
p('Hash SHA-256 bản gốc: '+SOURCE_HASH,True)
p('Hash trọng số final_adapter: '+AUDIT['adapter']['final_adapter']['sha256'],True)

# Refresh all field caches in Word. Preserve all source non-body parts before native refresh.
settings=doc.settings.element
u=settings.find(qn('w:updateFields'))
if u is None:u=OxmlElement('w:updateFields');settings.append(u)
u.set(qn('w:val'),'true')
doc.core_properties.title='Mô hình ngôn ngữ lớn cho phát hiện tin giả và kiểm chứng thông tin tiếng Việt'
doc.core_properties.subject='Báo cáo final v6 với QLoRA và hệ thống VietFact'
doc.core_properties.comments='Bản hoàn thiện dựa trên artifact đã đối chiếu; ChatGPT Web chưa đo.'
doc.save(OUTPUT)
# python-docx normalizes unrelated XML; restore preserve-only package members verbatim.
editable={'word/document.xml','word/_rels/document.xml.rels','word/styles.xml','word/settings.xml','docProps/core.xml','[Content_Types].xml'}
with zipfile.ZipFile(SOURCE) as zin, zipfile.ZipFile(OUTPUT) as znew:
 parts={i.filename:(i,znew.read(i.filename)) for i in znew.infolist()}
 for n in zin.namelist():
  if n not in editable and n in parts:parts[n]=(parts[n][0],zin.read(n))
temp=OUTPUT.with_suffix('.building.docx')
with zipfile.ZipFile(temp,'w',compression=zipfile.ZIP_DEFLATED) as zout:
 for info,data in parts.values():zout.writestr(info,data)
temp.replace(OUTPUT)
manifest={'source_sha256':SOURCE_HASH,'output':str(OUTPUT),'headings':headings,'captions':captions,'figures':len([c for c in captions if c['kind']=='figure']),'tables':len([c for c in captions if c['kind']=='table'])}
(ROOT/'tmp/report_final/build_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SOURCE_HASH
print('Created',OUTPUT,'with',manifest['figures'],'figures and',manifest['tables'],'captioned tables')
