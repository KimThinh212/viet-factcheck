'use strict';
const $ = (id) => document.getElementById(id);
const labels = ['Supports', 'Refutes', 'Not_Enough_Information'];
const names = {Supports:'Ủng hộ', Refutes:'Bác bỏ', Not_Enough_Information:'Chưa đủ thông tin'};
const descriptions = {Supports:'Bằng chứng được cung cấp xác nhận nội dung phát biểu.', Refutes:'Bằng chứng được cung cấp mâu thuẫn với nội dung phát biểu.', Not_Enough_Information:'Bằng chứng chưa đủ để xác nhận hoặc bác bỏ phát biểu.'};
let examples = [], selected = null, mode = 'replay', health = null, currentResult = null, busy = false, generation = 0;
const pct = (n) => (n * 100).toLocaleString('vi-VN',{minimumFractionDigits:2,maximumFractionDigits:2}) + '%';
const number = (n) => n.toLocaleString('vi-VN');
function show(id, visible) { $(id).classList.toggle('hidden', !visible); }
async function api(path, options) {
  const response = await fetch(path, options);
  const data = await response.json();
  if (!response.ok) {
    throw new Error(typeof data.detail === 'string' ? data.detail : 'Dữ liệu không hợp lệ. Hãy kiểm tra nội dung và độ dài đầu vào.');
  }
  return data;
}
function resetResult() {
  generation++;
  currentResult = null;
  show('result-content',false); show('request-error',false); show('result-empty',true);
  $('result-mode').textContent = 'CHƯA CHẠY';
  const p = $('result-empty').querySelector('p');
  p.textContent = mode === 'replay' ? 'Chọn ví dụ và bấm Xem kết quả đã lưu để xem phán quyết cùng điểm ba nhãn.' : 'Nhập claim và evidence. Kết quả sẽ xuất hiện khi backend GPU hoàn tất suy luận.';
}
function updateButton() {
  $('submit').disabled = busy || (mode === 'replay' ? !selected : !health?.live_available);
  $('submit').textContent = busy ? 'Đang xử lý…' : mode === 'replay' ? 'Xem kết quả đã lưu' : health?.live_available ? 'Kiểm chứng bằng model v6' : 'Chưa có backend GPU';
}
function updateHealth() {
  $('connection').textContent = health?.live_available ? 'Live · Model sẵn sàng' : health?.model_status === 'loading' ? 'Đang nạp model…' : 'Local · Không nạp model';
  $('connection').classList.toggle('ready', !!health?.live_available);
  if (mode === 'live') setNotice();
  updateButton();
}
function setNotice() {
  const note = $('mode-note');
  note.classList.toggle('warning', mode === 'live' && !health?.live_available);
  note.querySelector('strong').textContent = mode === 'replay' ? 'Đang xem kết quả đã lưu' : health?.live_available ? 'Suy luận trực tiếp đã sẵn sàng' : 'Có thể soạn dữ liệu, chưa thể suy luận mới';
  note.querySelector('p').textContent = mode === 'replay' ? 'Chọn một ví dụ từ thí nghiệm Kaggle. Đây không phải suy luận mới trên máy của bạn.' : health?.live_available ? 'Model sẽ xử lý claim và evidence bạn nhập. Không dùng lại dự đoán từ ví dụ Kaggle.' : (health?.message || 'Chưa kết nối được backend.') + ' Không có kết quả giả lập cho câu mới.';
}
function loadExample(id) {
  selected = examples.find(x => x.id === id) || null;
  resetResult();
  if (!selected) return;
  $('claim').value = selected.claim; $('evidence').value = selected.evidence;
  $('example-meta').textContent = `${selected.source} · ${selected.id} · Ví dụ ${selected.correct ? 'dự đoán đúng' : 'dự đoán sai'}`;
  $('context-text').textContent = selected.context;
  try {
    const url = new URL(selected.url);
    if (!['http:','https:'].includes(url.protocol)) throw new Error('bad URL');
    $('source-link').href = url.href; $('source-link').classList.remove('hidden');
  } catch { $('source-link').removeAttribute('href'); $('source-link').classList.add('hidden'); }
  $('context-wrap').open = false;
  updateButton();
}
function setMode(value) {
  if (value === mode) return;
  mode = value;
  for (const m of ['replay','live']) {
    $('mode-'+m).classList.toggle('active',m===mode);
    $('mode-'+m).setAttribute('aria-pressed',String(m===mode));
  }
  $('claim').readOnly = $('evidence').readOnly = mode === 'replay';
  show('example-controls', mode === 'replay'); show('context-wrap', mode === 'replay');
  $('input-hint').textContent = mode === 'replay' ? 'Nội dung được giữ nguyên để khớp dự đoán đã lưu.' : 'Claim tối đa 4.000 ký tự. Evidence sẽ được model giới hạn ở 600 token.';
  if (mode === 'replay') loadExample($('example-select').value);
  else resetResult();
  setNotice(); updateButton();
}
function renderResult(result) {
  currentResult = result;
  show('result-empty',false); show('result-content',true); show('request-error',false);
  $('result-mode').textContent = result.mode === 'replay' ? 'KAGGLE · ĐÃ LƯU' : 'LIVE · SUY LUẬN MỚI';
  $('verdict').textContent = names[result.prediction] || result.prediction;
  $('verdict-description').textContent = descriptions[result.prediction];
  $('verdict-box').className = 'verdict-box' + (result.prediction==='Refutes' ? ' refutes' : result.prediction==='Not_Enough_Information' ? ' nei' : '');
  $('scores').replaceChildren();
  for (const label of labels) {
    const value = result.label_scores[label];
    const row = document.createElement('div'); row.className = 'score-row' + (label===result.prediction?' winner':'');
    const text = document.createElement('div'); text.className='score-label';
    const title = document.createElement('span'); title.textContent=names[label];
    const score = document.createElement('strong'); score.textContent=pct(value);
    text.append(title,score);
    const track=document.createElement('div'); track.className='score-track';
    const fill=document.createElement('div'); fill.className='score-fill'; fill.style.width=`${Math.max(0,Math.min(100,value*100))}%`;
    track.append(fill); row.append(text,track); $('scores').append(row);
  }
  const replay = result.mode === 'replay';
  show('gold-box',replay);
  if (replay) {
    $('gold-label').textContent=names[result.gold_label];
    $('match-badge').className=result.correct?'match':'mismatch';
    $('match-badge').textContent=result.correct?'Khớp nhãn chuẩn':'Khác nhãn chuẩn';
  }
  show('truncation-note',!!result.evidence_truncated);
  $('truncation-note').textContent='Evidence đã được cắt về 600 token. Tệp JSON chứa evidence_used thực tế.';
  $('result-origin').textContent=replay?`Nguồn: ${result.id} · Không chạy model tại máy`:`Suy luận thực tế · ${number(result.latency_ms)} ms`;
}
$('verify-form').addEventListener('submit',async(event)=>{
  event.preventDefault(); if(busy) return;
  resetResult(); const requestGeneration = generation;
  busy=true; updateButton();
  try {
    const result=mode==='replay' ? await api('/api/examples/'+encodeURIComponent(selected.id)) : await api('/api/verify',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({claim:$('claim').value,evidence:$('evidence').value})});
    if(requestGeneration===generation) renderResult(result);
  } catch(error) {
    if(requestGeneration===generation){$('request-error').textContent=error.message;show('request-error',true);}
  } finally {busy=false;updateButton();}
});
$('example-select').addEventListener('change',e=>loadExample(e.target.value));
$('mode-replay').addEventListener('click',()=>setMode('replay'));
$('mode-live').addEventListener('click',()=>setMode('live'));
for(const id of ['claim','evidence']) $(id).addEventListener('input',resetResult);
$('clear').addEventListener('click',()=>{
  if(mode==='replay'){if(examples.length){$('example-select').value=examples[0].id;loadExample(examples[0].id);}}
  else {$('claim').value='';$('evidence').value='';resetResult();$('claim').focus();}
});
$('download').addEventListener('click',()=>{
  if(!currentResult)return;
  const url=URL.createObjectURL(new Blob([JSON.stringify(currentResult,null,2)],{type:'application/json;charset=utf-8'}));
  const link=document.createElement('a');link.href=url;link.download=`vietfact-${currentResult.id||currentResult.request_id}.json`;link.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
});
function navigate(){
  const map={'#kiem-chung':'verify','#thuc-nghiem':'metrics','#huong-dan':'guide'};
  const page=map[location.hash]||'verify';
  for(const p of ['verify','metrics','guide'])show('page-'+p,p===page);
  document.querySelectorAll('.nav-link').forEach(link=>{
    link.classList.toggle('active',link.dataset.page===page);
    if(link.dataset.page===page){link.setAttribute('aria-current','page');$('breadcrumb').textContent=link.textContent.trim().replace(/^[◈▥☷]\s*/,'');}
    else link.removeAttribute('aria-current');
  });
}
window.addEventListener('hashchange',navigate);navigate();
function renderMetrics(data){
  const stats=[['Accuracy',pct(data.test.accuracy),'Độ chính xác nhãn'],['Macro-F1',pct(data.test.macro_f1),'Trung bình F1 ba lớp'],['Dự đoán đúng',number(data.test.correct),`Trên ${number(data.test.n)} mẫu test`],['Dev accuracy',pct(data.dev.accuracy),`${number(data.dev.n)} mẫu dev nội bộ`]];
  for(const [title,value,note] of stats){const node=document.createElement('div');node.className='metric-item';for(const [tag,text] of [['span',title],['strong',value],['small',note]]){const el=document.createElement(tag);el.textContent=text;node.append(el);}$('metric-summary').append(node);}
  for(const row of data.models){const tr=document.createElement('tr');if(row['mô hình']==='v6')tr.className='featured';for(const key of ['mô hình','ViWikiFC','ViFactCheck','accuracy','macro_F1']){const td=document.createElement('td');td.textContent=typeof row[key]==='number'?row[key].toLocaleString('vi-VN',{minimumFractionDigits:2,maximumFractionDigits:2}):row[key];tr.append(td);}$('model-table').append(tr);}
  data.test.confusion.forEach((row,i)=>{const tr=document.createElement('tr');const label=document.createElement('td');label.textContent=['Ủng hộ','Bác bỏ','Thiếu TT'][i];tr.append(label);row.forEach((value,j)=>{const td=document.createElement('td');td.textContent=number(value);if(i===j)td.className='diagonal';tr.append(td);});$('confusion-table').append(tr);});
  $('metrics-source').textContent=data.source;
}
async function init(){
  try{
    const [h,e,m]=await Promise.all([api('/api/health'),api('/api/examples'),api('/api/metrics')]);
    health=h;examples=e.items;$('example-select').replaceChildren();
    examples.forEach((row,i)=>{const option=document.createElement('option');option.value=row.id;option.textContent=`${String(i+1).padStart(2,'0')} · ${names[row.gold_label]} · ${row.correct?'Dự đoán đúng':'Dự đoán sai'}`;$('example-select').append(option);});
    loadExample(examples[0]?.id);renderMetrics(m);updateHealth();
  }catch(error){$('global-error').textContent='Không tải được dữ liệu demo. Kiểm tra terminal rồi tải lại trang. '+error.message;show('global-error',true);$('connection').textContent='Mất kết nối';}
}
init();
setInterval(async()=>{try{health=await api('/api/health');updateHealth();}catch{$('connection').textContent='Mất kết nối backend';health=null;updateButton();if(mode==='live')setNotice();}},10000);
