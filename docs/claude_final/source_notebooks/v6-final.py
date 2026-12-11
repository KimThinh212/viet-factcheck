# CELL 0 markdown
# QLoRA v6 (bản cuối, chạy MỘT lần): evidence 1 câu cho ViWikiFC + chọn k theo dev + ensemble

**Căn cứ:** oracle trên ViWikiFC test cho thấy cùng adapter `v5_noaug` đạt 81.92% với evidence 3-10 câu nhưng **87.71% với gold 1 câu** (NEI recall 70.5% → 87.6%). Nhãn NEI của ViWikiFC được gán theo một câu evidence gốc, nên đưa cả đoạn làm claim NEI "trông như" Supports.

**Notebook này tự làm toàn bộ, không cần quyết định giữa chừng:**
1. Dựng dữ liệu: lấy đúng tập train của `v5_noaug` (9261 mẫu). Với mẫu ViWikiFC (4500), thay evidence bằng **1 câu**: 60% là câu gold, 40% là câu top-1 của retriever (chỉ khi nó phủ câu gold, nếu không thì dùng gold). ViFactCheck giữ nguyên evidence cũ.
2. Train 1 epoch (BS=1, ACCUM=16, như v5).
3. **Chọn k ∈ {1, 2, 3} theo dev** (phần ViWikiFC của dev 600, giữ y hệt v2/v3/v5), rồi chạy test **một lần** với k đã chọn. ViFactCheck dùng evidence cache cũ.
4. Chạy thêm oracle gold (chỉ để báo cáo, không dùng để chọn gì).
5. **Ensemble** v6 + v3 + v5_noaug (+ v5_aug nếu có) theo quy tắc đặt trước: chỉ dùng nếu dev hơn model đơn tốt nhất; kèm McNemar.

**Input cần gắn (tạo notebook từ Output của `v4v5c`, rồi Add Input):**
- `v4v5c` (bắt buộc): `qlora_v5_prepared.json`, `qlora_v5_noaug_test_1fwd.npy`, `dev_v5_noaug_1fwd.npy`
- `v3-ca` (bắt buộc): `test_evidence.json`, `qlora_v3_test_1fwd.npy`, `dev_v3_1fwd.npy`
- Notebook đã chạy `v5_aug` (tùy chọn, cho ensemble): `qlora_v5_aug_test_1fwd.npy`, `dev_v5_aug_1fwd.npy`

Bật **Internet + GPU T4**, bấm **Save & Run All**. Ước lượng **6-7 giờ** (dữ liệu ngắn hơn v5 nên nhanh hơn). Các kiểm tra nhanh ở đầu (in ví dụ train, forward) sẽ lộ lỗi trong vài phút đầu, không phải sau nhiều giờ.

**Cách đọc:** chỉ coi v6 cải thiện nếu hơn `v5_noaug` (85.05%) với McNemar p < 0.05, hoặc ViWikiFC tăng rõ mà ViFactCheck không tụt.

# CELL 1 code
!pip install -q peft accelerate bitsandbytes transformers datasets rank_bm25 pyvi underthesea FlagEmbedding scipy

# CELL 2 code
import os, glob, time
os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"
os.environ["CUDA_VISIBLE_DEVICES"] = "0"
T_START = time.time()

CHECKPOINT_DIR = "/kaggle/working/semviqa_checkpoints"
os.makedirs(CHECKPOINT_DIR, exist_ok=True)
OUT_DIR = os.path.join(CHECKPOINT_DIR, "qlora_qwen7b_v6")
os.makedirs(OUT_DIR, exist_ok=True)

def find_opt(name):
    hits = glob.glob(f"/kaggle/working/**/{name}", recursive=True) + glob.glob(f"/kaggle/input/**/{name}", recursive=True)
    return hits[0] if hits else None
def find_req(name):
    p = find_opt(name)
    assert p, f"Không thấy {name}. Kiểm tra Input (xem hướng dẫn ở đầu notebook)."
    print(name, "->", p); return p

# CELL 3 code
import re, json, random, gc, itertools, math
import numpy as np
import torch
from collections import Counter
from datasets import load_dataset
from sklearn.metrics import f1_score, confusion_matrix

MODEL_NAME = "Qwen/Qwen2.5-7B-Instruct"
SEED = 42
MAX_EVID_TOKENS = 600
EPOCHS, LR = 1, 2e-4
BS, ACCUM = 1, 16
P_GOLD_WIKI = 0.60          # tỷ lệ mẫu train ViWikiFC dùng câu gold (còn lại: câu top-1 của retriever nếu phủ gold)

LABELS = ["Supports", "Refutes", "Not_Enough_Information"]
LETTERS = ["A", "B", "C"]
LABEL2ID = {l: i for i, l in enumerate(LABELS)}
REF = {"v3": 0.8443, "v5_noaug": 0.8505, "v5_aug": 0.8434, "ensemble3": 0.8587}   # accuracy test các bản trước

T = lambda x: "" if x is None else (" ".join(map(str, x)) if isinstance(x, (list, tuple)) else str(x)).strip()
words = lambda s: set(re.findall(r"\w+", s.lower()))
def covered(gold, ev):
    g = words(gold); return len(g) > 0 and len(g & words(ev)) / len(g) >= 0.8

wiki_all = load_dataset("High-Will/ViWikiFC")
vfc_all = load_dataset("tranthaihoa/vifactcheck")
W = wiki_all["test"]; V = vfc_all["test"]
w_claims = [T(r["claim"]) for r in W]; w_ctx = [T(r["context"]) for r in W]; w_gold = [T(r.get("evidence")) for r in W]
w_y = np.array([LABELS.index(r["gold_label"]) for r in W])
v_claims = [T(r["Statement"]) for r in V]; v_y = np.array([int(r["labels"]) for r in V])
test_y = np.concatenate([w_y, v_y]); test_src = np.array(["ViWikiFC"] * len(W) + ["ViFactCheck"] * len(V))
test_evidence = json.load(open(find_req("test_evidence.json"), encoding="utf-8"))
assert len(test_evidence) == len(W) + len(V), (len(test_evidence), len(W), len(V))
v_rows_test = [{"claim": c, "evidence": e} for c, e in zip(v_claims, test_evidence[len(W):])]
print("Test:", len(W), "ViWikiFC +", len(V), "ViFactCheck")

# CELL 4 code
# ===== Xếp hạng câu bằng hybrid (BM25 + BGE-M3, như pipeline) =====
_bge = None
def get_bge():
    global _bge
    if _bge is None:
        from FlagEmbedding import BGEM3FlagModel
        _bge = BGEM3FlagModel('BAAI/bge-m3', use_fp16=True)
    return _bge
def free_bge():
    global _bge
    _bge = None; gc.collect(); torch.cuda.empty_cache()

def split_sentences(t): return [s.strip() for s in re.split(r'(?<=[.!?])\s+', t.strip()) if s.strip()]
def norm(x):
    x = np.array(x, dtype=float); return np.zeros_like(x) if x.max() == x.min() else (x - x.min()) / (x.max() - x.min())

_cache = {}
def ranked(claim, ctx):
    from rank_bm25 import BM25Okapi
    from pyvi import ViTokenizer
    if ctx not in _cache:
        s = split_sentences(ctx)
        _cache[ctx] = (s, BM25Okapi([ViTokenizer.tokenize(x).split() for x in s]) if s else None, get_bge().encode(s)['dense_vecs'] if s else None)
    s, bm25, emb = _cache[ctx]
    if len(s) <= 1: return s, list(range(len(s)))
    b = np.array(bm25.get_scores(ViTokenizer.tokenize(claim).split()))
    g = (emb @ get_bge().encode([claim])['dense_vecs'].T).squeeze(-1)
    return s, [int(i) for i in np.argsort(-(0.5 * norm(b) + 0.5 * norm(g)))]
def topk(s, order, k): return " ".join(s[j] for j in sorted(order[:k]))

# CELL 5 code
# ===== Dựng dữ liệu v6 (cache; kiểm tra nhanh ví dụ và tỷ lệ phủ) =====
CACHE = os.path.join(CHECKPOINT_DIR, "qlora_v6_prepared.json")
cached = CACHE if os.path.exists(CACHE) else find_opt("qlora_v6_prepared.json")
if cached:
    DATA = json.load(open(cached, encoding="utf-8")); print("Đã nạp dữ liệu v6:", cached)
else:
    prep = json.load(open(find_req("qlora_v5_prepared.json"), encoding="utf-8"))
    train_src, dev_src_rows = prep["train_noaug"], prep["dev"]
    wmap = {T(r["claim"]): (T(r["context"]), T(r.get("evidence"))) for r in wiki_all["train"]}
    rng = random.Random(SEED + 6); st = Counter(); t0 = time.time(); train = []
    for i, r in enumerate(train_src):
        r = dict(r)
        if r["source"] == "ViWikiFC":
            hit = wmap.get(r["claim"].strip())
            if hit is None:
                st["wiki_không_tìm_thấy"] += 1
            else:
                ctx, gold = hit
                s, order = ranked(r["claim"], ctx); top1 = topk(s, order, 1) if s else ""
                st["wiki_n"] += 1
                if gold:
                    st["top1_phủ_gold"] += int(covered(gold, top1))
                    if rng.random() < P_GOLD_WIKI or not covered(gold, top1): r["evidence"], r["ev_type"] = gold, "wiki_gold"
                    else: r["evidence"], r["ev_type"] = top1, "wiki_top1"
                else:
                    r["evidence"], r["ev_type"] = top1, "wiki_top1"
        train.append(r)
        if i % 1000 == 0: print(f"[train {i}/{len(train_src)}] {time.time()-t0:.0f}s")
    dev = []
    for r in dev_src_rows:
        r = dict(r)
        if r["source"] == "ViWikiFC":
            ctx, _ = wmap[r["claim"].strip()]
            s, order = ranked(r["claim"], ctx)
            for k in (1, 2, 3): r[f"ev_top{k}"] = topk(s, order, k)
        dev.append(r)
    tw = {"top1": [], "top2": [], "top3": []}
    for i in range(len(W)):
        s, order = ranked(w_claims[i], w_ctx[i])
        for k in (1, 2, 3): tw[f"top{k}"].append(topk(s, order, k))
        if i % 500 == 0: print(f"[test ViWikiFC {i}/{len(W)}] {time.time()-t0:.0f}s")
    st["test_top1_phủ_gold"] = sum(covered(g, e) for g, e in zip(w_gold, tw["top1"]))
    st["test_top2_phủ_gold"] = sum(covered(g, e) for g, e in zip(w_gold, tw["top2"]))
    st["test_top3_phủ_gold"] = sum(covered(g, e) for g, e in zip(w_gold, tw["top3"]))
    DATA = {"train": train, "dev": dev, "test_wiki": tw, "stats": dict(st)}
    json.dump(DATA, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False)
    free_bge(); print("Đã lưu:", CACHE)

train_rows, dev_rows = DATA["train"], DATA["dev"]
print("Thống kê:", DATA["stats"])
wn = DATA["stats"].get("wiki_n", 0)
if wn: print(f"Recall@1 (câu top-1 phủ gold) trên train ViWikiFC: {DATA['stats']['top1_phủ_gold']/wn:.3f} | test ViWikiFC: top1={DATA['stats']['test_top1_phủ_gold']/len(W):.3f} top2={DATA['stats']['test_top2_phủ_gold']/len(W):.3f} top3={DATA['stats']['test_top3_phủ_gold']/len(W):.3f}")
print("Train:", len(train_rows), Counter(r["source"] for r in train_rows), Counter(r.get("ev_type", "?") for r in train_rows))
for r in [x for x in train_rows if x["source"] == "ViWikiFC"][:2]:
    print("\n[Ví dụ train ViWikiFC]", r["gold_label"], "|", r["ev_type"], "\n  CLAIM:", r["claim"][:150], "\n  EVID :", r["evidence"][:250])
assert Counter(r["source"] for r in train_rows)["ViWikiFC"] > 4000

# CELL 6 code
# ===== Model + prompt hoán vị + suy luận 1 forward =====
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from peft import LoraConfig, PeftModel, get_peft_model, prepare_model_for_kbit_training
from transformers import Trainer, TrainingArguments

tok = AutoTokenizer.from_pretrained(MODEL_NAME)
if tok.pad_token is None: tok.pad_token = tok.eos_token
LABEL_TOKEN_IDS = [tok.encode(l, add_special_tokens=False)[0] for l in LETTERS]
IM_END_ID = tok.convert_tokens_to_ids("<|im_end|>")
LABEL_DESC = {0: "Supports (evidence xác nhận đúng chi tiết của claim)",
              1: "Refutes (evidence mâu thuẫn rõ ràng với claim)",
              2: "Not_Enough_Information (evidence không đủ để xác nhận hay phản bác)"}
ALL_PERMS = list(itertools.permutations(range(3)))

def build_prompt_perm(claim, evidence, perm):
    ev_ids = tok(evidence, add_special_tokens=False)["input_ids"][:MAX_EVID_TOKENS]
    evidence = tok.decode(ev_ids)
    opts = "\n".join(f"{LETTERS[i]} = {LABEL_DESC[perm[i]]}" for i in range(3))
    content = ("Bạn là chuyên gia kiểm chứng thông tin tiếng Việt. Dựa CHỈ vào evidence dưới đây, hãy phân loại claim:\n"
               f"{opts}\n\nClaim: {claim}\nEvidence: {evidence}\n\n"
               "Chỉ trả lời bằng một chữ cái: A, B hoặc C.")
    return tok.apply_chat_template([{"role": "user", "content": content}], tokenize=False, add_generation_prompt=True)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME, device_map={"": 0},
    quantization_config=BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_compute_dtype=torch.float16,
                                           bnb_4bit_use_double_quant=True, bnb_4bit_quant_type="nf4"))

@torch.no_grad()
def letter_logits(prompts, batch_size=4):
    tok.padding_side = "left"
    model.eval(); model.config.use_cache = True
    order = np.argsort([len(p) for p in prompts])
    out = np.zeros((len(prompts), 3), dtype=np.float32)
    i = 0
    while i < len(order):
        idx = order[i:i + batch_size]
        enc = tok([prompts[j] for j in idx], return_tensors="pt", padding=True, add_special_tokens=False).to(model.device)
        try:
            try:
                lg = model(**enc, logits_to_keep=1).logits[:, -1, :]
            except TypeError:
                lg = model(**enc).logits[:, -1, :]
        except torch.cuda.OutOfMemoryError:
            del enc; gc.collect(); torch.cuda.empty_cache()
            if batch_size == 1: raise
            batch_size = max(1, batch_size // 2); print("OOM -> batch_size =", batch_size); continue
        out[idx] = lg[:, LABEL_TOKEN_IDS].float().cpu().numpy()
        i += len(idx); del enc, lg
    torch.cuda.empty_cache()
    return out

def predict_1fwd(rows, batch_size=4):
    L = letter_logits([build_prompt_perm(r["claim"], r["evidence"], (0, 1, 2)) for r in rows], batch_size)
    L = L - L.max(1, keepdims=True)
    return L - np.log(np.exp(L).sum(1, keepdims=True))        # log-softmax theo nhãn

print("Đã load model. VRAM (GB):", round(torch.cuda.memory_allocated() / 1e9, 2))
_chk = predict_1fwd(dev_rows[:8]); assert _chk.shape == (8, 3), _chk.shape
print("Forward OK")

# CELL 7 code
# ===== Train (bỏ qua nếu đã có adapter) =====
class ListDataset(torch.utils.data.Dataset):
    def __init__(self, items): self.items = items
    def __len__(self): return len(self.items)
    def __getitem__(self, i): return self.items[i]

def collate(batch):
    max_len = max(len(b["input_ids"]) for b in batch)
    input_ids, labels, attn = [], [], []
    for b in batch:
        pad = max_len - len(b["input_ids"])
        input_ids.append(b["input_ids"] + [tok.pad_token_id] * pad)
        labels.append(b["labels"] + [-100] * pad)
        attn.append([1] * len(b["input_ids"]) + [0] * pad)
    return {"input_ids": torch.tensor(input_ids), "labels": torch.tensor(labels), "attention_mask": torch.tensor(attn)}

ADAPTER_DIR = os.path.join(OUT_DIR, "final_adapter")
if os.path.exists(os.path.join(ADAPTER_DIR, "adapter_config.json")):
    print("Đã có adapter -> bỏ qua train"); model = PeftModel.from_pretrained(model, ADAPTER_DIR); model.eval()
else:
    perm_rng = random.Random(SEED)
    def build_example(row):
        perm = perm_rng.choice(ALL_PERMS)
        gold = LABEL2ID[row["gold_label"]]
        p_ids = tok(build_prompt_perm(row["claim"], row["evidence"], perm), add_special_tokens=False)["input_ids"]
        tgt = [LABEL_TOKEN_IDS[perm.index(gold)], IM_END_ID]
        return {"input_ids": p_ids + tgt, "labels": [-100] * len(p_ids) + tgt}
    examples = [build_example(r) for r in train_rows]
    lens = [len(e["input_ids"]) for e in examples]
    print("Số mẫu train:", len(examples), "| token TB:", int(np.mean(lens)), "| max:", max(lens))
    model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=True)
    model = get_peft_model(model, LoraConfig(
        r=16, lora_alpha=32, lora_dropout=0.05, bias="none", task_type="CAUSAL_LM",
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"]))
    model.print_trainable_parameters(); model.config.use_cache = False
    steps = math.ceil(len(examples) / (BS * ACCUM)) * EPOCHS
    print(f"total_steps={steps} (v5_noaug: 579; ~30-35 giây/step)")
    args = TrainingArguments(
        output_dir=OUT_DIR, per_device_train_batch_size=BS, gradient_accumulation_steps=ACCUM,
        num_train_epochs=EPOCHS, learning_rate=LR, lr_scheduler_type="cosine", warmup_steps=max(1, int(0.05 * steps)), fp16=True,
        logging_steps=10, save_steps=50, save_total_limit=2, optim="paged_adamw_8bit",
        gradient_checkpointing=True, gradient_checkpointing_kwargs={"use_reentrant": False},
        report_to="none", remove_unused_columns=False, seed=SEED)
    trainer = Trainer(model=model, args=args, train_dataset=ListDataset(examples), data_collator=collate)
    has_ckpt = len(glob.glob(os.path.join(OUT_DIR, "checkpoint-*"))) > 0
    print("Resume từ checkpoint:", has_ckpt)
    trainer.train(resume_from_checkpoint=True if has_ckpt else None)
    print("Loss theo step:", [(h["step"], round(h["loss"], 4)) for h in trainer.state.log_history if "loss" in h])
    model.save_pretrained(ADAPTER_DIR); tok.save_pretrained(ADAPTER_DIR)
    print("Đã lưu adapter:", ADAPTER_DIR)
    try: trainer.accelerator.free_memory()
    except Exception as e: print("free_memory bỏ qua:", e)
    trainer.optimizer = None; del trainer
gc.collect(); torch.cuda.empty_cache()

# CELL 8 code
# ===== DEV: chọn k cho ViWikiFC (theo dev, không nhìn test) =====
dev_y = np.array([LABEL2ID[r["gold_label"]] for r in dev_rows]); dev_srcs = np.array([r["source"] for r in dev_rows])
iw, iv = np.where(dev_srcs == "ViWikiFC")[0], np.where(dev_srcs == "ViFactCheck")[0]
dev_pp_v = predict_1fwd([{"claim": dev_rows[i]["claim"], "evidence": dev_rows[i]["evidence"]} for i in iv])   # ViFactCheck: evidence cũ
dev_pp_w = {}
for name in ("default", "top1", "top2", "top3"):
    key = "evidence" if name == "default" else "ev_" + name
    dev_pp_w[name] = predict_1fwd([{"claim": dev_rows[i]["claim"], "evidence": dev_rows[i][key]} for i in iw])
print(f"ViFactCheck dev (evidence cũ): acc={np.mean(dev_pp_v.argmax(1) == dev_y[iv]):.4f}")
print("ViWikiFC dev theo loại evidence:")
accw = {}
for name, pp_ in dev_pp_w.items():
    accw[name] = float(np.mean(pp_.argmax(1) == dev_y[iw])); print(f"  {name:<8} acc={accw[name]:.4f}  NEI recall={np.mean(pp_.argmax(1)[dev_y[iw]==2]==2):.4f}")
K_WIKI = max((1, 2, 3), key=lambda k: (accw[f"top{k}"], -k))
print("=> Chọn k =", K_WIKI, "theo dev")
dev_pp = np.zeros((len(dev_rows), 3), dtype=np.float32); dev_pp[iw] = dev_pp_w[f"top{K_WIKI}"]; dev_pp[iv] = dev_pp_v
np.save(os.path.join(CHECKPOINT_DIR, "dev_v6_1fwd.npy"), dev_pp)
dev_acc = float(np.mean(dev_pp.argmax(1) == dev_y))
print(f"DEV tổng (k={K_WIKI}) acc={dev_acc:.4f} macroF1={f1_score(dev_y, dev_pp.argmax(1), average='macro'):.4f} | tham chiếu dev: v3 0.8583, v5_noaug 0.8600, v5_aug 0.8450")

# CELL 9 code
# ===== TEST (một lần, với k đã chọn theo dev); chunk + resume =====
wk = DATA["test_wiki"][f"top{K_WIKI}"]
rows_test = [{"claim": c, "evidence": e} for c, e in zip(w_claims, wk)] + v_rows_test
PP_FILE = os.path.join(CHECKPOINT_DIR, "qlora_v6_test_1fwd.npy")
pp = list(np.load(PP_FILE)) if os.path.exists(PP_FILE) else []
print("Đã có", len(pp), "/", len(rows_test), "mẫu test"); t0 = time.time()
for start in range(len(pp), len(rows_test), 128):
    pp.extend(list(predict_1fwd(rows_test[start:start + 128])))
    np.save(PP_FILE, np.array(pp)); print(f"[{len(pp)}/{len(rows_test)}] {time.time()-t0:.0f}s")
pp = np.array(pp); pred = pp.argmax(1); ok = pred == test_y
acc_src = {s: float(ok[test_src == s].mean()) for s in ("ViWikiFC", "ViFactCheck")}
print(f"\n[v6, k={K_WIKI}] TEST acc={ok.mean():.4f} macroF1={f1_score(test_y, pred, average='macro'):.4f}")
V5N = {"ViWikiFC": 0.8192, "ViFactCheck": 0.8956}
for s in ("ViWikiFC", "ViFactCheck"):
    m = test_src == s; print(f"  {s:<12}: acc={acc_src[s]:.4f} macroF1={f1_score(test_y[m], pred[m], average='macro'):.4f} | v5_noaug: {V5N[s]:.4f} (chênh {100*(acc_src[s]-V5N[s]):+.2f})")
for i, l in enumerate(LABELS):
    m = test_y == i; print(f"  {l:<24}: {ok[m].mean():.4f} (n={m.sum()})")
print(confusion_matrix(test_y, pred))
from scipy.stats import binomtest
def mcnemar(a_ok, b_ok, na, nb):
    x, y_ = int((a_ok & ~b_ok).sum()), int((~a_ok & b_ok).sum())
    p = binomtest(min(x, y_), x + y_, 0.5).pvalue if x + y_ else 1.0
    print(f"  McNemar {na} vs {nb}: chỉ {na} đúng={x}, chỉ {nb} đúng={y_}, p={p:.4f}"); return p
def ld(n):
    f = find_opt(n)
    if not f: return None
    a = np.load(f); return a[:, 0] if a.ndim == 3 else a
prev = {k: ld(f) for k, f in (("v3", "qlora_v3_test_1fwd.npy"), ("v5_noaug", "qlora_v5_noaug_test_1fwd.npy"), ("v5_aug", "qlora_v5_aug_test_1fwd.npy"))}
for k, a in prev.items():
    if a is not None and len(a) == len(test_y): mcnemar(ok, a.argmax(1) == test_y, "v6", k)

# --- Oracle gold (CHỈ để báo cáo, không dùng để chọn gì) ---
og = predict_1fwd([{"claim": c, "evidence": g} for c, g in zip(w_claims, w_gold)]).argmax(1)
print(f"\n[ORACLE, chỉ báo cáo] ViWikiFC test với gold 1 câu: acc={np.mean(og == w_y):.4f} | evidence v6 chọn (k={K_WIKI}): acc={acc_src['ViWikiFC']:.4f}")

# CELL 10 code
# ===== ENSEMBLE (quy tắc đặt trước: chỉ dùng nếu dev hơn model đơn tốt nhất; nhìn test đúng một lần) =====
dev_m = {"v6": dev_pp}
for k, f in (("v3", "dev_v3_1fwd.npy"), ("v5_noaug", "dev_v5_noaug_1fwd.npy"), ("v5_aug", "dev_v5_aug_1fwd.npy")):
    a = ld(f)
    if a is not None and len(a) == len(dev_y) and prev.get(k) is not None: dev_m[k] = a
tst_m = {"v6": pp}; tst_m.update({k: prev[k] for k in dev_m if k != "v6"})
acc = lambda s, y_: float(np.mean(s.argmax(1) == y_))
for k in dev_m: print(f"DEV  {k:<9} {acc(dev_m[k], dev_y):.4f}")
ens_d = sum(dev_m.values()) / len(dev_m); best_single_dev = max(acc(v, dev_y) for v in dev_m.values())
print(f"DEV  ENSEMBLE({'+'.join(dev_m)}) {acc(ens_d, dev_y):.4f} (model đơn tốt nhất {best_single_dev:.4f})")
RES = {"v6_test_acc": float(ok.mean()), "v6_k": K_WIKI, "v6_dev_acc": dev_acc}
if len(dev_m) >= 2 and acc(ens_d, dev_y) > best_single_dev:
    ens_t = sum(tst_m.values()) / len(tst_m); ok_e = ens_t.argmax(1) == test_y
    print(f"TEST ENSEMBLE acc={ok_e.mean():.4f} macroF1={f1_score(test_y, ens_t.argmax(1), average='macro'):.4f}")
    for k in tst_m: print(f"TEST {k:<9} {acc(tst_m[k], test_y):.4f}")
    for s in ("ViWikiFC", "ViFactCheck"):
        m = test_src == s; print(f"  {s}: ens {acc(ens_t[m], test_y[m]):.4f}")
    for k in tst_m: mcnemar(ok_e, tst_m[k].argmax(1) == test_y, "ENSEMBLE", k)
    RES["ensemble_test_acc"] = float(ok_e.mean())
else:
    print("Ensemble không hơn model đơn trên dev -> không dùng, không xem test.")
json.dump(RES, open(os.path.join(CHECKPOINT_DIR, "qlora_v6_results.json"), "w"), indent=2)
print(f"\nXong sau {(time.time()-T_START)/3600:.1f} giờ. Nhớ Save Version để giữ file ở Output.")