# CELL 0 markdown
# Notebook tổng hợp cuối: tái tạo mọi con số của báo cáo thực nghiệm (CHỈ CPU, ~1 phút)

Notebook này **không huấn luyện** và **không cần GPU**. Nó đọc các tệp dự đoán đã lưu (`*.npy`) của từng phiên bản và tính lại: accuracy, macro-F1, kết quả theo nguồn và theo nhãn, ma trận nhầm lẫn, kiểm định McNemar giữa mọi cặp mô hình, ensemble (quy tắc dev) kèm khoảng tin cậy bootstrap, rồi xuất bảng CSV và hình PNG. Cell cuối đối chiếu với các con số đã ghi trong báo cáo.

**Cách dùng trên Kaggle:** tạo notebook mới, bật **Internet = On** (để lấy nhãn test từ HuggingFace), **Accelerator = None**, rồi **Add Input** các Output đã chạy: `v3-ca` (v3), `v4v5c` (v5_noaug, v4_wiki), notebook đã chạy `v5_aug`, notebook đã chạy v6, notebook v2, và notebook zero-shot / v4_vfc nếu có. Mô hình nào thiếu tệp thì được bỏ qua và in cảnh báo. Chạy từ trên xuống, tải thư mục `/kaggle/working/final` về.

# CELL 1 code
import glob, json, os, itertools
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from datasets import load_dataset
from scipy.stats import binomtest
from sklearn.metrics import f1_score, confusion_matrix

OUT = "/kaggle/working/final"; os.makedirs(OUT, exist_ok=True)
LABELS = ["Supports", "Refutes", "Not_Enough_Information"]

def fo(n):
    h = glob.glob(f"/kaggle/working/**/{n}", recursive=True) + glob.glob(f"/kaggle/input/**/{n}", recursive=True)
    return h[0] if h else None
def ld(n):
    f = fo(n)
    if not f: return None
    a = np.load(f); return a[:, 0] if a.ndim == 3 else a          # (n,3,3)/(n,1,3) -> (n,3): hoán vị gốc, 1 forward

# --- nhãn ---
wiki = load_dataset("High-Will/ViWikiFC")["test"]; vfc = load_dataset("tranthaihoa/vifactcheck")["test"]
test_y = np.array([LABELS.index(r["gold_label"]) for r in wiki] + [int(r["labels"]) for r in vfc])
src = np.array(["ViWikiFC"] * len(wiki) + ["ViFactCheck"] * len(vfc))
dev_file = fo("qlora_v5_prepared.json") or fo("qlora_v6_prepared.json") or fo("qlora_v3_prepared.json")
dev_y = np.array([LABELS.index(r["gold_label"]) for r in json.load(open(dev_file, encoding="utf-8"))["dev"]]) if dev_file else None
print("Test:", len(test_y), "| Dev:", None if dev_y is None else len(dev_y))

# --- tệp dự đoán: tên -> (tệp test, tệp dev) ---
FILES = {
    "zero-shot":  ("zeroshot_test_1fwd.npy", None),
    "v2":         ("qlora_test_tta.npy", "dev_ft_tta.npy"),
    "v3":         ("qlora_v3_test_1fwd.npy", "dev_v3_1fwd.npy"),
    "v4_wiki":    ("qlora_v4_wiki_test_1fwd.npy", "dev_v4_wiki_1fwd.npy"),
    "v4_vfc":     ("qlora_v4_vfc_test_1fwd.npy", "dev_v4_vfc_1fwd.npy"),
    "v5_noaug":   ("qlora_v5_noaug_test_1fwd.npy", "dev_v5_noaug_1fwd.npy"),
    "v5_aug":     ("qlora_v5_aug_test_1fwd.npy", "dev_v5_aug_1fwd.npy"),
    "v6":         ("qlora_v6_test_1fwd.npy", "dev_v6_1fwd.npy"),
}
TEST, DEV = {}, {}
for k, (tf, df) in FILES.items():
    t = ld(tf); d = ld(df) if df else None
    if t is None or len(t) != len(test_y):
        print(f"[bỏ qua] {k}: thiếu hoặc lệch {tf}"); continue
    TEST[k] = t
    if d is not None and dev_y is not None and len(d) == len(dev_y): DEV[k] = d
print("Có dự đoán test:", list(TEST), "| có dev:", list(DEV))

# CELL 2 code
# ===== Bảng chính + theo nhãn + nhầm lẫn =====
acc = lambda s, y: float(np.mean(s.argmax(1) == y))
rows, perlabel, conf = [], [], {}
for k, s in TEST.items():
    p = s.argmax(1); ok = p == test_y
    rows.append({"mô hình": k, "ViWikiFC": 100 * ok[src == "ViWikiFC"].mean(), "ViFactCheck": 100 * ok[src == "ViFactCheck"].mean(),
                 "accuracy": 100 * ok.mean(), "macro_F1": 100 * f1_score(test_y, p, average="macro"),
                 "dev": 100 * acc(DEV[k], dev_y) if k in DEV else np.nan})
    perlabel.append({"mô hình": k, **{l: 100 * ok[test_y == i].mean() for i, l in enumerate(LABELS)}})
    conf[k] = confusion_matrix(test_y, p)
res = pd.DataFrame(rows).round(2); pl = pd.DataFrame(perlabel).round(2)
print(res.to_string(index=False)); print(); print(pl.to_string(index=False))
res.to_csv(f"{OUT}/results_table.csv", index=False); pl.to_csv(f"{OUT}/per_label_recall.csv", index=False)
with open(f"{OUT}/confusion_matrices.txt", "w") as f:
    for k, m in conf.items(): f.write(f"== {k} (hàng: nhãn thật; cột: dự đoán Supports, Refutes, NEI)\n{m}\n\n")

# CELL 3 code
# ===== McNemar giữa mọi cặp + ENSEMBLE (quy tắc dev) + bootstrap =====
names = list(TEST); OK = {k: TEST[k].argmax(1) == test_y for k in names}
def mcnemar(a, b):
    x, y_ = int((a & ~b).sum()), int((~a & b).sum())
    return x, y_, (binomtest(min(x, y_), x + y_, 0.5).pvalue if x + y_ else 1.0)
P = pd.DataFrame(index=names, columns=names, dtype=float)
for a, b in itertools.combinations(names, 2):
    P.loc[a, b] = P.loc[b, a] = mcnemar(OK[a], OK[b])[2]
print("p-value McNemar (hai chiều):"); print(P.round(4).to_string()); P.round(5).to_csv(f"{OUT}/mcnemar_pvalues.csv")

def ensemble(members):
    if not all(m in TEST for m in members): print("Thiếu mô hình cho ensemble", members); return None
    ens_t = sum(TEST[m] for m in members) / len(members)
    ok_e = ens_t.argmax(1) == test_y
    dev_ok = all(m in DEV for m in members)
    d_e = sum(DEV[m] for m in members) / len(members) if dev_ok else None
    print(f"\nENSEMBLE({'+'.join(members)}): test acc={100*ok_e.mean():.2f} macroF1={100*f1_score(test_y, ens_t.argmax(1), average='macro'):.2f} "
          f"| ViWikiFC {100*ok_e[src=='ViWikiFC'].mean():.2f} ViFactCheck {100*ok_e[src=='ViFactCheck'].mean():.2f}")
    if dev_ok:
        best = max(acc(DEV[m], dev_y) for m in members)
        print(f"  dev ensemble {100*acc(d_e, dev_y):.2f} vs model đơn tốt nhất {100*best:.2f} -> quy tắc dev: {'DÙNG' if acc(d_e, dev_y) > best else 'KHÔNG dùng'}")
    for m in members:
        x, y_, p = mcnemar(ok_e, OK[m]); print(f"  McNemar ENSEMBLE vs {m}: chỉ ensemble đúng={x}, chỉ {m} đúng={y_}, p={p:.4f}")
    rng = np.random.RandomState(0); bs = [ok_e[rng.randint(0, len(ok_e), len(ok_e))].mean() for _ in range(2000)]
    print(f"  khoảng tin cậy 95% bootstrap: [{100*np.percentile(bs, 2.5):.2f}, {100*np.percentile(bs, 97.5):.2f}]")
    print("  recall theo nhãn:", {l: float(round(100 * ok_e[test_y == i].mean(), 2)) for i, l in enumerate(LABELS)}); print(confusion_matrix(test_y, ens_t.argmax(1)))
    return ens_t
ens3 = ensemble(["v3", "v5_noaug", "v5_aug"])          # ensemble trong báo cáo
ens4 = ensemble(["v3", "v5_noaug", "v5_aug", "v6"])    # bản có v6 (không qua quy tắc dev)

# CELL 4 code
# ===== Hình PNG =====
ORDER = [m for m in ["zero-shot", "v2", "v3", "v5_noaug", "v5_aug", "v6"] if m in TEST]
r = res.set_index("mô hình")
fig, ax = plt.subplots(figsize=(9, 4)); x = np.arange(len(ORDER)); w = 0.27
for off, col, lab in ((-w, "ViWikiFC", "ViWikiFC"), (0, "ViFactCheck", "ViFactCheck"), (w, "accuracy", "Tổng")):
    b = ax.bar(x + off, [r.loc[m, col] for m in ORDER], w, label=lab)
    for rect in b: ax.text(rect.get_x() + rect.get_width() / 2, rect.get_height() + 0.5, f"{rect.get_height():.1f}", ha="center", fontsize=7, rotation=90)
ax.set_xticks(x); ax.set_xticklabels(ORDER); ax.set_ylim(40, 100); ax.set_ylabel("Accuracy (%)"); ax.legend(ncol=3, frameon=False)
fig.tight_layout(); fig.savefig(f"{OUT}/fig_accuracy.png", dpi=200); plt.close(fig)

pl2 = pl.set_index("mô hình"); fig, ax = plt.subplots(figsize=(8.5, 3.8)); x = np.arange(len(ORDER)); w = 0.26
for off, l in ((-w, "Supports"), (0, "Refutes"), (w, "Not_Enough_Information")):
    ax.bar(x + off, [pl2.loc[m, l] for m in ORDER], w, label=l)
ax.set_xticks(x); ax.set_xticklabels(ORDER); ax.set_ylim(0, 105); ax.set_ylabel("Recall (%)"); ax.legend(ncol=3, frameon=False, fontsize=8)
fig.tight_layout(); fig.savefig(f"{OUT}/fig_per_label.png", dpi=200); plt.close(fig)
print("Đã lưu hình và bảng vào", OUT)

# CELL 5 code
# ===== Đối chiếu với các con số trong báo cáo (sai lệch > 0,05 điểm sẽ được in ra) =====
REPORT = {"zero-shot": 55.91, "v2": 79.96, "v3": 84.43, "v4_wiki": 77.05, "v4_vfc": 76.94, "v5_noaug": 85.05, "v5_aug": 84.34, "v6": 85.42}
bad = 0
for k, v in REPORT.items():
    if k in r.index:
        d = r.loc[k, "accuracy"] - v
        print(f"{k:<10} tái tạo={r.loc[k, 'accuracy']:.2f}  báo cáo={v:.2f}  {'OK' if abs(d) <= 0.05 else '!! LỆCH ' + format(d, '+.2f')}"); bad += abs(d) > 0.05
if ens3 is not None:
    e = 100 * np.mean(ens3.argmax(1) == test_y); print(f"ensemble3  tái tạo={e:.2f}  báo cáo=85.87  {'OK' if abs(e - 85.87) <= 0.05 else '!! LỆCH'}"); bad += abs(e - 85.87) > 0.05
print("\nTất cả khớp báo cáo." if bad == 0 else f"\nCó {bad} chỗ lệch: kiểm tra lại đúng phiên bản tệp .npy.")

# CELL 6 code
final = {
    "table": json.loads(res.to_json(orient="records")),
    "per_label": json.loads(pl.to_json(orient="records")),
    "mcnemar_p": json.loads(P.round(5).to_json()),
    "confusion": {k: v.tolist() for k, v in conf.items()},
}
json.dump(final, open(f"{OUT}/final_results.json", "w"), ensure_ascii=False, indent=2)
print("Đã lưu", f"{OUT}/final_results.json")