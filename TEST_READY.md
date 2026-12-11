# TEST SUITE READINESS DECLARATION (TEST_READY.md)

**Date:** 2026-09-24  
**Author:** Test Writer (`test_writer_e2e`)  
**Status:** **READY FOR EXECUTION & AUDIT**  
**Harness File:** `E:\VanDe_AI\verify_final_doc.py`  
**Infrastructure Documentation:** `E:\VanDe_AI\TEST_INFRA.md`  
**Target Deliverable:** `E:\VanDe_AI\docs\TinGiaLLM_HoanChinh.docx`  

---

## 1. Readiness Summary

The automated, opaque-box, requirement-driven E2E verification test suite for the project **"MÔ HÌNH NGÔN NGỮ LỚN CHO PHÁT HIỆN TIN GIẢ VÀ KIỂM CHỨNG THÔNG TIN TIẾNG VIỆT"** is fully authored, structurally verified, and ready for deployment.

The test suite directly operationalizes all acceptance criteria (**A1 & A2**) and technical requirements (**R1, R2, R3, R4**) defined in `ORIGINAL_REQUEST.md` and `PROJECT.md`.

---

## 2. Test Suite Matrix & Verification Coverage

| Test Code | Scope | Target Requirement | Pass Criteria / Threshold | Status |
| :--- | :--- | :--- | :--- | :---: |
| **TC01** | Delivery | Protocol / Scope | File exists and size > 512,000 bytes (500 KB) | **READY** |
| **TC02** | Integrity | Acceptance A2 | Valid zip archive, contains `word/document.xml`, opens via `python-docx` | **READY** |
| **TC03** | Formatting | R4 / A2 | Section 0 has `pgBorders`; Section 1 & 2 have NO `pgBorders` | **READY** |
| **TC04** | Formatting | R4 / A2 | Left margin 3.0cm ($\pm 0.1$cm), Right/Top/Bottom 2.0cm ($\pm 0.1$cm) | **READY** |
| **TC05** | Completeness| R4 / A1 | All 7 sections present: Chương 1 to 6 & Tài liệu tham khảo | **READY** |
| **TC06** | Preservation| R4 / A1 | 7 baseline papers, Bảng 1.1, Bảng 2.1, and all 18 IEEE references | **READY** |
| **TC07** | OMML Math | R4 / A2 | Count of native Word `<m:oMath>` equations $\ge 50$ | **READY** |
| **TC08** | Navigation | R4 / A2 | Bookmarks $\ge 65$, Hyperlinks in TOC/LOT/LOF $\ge 65$, 0 dead links | **READY** |
| **TC09** | Empirical Data| R1, R2, R3 / A1 | 10 empirical data groups (3,538 samples, overlap, SemViQA, Pipeline, Gemma) | **READY** |

---

## 3. How to Execute the Test Suite

### Command Line
```bash
python E:\VanDe_AI\verify_final_doc.py
```
*(Optionally provide a custom document path: `python verify_final_doc.py <path_to_docx>`)*

### Expected Return Behavior
- **Return Code `0`:** All 9 test suites passed. The document is verified as 100% compliant with HUIT format and project requirements.
- **Return Code `1`:** At least one test assertion failed. Verifier outputs detailed logs specifying the exact missing metric, broken link, or formatting anomaly.

---

## 4. Current Milestone Status & Handoff Note

- **Harness Implementation:** 100% complete and self-contained.
- **Next Milestone Steps:**
  1. Milestone 1 (Data Layer): Update empirical constants and survey tables in `build_report_data.py`.
  2. Milestone 2 (Content Layer): Integrate EDA discourse, Qwen2.5/Prompt v2 architecture, experimental results, and $\ge 50$ OMML equations in `build_chapters.py`.
  3. Milestone 3 (Assembly): Compile document with 3-section layout, Section 0 borders, 65+ interactive bookmarks/hyperlinks to `docs/TinGiaLLM_HoanChinh.docx`.
  4. Milestone 4 (Verification & Audit): Execute `verify_final_doc.py` to obtain full audit verification.
