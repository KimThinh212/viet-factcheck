# TEST INFRASTRUCTURE DOCUMENTATION (TEST_INFRA.md)

**Project:** Mô hình ngôn ngữ lớn cho Phát hiện tin giả và Kiểm chứng thông tin tiếng Việt  
**Component:** E2E Automated Verification Test Harness  
**Author:** Test Writer (`test_writer_e2e`)  
**Target File Under Test:** `E:\VanDe_AI\docs\TinGiaLLM_HoanChinh.docx`  
**Test Suite Script:** `E:\VanDe_AI\verify_final_doc.py`  
**Specification Baseline:** `ORIGINAL_REQUEST.md` (Criteria A1–A2, Requirements R1–R4), `PROJECT.md`  

---

## 1. Executive Summary & Architecture

The E2E Test Suite in `verify_final_doc.py` is an opaque-box, requirement-driven automated verification harness designed to validate the final compiled Word report against rigorous academic and institutional standards (HUIT). The harness combines high-level Document Object Model (DOM) traversal via `python-docx` with direct, low-level OpenXML schema parsing via Python's standard `zipfile` and `xml.etree.ElementTree` engines.

### Key Architectural Characteristics
- **Opaque-Box Independence:** The test suite does not depend on internal generator variables, build functions, or intermediary caches. It tests exclusively observable properties of the generated output artifact (`.docx`).
- **Dual-Layer Inspection Engine:**
  1. *High-Level DOM Layer:* Inspects sections, paragraph styles, margins, headers, footers, and table grids using `python-docx`.
  2. *Low-Level OpenXML Engine:* Inspects raw XML streams (`word/document.xml`, `[Content_Types].xml`, `_rels/.rels`, `word/footnotes.xml`) to verify namespaces, native Word OMML equation trees (`<m:oMath>`), XML page borders (`<w:pgBorders>`), and interactive bookmark/hyperlink anchors (`<w:bookmarkStart>`, `<w:hyperlink>`).
- **Deterministic Exit Codes:** Returns `0` on 100% pass across all 9 test suites; returns `1` immediately upon any assertion failure, ensuring immediate detectability in automated CI/CD pipelines.

---

## 2. Requirement Traceability Matrix

| Test Code | Suite Title | Target Requirement | Acceptance Criteria | Primary Verification Method |
| :--- | :--- | :--- | :--- | :--- |
| **TC01** | File Existence & Size | Protocol / Scope | A2 | Filesystem `os.path.getsize` > 512,000 bytes |
| **TC02** | Document Validity & OpenXML | Protocol / Scope | A2 | `zipfile` integrity + `docx.Document` load |
| **TC03** | Section Border Structure | R4 (Formatting) | A2 | Section 0 `w:pgBorders` present; Section 1 & 2 None |
| **TC04** | Page Margins & Geometry | R4 (HUIT Layout) | A2 | Left 3.0cm, Right/Top/Bottom 2.0cm (tolerance +-0.1cm) |
| **TC05** | Chapter Completeness | R4 (Structure) | A1, A2 | Headings for Chương 1 to 6 & Tài liệu tham khảo |
| **TC06** | Research Preservation | R4 (Preservation) | A1 | 7 baseline papers, Bảng 1.1, Bảng 2.1, 18 IEEE references |
| **TC07** | OMML Math Equations | R4 / Protocol | A2 | XML XPath query count of `<m:oMath>` >= 50 |
| **TC08** | Interactive Navigation | R4 / Protocol | A2 | Bookmarks >= 65, Hyperlinks >= 65, 0 broken link targets |
| **TC09** | Key Empirical Metrics | R1, R2, R3 | A1 | Regex validation of 10 empirical data finding groups |

---

## 3. Test Case Specifications

### TC01: File Existence & Minimum File Size
- **Objective:** Ensure the target document exists at the designated deliverable location and has sufficient volume indicating full document compilation.
- **Authoritative Source:** `ORIGINAL_REQUEST.md` (Verification Resources: "Kiểm tra dung lượng file > 500 KB").
- **Target Value:** Size strictly greater than 512,000 bytes (500 KB).
- **Assertions:**
  - `os.path.exists(doc_path) is True`
  - `os.path.getsize(doc_path) > 512000`
- **Failure Mode:** Missing file or truncated/empty file due to build abort.

### TC02: Document Validity & OpenXML Integrity
- **Objective:** Verify that the file is an uncorrupted, standard-compliant Microsoft Word OpenXML archive that can be opened by Word and programmatic parsers.
- **Authoritative Source:** `ORIGINAL_REQUEST.md` (Acceptance Criterion A2).
- **Assertions:**
  - File is a valid zip container (`zipfile.ZipFile`).
  - Contains mandatory OpenXML components: `word/document.xml`, `[Content_Types].xml`, `_rels/.rels`.
  - XML parsing of `word/document.xml` succeeds without syntax errors.
  - `docx.Document(doc_path)` loads successfully with `len(paragraphs) > 0`, `len(tables) > 0`, `len(sections) >= 3`.

### TC03: Section Border Structure
- **Objective:** Enforce HUIT professional layout rules: Decorative outer page borders must apply ONLY to cover pages (Section 0) and MUST NOT leak into preliminary pages (Section 1) or main chapters (Section 2).
- **Authoritative Source:** `ORIGINAL_REQUEST.md` (R4 & Verification Resources: "Section 0 có thuộc tính pgBorders, Section 1 và Section 2 không có pgBorders").
- **Assertions:**
  - `doc.sections[0]._sectPr.find('{.../wordprocessingml/2006/main}pgBorders') is not None`
  - `doc.sections[1]._sectPr.find('{.../wordprocessingml/2006/main}pgBorders') is None`
  - `doc.sections[2]._sectPr.find('{.../wordprocessingml/2006/main}pgBorders') is None`
  - All subsequent sections `doc.sections[i]` for $i \ge 1$ must be free of `pgBorders`.

### TC04: Page Margins & Paper Geometry
- **Objective:** Verify compliance with HUIT thesis formatting specifications for standard binding.
- **Authoritative Source:** `ORIGINAL_REQUEST.md` (R4: "lề trái 3.0 cm, lề phải/trên/dưới 2.0 cm").
- **Tolerances:** $\pm 0.1\text{ cm}$ ($\pm 2.83\text{ pt}$).
- **Assertions for each section:**
  - Left Margin: $85.05\text{ pt} \pm 2.85\text{ pt}$ ($[82.2, 87.9]\text{ pt}$, equivalent to $3.0 \pm 0.1\text{ cm}$).
  - Right Margin: $56.70\text{ pt} \pm 2.85\text{ pt}$ ($[53.8, 59.6]\text{ pt}$, equivalent to $2.0 \pm 0.1\text{ cm}$).
  - Top Margin: $56.70\text{ pt} \pm 2.85\text{ pt}$ ($[53.8, 59.6]\text{ pt}$, equivalent to $2.0 \pm 0.1\text{ cm}$).
  - Bottom Margin: $56.70\text{ pt} \pm 2.85\text{ pt}$ ($[53.8, 59.6]\text{ pt}$, equivalent to $2.0 \pm 0.1\text{ cm}$).

### TC05: Chapter Completeness
- **Objective:** Verify that the full academic structure is intact without missing chapters or omissions.
- **Authoritative Source:** `ORIGINAL_REQUEST.md` (Verification Resources: "Chương 1 đến Chương 6, Tài liệu tham khảo").
- **Assertions:**
  - Document contains Headings / Section markers for:
    1. Chương 1: Mở đầu
    2. Chương 2: Cơ sở lý thuyết và Các công trình liên quan
    3. Chương 3: Dữ liệu thực nghiệm và Phân tích định lượng EDA
    4. Chương 4: Phương pháp đề xuất: Hệ thống SER + TVC + RAG
    5. Chương 5: Kết quả thực nghiệm và Đánh giá
    6. Chương 6: Kết luận và Hướng phát triển
    7. Tài liệu tham khảo

### TC06: Research Preservation
- **Objective:** Ensure 100% preservation of literature survey baselines, core scientific distinction tables, and academic citations.
- **Authoritative Source:** `ORIGINAL_REQUEST.md` (R4, A1).
- **Assertions:**
  - Presence of 7 Baseline Studies:
    1. BM25 + InfoXLM-Large (ViWikiFC baseline)
    2. SemViQA / SemViQA Faster (SOTA ViWikiFC)
    3. ViFactCheck Baseline (AAAI 2025)
    4. ReINTEL SOTA Baseline (VLSP 2020)
    5. Program-FC (ACL 2023)
    6. Self-Checker / RAG-FactLLM (EMNLP 2024)
    7. LLM Direct Prompting (Ablation Baseline)
  - Presence of Bảng 1.1: "So sánh bản chất khoa học giữa Fake News Detection và Fact Verification".
  - Presence of Bảng 2.1: "Tổng hợp đối sánh toàn diện các phương pháp Baseline và đề xuất".
  - Presence of all 18 IEEE references: Citation markers `[1]` through `[18]` verified in document text and bibliography.

### TC07: Native OMML Math Equations
- **Objective:** Guarantee that all mathematical formulas, definitions, and inline symbols are rendered as native Word Office Math Markup Language (OMML) rather than plain text strings or raster images.
- **Authoritative Source:** `ORIGINAL_REQUEST.md` (R4, A2: "toàn bộ công thức toán học hiển thị chuẩn Word Equation OMML (<m:oMath>) >= 50").
- **Assertions:**
  - Count of `{http://schemas.openxmlformats.org/officeDocument/2006/math}oMath` elements across `word/document.xml`, `word/footnotes.xml`, and `word/endnotes.xml` is $\ge 50$.

### TC08: Interactive Navigation (Bookmarks & Hyperlinks)
- **Objective:** Ensure all Table of Contents (TOC), List of Tables (LOT), and List of Figures (LOF) entries are click-navigable via dynamic Word hyperlinks pointing to existing bookmarks.
- **Authoritative Source:** `ORIGINAL_REQUEST.md` (R4, A2: "Kiểm tra 65+ bookmarks và hyperlinks trong mục lục tương tác").
- **Assertions:**
  - Total content-defined bookmarks (`<w:bookmarkStart>`) $\ge 65$.
  - Total internal hyperlinks (`<w:hyperlink w:anchor="...">`) $\ge 65$.
  - Broken hyperlink count == 0: For every hyperlink anchor $A$, $A \in \{\text{all document bookmarks}\}$.

### TC09: Key Empirical Metrics Presence
- **Objective:** Verify the rigorous inclusion of all quantitative findings from `EDA_ViWikiFC_ViFactCheck.ipynb` and `BaoCaoTienDo_v2.docx`.
- **Authoritative Source:** `ORIGINAL_REQUEST.md` (R1, R2, R3, A1).
- **Assertions (10 Metric Groups):**
  1. *Sample Counts:* 3,538 (or 3.538) total samples, 2,091 ViWikiFC, 1,447 ViFactCheck.
  2. *Label Distribution:* ~34% Supports, ~33% Refutes, ~33% NEI across test datasets.
  3. *Context Length Disparity:* ViWikiFC (719 chars, 5.1 sents) vs ViFactCheck (3,164 chars, 20.7 sents).
  4. *Lexical Overlap / Jaccard:* ViFactCheck Supports 0.944, Refutes 0.891, NEI 0.819; ViWikiFC Supports 0.737.
  5. *Top 9 Press Sources & 12 Topics:* `baochinhphu`, `thanhnien`, `dantri`, `baotintuc`, `plo`, `tuoitre`, `nld`, `vnexpress`, `tienphong`, and 12 topics.
  6. *SemViQA Domain Gap:* 82.31% (ViWikiFC) vs 58.19% (ViFactCheck), -24.12% drop, BM25 prefilter +0.83%.
  7. *Retrieval Recall@5:* 99.7% – 100% on ViWikiFC.
  8. *Full Pipeline Results:* 46.52% overall (49.31% ViWikiFC, 42.50% ViFactCheck).
  9. *Error Analysis:* 6.5% JSON syntax/format error, small LLM "Supports bias" breakdown.
  10. *Gemma Benchmark Upper Bound:* Fine-tuned Gemma Macro-F1 89.90% (ViWikiFC) / 85.94% (ViFactCheck).

---

## 4. Execution Guide & CLI Options

### Environment Prerequisites
- Python 3.8+ (Windows, Linux, or macOS).
- Required Python Packages:
  ```bash
  pip install python-docx lxml
  ```

### Standard Execution
To verify the primary project deliverable at `docs/TinGiaLLM_HoanChinh.docx`:
```bash
python verify_final_doc.py
```

### Custom Path Override
To run verification against an arbitrary `.docx` file (e.g., during intermediate builds or regression checks):
```bash
python verify_final_doc.py path/to/document.docx
```

### Exit Codes
- `0`: All 9 test suites passed. The document is verified as 100% compliant with acceptance criteria A1 & A2.
- `1`: One or more test assertions failed. A diagnostic error breakdown is output to stdout.

---

## 5. Sample Diagnostic Output Format

```
================================================================================
  RUNNING E2E VERIFICATION TEST SUITE
  Target: E:\VanDe_AI\docs\TinGiaLLM_HoanChinh.docx
================================================================================

--- [TC01] Verifying File Existence & Minimum Size ---
[INFO] File exists. Path: E:\VanDe_AI\docs\TinGiaLLM_HoanChinh.docx
[INFO] Exact file size: 1,185,420 bytes (1157.64 KB / 1.13 MB)
[PASS] File size 1,185,420 bytes strictly exceeds 500 KB threshold (512,000 bytes).

--- [TC02] Verifying Document Validity & OpenXML Integrity ---
[PASS] File is a valid zip archive containing 42 entries.
[PASS] Found mandatory OpenXML entry: 'word/document.xml'.
[PASS] Found mandatory OpenXML entry: '[Content_Types].xml'.
[PASS] Found mandatory OpenXML entry: '_rels/.rels'.
[PASS] Successfully loaded and parsed 'word/document.xml'.
[INFO] Loaded with python-docx: 342 paragraphs, 18 tables, 3 sections.
[PASS] Document contains rich structure: 342 paragraphs, 18 tables, 3 sections.

...
================================================================================
  E2E VERIFICATION TEST SUMMARY REPORT
================================================================================
Test Code  | Status   | Category        | Test Description
--------------------------------------------------------------------------------
TC01       | [PASS]   | Delivery        | File Existence and Minimum File Size (> 500 KB)
TC02       | [PASS]   | Integrity       | Document Validity and OpenXML Integrity
TC03       | [PASS]   | Formatting      | Section Border Structure (Section 0 borders, Section 1 & 2 no borders)
TC04       | [PASS]   | Formatting      | Page Margins & Paper Geometry (Left 3.0cm, Right/Top/Bottom 2.0cm +-0.1cm)
TC05       | [PASS]   | Completeness    | Chapter Completeness (Chương 1 to 6 & Tài liệu tham khảo)
TC06       | [PASS]   | Preservation    | Research Preservation (7 Baselines, Bảng 1.1, Bảng 2.1, 18 IEEE References)
TC07       | [PASS]   | OMML Math       | OMML Math Equations Count (<m:oMath> elements >= 50)
TC08       | [PASS]   | Interactivity   | Interactive Navigation (Bookmarks >= 65, Hyperlinks >= 65, Valid Targets)
TC09       | [PASS]   | Empirical Data  | Key Empirical Metrics in Text & Tables

================================================================================
FINAL RESULT: 9/9 Test Suites Passed (100.0%).
>>> OVERALL STATUS: ALL ACCEPTANCE CRITERIA & REQUIREMENTS VERIFIED (PASS)
================================================================================
```

---

## 6. Audit & Escalation Protocol

In adherence to the Teamwork QA Protocol:
1. The Test Writer modifies **test code only** (`verify_final_doc.py`) and documentation (`TEST_INFRA.md`, `TEST_READY.md`).
2. Any test failures during milestone verification must be logged with verbatim diagnostic evidence and escalated to the implementing agents responsible for:
   - Data Layer (`build_report_data.py`)
   - Content & Equation Layer (`build_chapters.py`)
   - Document Assembly Layer (`build_full_report.py`)
3. The test harness must remain unmodified to preserve adversarial integrity and avoid facade passing.
