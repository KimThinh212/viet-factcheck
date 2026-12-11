#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
verify_final_doc.py
===================
Automated E2E Verification & Audit Test Suite for HUIT Academic Report:
    "MÔ HÌNH NGÔN NGỮ LỚN CHO PHÁT HIỆN TIN GIẢ VÀ KIỂM CHỨNG THÔNG TIN TIẾNG VIỆT"
Target Deliverable:
    docs/TinGiaLLM_HoanChinh.docx (or custom path via CLI)

Specification & Authority:
    - ORIGINAL_REQUEST.md (Acceptance Criteria A1 & A2, Requirements R1 - R4)
    - PROJECT.md (§ Architecture, Milestones M1-M4, Feature Inventory F1-F19)
    - HUIT Academic Thesis Formatting Guidelines

Test Categories:
    TC01: File Existence & Minimum Size (> 500 KB / 512,000 bytes)
    TC02: Document Validity & OpenXML Integrity (python-docx loadable)
    TC03: Section Border Structure (Section 0 has pgBorders, Section 1 & 2 do NOT)
    TC04: Page Margins & Geometry (Left 3.0cm +-0.1cm; Right/Top/Bottom 2.0cm +-0.1cm)
    TC05: Chapter Completeness (Chương 1-6 & Tài liệu tham khảo)
    TC06: Research Preservation (7 Baseline Studies, Bảng 1.1, Bảng 2.1, 18 IEEE References)
    TC07: OMML Math Equations (Count of <m:oMath> elements >= 50)
    TC08: Interactive Navigation (Bookmarks >= 65, Hyperlinks >= 65, All Links Valid)
    TC09: Key Empirical Metrics (EDA Statistics, Experiments, Pipeline, Error Analysis, Benchmark)

Exit Codes:
    0: All test assertions PASSED (100% compliance)
    1: One or more test assertions FAILED
"""

import sys
import os
import re
import zipfile
import argparse
from typing import List, Dict, Tuple, Set, Optional
from xml.etree import ElementTree as ET

# Attempt importing python-docx
try:
    import docx
    from docx.shared import Pt, Mm, Inches
except ImportError:
    print("[CRITICAL] python-docx is not installed. Please install with: pip install python-docx")
    sys.exit(1)

# OpenXML Namespaces
NS = {
    'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
    'm': 'http://schemas.openxmlformats.org/officeDocument/2006/math',
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
}

# Default Target Document Path
DEFAULT_DOC_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), 'docs', 'TinGiaLLM_HoanChinh.docx'))


class TestResult:
    """Represents the outcome of a single test assertion."""
    def __init__(self, code: str, title: str, category: str):
        self.code = code
        self.title = title
        self.category = category
        self.passed = True
        self.messages: List[str] = []
        self.warnings: List[str] = []

    def fail(self, msg: str):
        self.passed = False
        self.messages.append(f"[FAIL] {msg}")

    def warn(self, msg: str):
        self.warnings.append(f"[WARN] {msg}")

    def info(self, msg: str):
        self.messages.append(f"[INFO] {msg}")

    def pass_check(self, msg: str):
        self.messages.append(f"[PASS] {msg}")


class DocxVerifier:
    """Comprehensive E2E Verification Engine for HUIT Word Documents."""

    def __init__(self, doc_path: str):
        self.doc_path = os.path.abspath(doc_path)
        self.results: List[TestResult] = []
        self.doc: Optional[docx.Document] = None
        self.doc_xml: Optional[str] = None
        self.xml_tree: Optional[ET.Element] = None
        self.zip_archive: Optional[zipfile.ZipFile] = None
        self.full_text_corpus: str = ""
        self.table_text_corpus: str = ""
        self.heading_list: List[str] = []
        self.bookmarks: Dict[str, str] = {}
        self.hyperlinks: List[Tuple[str, str]] = []

    def log_header(self, title: str):
        print("\n" + "=" * 80)
        print(f"  {title}")
        print("=" * 80)

    def run_all_tests(self) -> bool:
        """Executes all test suites in sequence and prints comprehensive reports."""
        self.log_header(f"RUNNING E2E VERIFICATION TEST SUITE\n  Target: {self.doc_path}")

        # Run Test Suites
        self.test_tc01_file_existence_and_size()

        # If file does not exist, stop further in-depth tests
        if not self.results[0].passed:
            self.print_summary()
            return False

        self.test_tc02_document_validity()
        if not self.results[1].passed:
            self.print_summary()
            return False

        # Load document text caches
        self._cache_document_contents()

        self.test_tc03_section_borders()
        self.test_tc04_page_margins()
        self.test_tc05_chapter_completeness()
        self.test_tc06_research_preservation()
        self.test_tc07_omml_math_equations()
        self.test_tc08_interactive_navigation()
        self.test_tc09_key_empirical_metrics()

        return self.print_summary()

    def _cache_document_contents(self):
        """Pre-processes and indexes document text, headings, tables, and XML elements."""
        try:
            # Extract paragraphs and headings
            body_texts = []
            for p in self.doc.paragraphs:
                txt = p.text.strip()
                if txt:
                    body_texts.append(txt)
                if p.style and p.style.name.startswith('Heading'):
                    self.heading_list.append(txt)

            # Extract tables
            tbl_texts = []
            for tbl in self.doc.tables:
                for row in tbl.rows:
                    row_txts = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                    if row_txts:
                        tbl_texts.append(" | ".join(row_txts))

            self.table_text_corpus = "\n".join(tbl_texts)

            # Extract header and footer text
            hf_texts = []
            for s in self.doc.sections:
                for hp in s.header.paragraphs:
                    if hp.text.strip():
                        hf_texts.append(hp.text.strip())
                for fp in s.footer.paragraphs:
                    if fp.text.strip():
                        hf_texts.append(fp.text.strip())

            # Combine all python-docx text
            self.full_text_corpus = "\n".join(body_texts + tbl_texts + hf_texts)

            # Extract XML Bookmarks and Hyperlinks
            if self.xml_tree is not None:
                # Bookmarks
                for bm in self.xml_tree.iter(f"{{{NS['w']}}}bookmarkStart"):
                    bm_name = bm.attrib.get(f"{{{NS['w']}}}name", "")
                    bm_id = bm.attrib.get(f"{{{NS['w']}}}id", "")
                    if bm_name:
                        self.bookmarks[bm_name] = bm_id

                # Hyperlinks
                for hl in self.xml_tree.iter(f"{{{NS['w']}}}hyperlink"):
                    anchor = hl.attrib.get(f"{{{NS['w']}}}anchor", "")
                    # Extract text inside hyperlink
                    hl_txt = "".join([t.text for t in hl.iter(f"{{{NS['w']}}}t") if t.text])
                    self.hyperlinks.append((anchor, hl_txt))

        except Exception as e:
            print(f"[ERROR] Failed during content caching: {e}")

    # =========================================================================
    # TC01: File Existence and File Size Check
    # =========================================================================
    def test_tc01_file_existence_and_size(self):
        res = TestResult("TC01", "File Existence and Minimum File Size (> 500 KB)", "Delivery")
        self.results.append(res)
        print("\n--- [TC01] Verifying File Existence & Minimum Size ---")

        if not os.path.exists(self.doc_path):
            res.fail(f"Target file does NOT exist at path: {self.doc_path}")
            return

        size_bytes = os.path.getsize(self.doc_path)
        size_kb = size_bytes / 1024.0
        size_mb = size_kb / 1024.0
        min_required_bytes = 512000  # 500 KB = 512,000 bytes

        res.info(f"File exists. Path: {self.doc_path}")
        res.info(f"Exact file size: {size_bytes:,} bytes ({size_kb:.2f} KB / {size_mb:.2f} MB)")

        if size_bytes > min_required_bytes:
            res.pass_check(f"File size {size_bytes:,} bytes strictly exceeds 500 KB threshold (512,000 bytes).")
        else:
            res.fail(f"File size {size_bytes:,} bytes is <= 500 KB ({min_required_bytes:,} bytes). Expected > 500 KB.")

    # =========================================================================
    # TC02: Document Validity & OpenXML Integrity
    # =========================================================================
    def test_tc02_document_validity(self):
        res = TestResult("TC02", "Document Validity and OpenXML Integrity", "Integrity")
        self.results.append(res)
        print("\n--- [TC02] Verifying Document Validity & OpenXML Integrity ---")

        # 1. Zip Archive check
        try:
            self.zip_archive = zipfile.ZipFile(self.doc_path, 'r')
            file_list = self.zip_archive.namelist()
            res.pass_check(f"File is a valid zip archive containing {len(file_list)} entries.")
        except Exception as e:
            res.fail(f"File is not a valid zip archive: {e}")
            return

        # 2. Check essential OpenXML files
        essential_files = ['word/document.xml', '[Content_Types].xml', '_rels/.rels']
        for ef in essential_files:
            if ef in file_list:
                res.pass_check(f"Found mandatory OpenXML entry: '{ef}'.")
            else:
                res.fail(f"Missing mandatory OpenXML entry: '{ef}'.")

        # 3. Read and parse document.xml
        try:
            self.doc_xml = self.zip_archive.read('word/document.xml').decode('utf-8')
            self.xml_tree = ET.fromstring(self.doc_xml)
            res.pass_check(f"Successfully loaded and parsed 'word/document.xml' ({len(self.doc_xml):,} chars).")
        except Exception as e:
            res.fail(f"Failed to parse 'word/document.xml': {e}")
            return

        # 4. Open via python-docx
        try:
            self.doc = docx.Document(self.doc_path)
            num_p = len(self.doc.paragraphs)
            num_t = len(self.doc.tables)
            num_s = len(self.doc.sections)
            res.info(f"Loaded with python-docx: {num_p} paragraphs, {num_t} tables, {num_s} sections.")

            if num_p > 0 and num_t > 0 and num_s >= 3:
                res.pass_check(f"Document contains rich structure: {num_p} paragraphs, {num_t} tables, {num_s} sections.")
            else:
                res.fail(f"Document structure too sparse: paragraphs={num_p}, tables={num_t}, sections={num_s} (expected >= 3 sections).")
        except Exception as e:
            res.fail(f"python-docx failed to open document: {e}")

    # =========================================================================
    # TC03: Section Border Structure
    # =========================================================================
    def test_tc03_section_borders(self):
        res = TestResult("TC03", "Section Border Structure (Section 0 borders, Section 1 & 2 no borders)", "Formatting")
        self.results.append(res)
        print("\n--- [TC03] Verifying Section Border Structure ---")

        if not self.doc or len(self.doc.sections) < 3:
            res.fail(f"Document has {len(self.doc.sections) if self.doc else 0} sections. Requires at least 3 sections.")
            return

        pg_borders_tag = f"{{{NS['w']}}}pgBorders"

        # Check Section 0: MUST have pgBorders
        sec0 = self.doc.sections[0]
        borders_0 = sec0._sectPr.find(pg_borders_tag)
        if borders_0 is not None:
            res.pass_check("Section 0 (Cover pages) has 'w:pgBorders' present.")
        else:
            res.fail("Section 0 (Cover pages) is MISSING 'w:pgBorders' decoration.")

        # Check Section 1: MUST NOT have pgBorders
        sec1 = self.doc.sections[1]
        borders_1 = sec1._sectPr.find(pg_borders_tag)
        if borders_1 is None:
            res.pass_check("Section 1 (Preliminary pages) does NOT have 'w:pgBorders' (Clean layout).")
        else:
            res.fail("Section 1 (Preliminary pages) unexpectedly CONTAINS 'w:pgBorders' (Border leakage).")

        # Check Section 2: MUST NOT have pgBorders
        sec2 = self.doc.sections[2]
        borders_2 = sec2._sectPr.find(pg_borders_tag)
        if borders_2 is None:
            res.pass_check("Section 2 (Main body chapters) does NOT have 'w:pgBorders' (Clean layout).")
        else:
            res.fail("Section 2 (Main body chapters) unexpectedly CONTAINS 'w:pgBorders' (Border leakage).")

        # Check any subsequent sections
        for idx in range(3, len(self.doc.sections)):
            sec_n = self.doc.sections[idx]
            b_n = sec_n._sectPr.find(pg_borders_tag)
            if b_n is not None:
                res.fail(f"Section {idx} unexpectedly CONTAINS 'w:pgBorders'.")
            else:
                res.pass_check(f"Section {idx} is clean without 'w:pgBorders'.")

    # =========================================================================
    # TC04: Page Margins & Geometry
    # =========================================================================
    def test_tc04_page_margins(self):
        res = TestResult("TC04", "Page Margins & Paper Geometry (Left 3.0cm, Right/Top/Bottom 2.0cm +-0.1cm)", "Formatting")
        self.results.append(res)
        print("\n--- [TC04] Verifying Page Margins (Left 3.0cm +-0.1cm, Others 2.0cm +-0.1cm) ---")

        if not self.doc:
            res.fail("Document not loaded.")
            return

        # Target in points:
        # 1 cm = 28.3465 pt
        # 3.0 cm = 85.05 pt; tolerance +-0.1 cm = +-2.83 pt (Range: [82.2, 87.9] pt)
        # 2.0 cm = 56.7 pt; tolerance +-0.1 cm = +-2.83 pt (Range: [53.8, 59.6] pt)
        TARGET_LEFT_PT = 85.05
        TARGET_OTHER_PT = 56.7
        TOLERANCE_PT = 2.85

        for idx, s in enumerate(self.doc.sections):
            left_pt = s.left_margin.pt
            right_pt = s.right_margin.pt
            top_pt = s.top_margin.pt
            bottom_pt = s.bottom_margin.pt

            left_cm = left_pt / 28.3465
            right_cm = right_pt / 28.3465
            top_cm = top_pt / 28.3465
            bottom_cm = bottom_pt / 28.3465

            res.info(f"Section {idx}: Left={left_cm:.2f}cm ({left_pt:.1f}pt), Right={right_cm:.2f}cm ({right_pt:.1f}pt), Top={top_cm:.2f}cm ({top_pt:.1f}pt), Bottom={bottom_cm:.2f}cm ({bottom_pt:.1f}pt)")

            # Check Left Margin
            if abs(left_pt - TARGET_LEFT_PT) <= TOLERANCE_PT:
                res.pass_check(f"Section {idx} Left margin = {left_cm:.2f} cm (matches 3.0 cm +- 0.1 cm).")
            else:
                res.fail(f"Section {idx} Left margin = {left_cm:.2f} cm ({left_pt:.1f} pt). Expected 3.0 cm (+-0.1 cm / {TARGET_LEFT_PT} pt).")

            # Check Right Margin
            if abs(right_pt - TARGET_OTHER_PT) <= TOLERANCE_PT:
                res.pass_check(f"Section {idx} Right margin = {right_cm:.2f} cm (matches 2.0 cm +- 0.1 cm).")
            else:
                res.fail(f"Section {idx} Right margin = {right_cm:.2f} cm ({right_pt:.1f} pt). Expected 2.0 cm (+-0.1 cm / {TARGET_OTHER_PT} pt).")

            # Check Top Margin
            if abs(top_pt - TARGET_OTHER_PT) <= TOLERANCE_PT:
                res.pass_check(f"Section {idx} Top margin = {top_cm:.2f} cm (matches 2.0 cm +- 0.1 cm).")
            else:
                res.fail(f"Section {idx} Top margin = {top_cm:.2f} cm ({top_pt:.1f} pt). Expected 2.0 cm (+-0.1 cm / {TARGET_OTHER_PT} pt).")

            # Check Bottom Margin
            if abs(bottom_pt - TARGET_OTHER_PT) <= TOLERANCE_PT:
                res.pass_check(f"Section {idx} Bottom margin = {bottom_cm:.2f} cm (matches 2.0 cm +- 0.1 cm).")
            else:
                res.fail(f"Section {idx} Bottom margin = {bottom_cm:.2f} cm ({bottom_pt:.1f} pt). Expected 2.0 cm (+-0.1 cm / {TARGET_OTHER_PT} pt).")

    # =========================================================================
    # TC05: Chapter Completeness Check
    # =========================================================================
    def test_tc05_chapter_completeness(self):
        res = TestResult("TC05", "Chapter Completeness (Chương 1 to 6 & Tài liệu tham khảo)", "Completeness")
        self.results.append(res)
        print("\n--- [TC05] Verifying Chapter Completeness ---")

        required_chapters = [
            ("Chương 1", r"(CHƯƠNG\s+1|Chương\s+1)"),
            ("Chương 2", r"(CHƯƠNG\s+2|Chương\s+2)"),
            ("Chương 3", r"(CHƯƠNG\s+3|Chương\s+3)"),
            ("Chương 4", r"(CHƯƠNG\s+4|Chương\s+4)"),
            ("Chương 5", r"(CHƯƠNG\s+5|Chương\s+5)"),
            ("Chương 6", r"(CHƯƠNG\s+6|Chương\s+6)"),
            ("Tài liệu tham khảo", r"(TÀI\s+LIỆU\s+THAM\s+KHẢO|Tài\s+liệu\s+tham\s+khảo)")
        ]

        full_corpus = self.full_text_corpus

        for chap_label, pat in required_chapters:
            # Check in Heading list first
            found_in_headings = any(re.search(pat, h, re.IGNORECASE) for h in self.heading_list)
            found_in_text = bool(re.search(pat, full_corpus, re.IGNORECASE))

            if found_in_headings or found_in_text:
                res.pass_check(f"Found mandatory chapter: '{chap_label}'.")
            else:
                res.fail(f"MISSING mandatory chapter: '{chap_label}' (pattern: {pat}).")

    # =========================================================================
    # TC06: Research Preservation Check
    # =========================================================================
    def test_tc06_research_preservation(self):
        res = TestResult("TC06", "Research Preservation (7 Baselines, Bảng 1.1, Bảng 2.1, 18 IEEE References)", "Preservation")
        self.results.append(res)
        print("\n--- [TC06] Verifying Research Preservation ---")

        full_corpus = self.full_text_corpus

        # 1. Check 7 Baseline Publications
        baselines = [
            ("Baseline 1: BM25 + InfoXLM", [r"InfoXLM", r"BM25.*InfoXLM", r"Nguyen et al\..*2024", r"ViWikiFC"]),
            ("Baseline 2: SemViQA", [r"SemViQA", r"Tran et al\..*2025"]),
            ("Baseline 3: ViFactCheck Baseline", [r"ViFactCheck", r"Le et al\..*2025", r"AAAI-?25"]),
            ("Baseline 4: ReINTEL", [r"ReINTEL", r"VLSP.*2020"]),
            ("Baseline 5: Program-FC", [r"Program-FC", r"Pan et al\..*2023"]),
            ("Baseline 6: Self-Checker", [r"Self-Checker", r"RAG-FactLLM", r"Wang et al\..*2024"]),
            ("Baseline 7: LLM Direct Prompting", [r"LLM Direct", r"Direct Prompting", r"Ablation.*RAG"])
        ]

        for b_name, patterns in baselines:
            matched = any(re.search(p, full_corpus, re.IGNORECASE) for p in patterns)
            if matched:
                res.pass_check(f"Research baseline preserved: '{b_name}'.")
            else:
                res.fail(f"MISSING research baseline: '{b_name}' (tested patterns: {patterns}).")

        # 2. Check Table 1.1 and Table 2.1
        tbl_1_1_match = bool(re.search(r"Bảng\s+1\.1", full_corpus, re.IGNORECASE))
        if tbl_1_1_match:
            res.pass_check("Found 'Bảng 1.1' (Phân định Fake News vs Fact Verification).")
        else:
            res.fail("MISSING 'Bảng 1.1' in document.")

        tbl_2_1_match = bool(re.search(r"Bảng\s+2\.1", full_corpus, re.IGNORECASE))
        if tbl_2_1_match:
            res.pass_check("Found 'Bảng 2.1' (Tổng hợp đối sánh 7 Baselines).")
        else:
            res.fail("MISSING 'Bảng 2.1' in document.")

        # 3. Check All 18 IEEE References
        # Check citation brackets [1] to [18]
        found_refs = 0
        missing_refs = []
        for i in range(1, 19):
            ref_pat = rf"\[{i}\]"
            if re.search(ref_pat, full_corpus):
                found_refs += 1
            else:
                missing_refs.append(f"[{i}]")

        if found_refs == 18:
            res.pass_check(f"All 18 IEEE reference indices [1] through [18] are present in the text/bibliography.")
        else:
            res.fail(f"Only found {found_refs}/18 IEEE references. Missing indices: {', '.join(missing_refs)}.")

        # Verify key reference authors/titles in bibliography
        key_biblio_entries = [
            ("[1] FEVER / Thorne", r"Thorne.*FEVER"),
            ("[2] RAG / Lewis", r"Lewis.*Retrieval-augmented"),
            ("[3] Okapi BM25 / Robertson", r"Robertson.*Okapi"),
            ("[4] BGE M3 / Chen", r"BGE\s*M3.*Chen"),
            ("[5] RRF / Cormack", r"Cormack.*Reciprocal rank fusion"),
            ("[6] Sentence-BERT / Reimers", r"Reimers.*Sentence-BERT"),
            ("[7] Qwen2.5 / Qwen Team", r"Qwen2\.5.*technical report"),
            ("[8] QLoRA / Dettmers", r"Dettmers.*QLoRA"),
            ("[9] ViWikiFC / Nguyen", r"Nguyen.*ViWikiFC"),
            ("[10] ViFactCheck / Le", r"Le.*ViFactCheck"),
            ("[11] SemViQA / Tran", r"Tran.*SemViQA"),
            ("[12] PhoBERT / Nguyen", r"PhoBERT"),
            ("[13] ReINTEL / VLSP", r"ReINTEL"),
            ("[14] Program-FC / Pan", r"Pan.*Program-FC"),
            ("[15] Self-Checker / Wang", r"Self-Checker"),
            ("[16] Liar / Wang", r"Liar"),
            ("[17] Fake news detection / Ahmed", r"Ahmed"),
            ("[18] Faiss / Johnson", r"Johnson.*Billion-scale")
        ]
        bib_found = 0
        for b_label, b_pat in key_biblio_entries:
            if re.search(b_pat, full_corpus, re.IGNORECASE):
                bib_found += 1
            else:
                res.warn(f"Bibliography entry for {b_label} not found with strict pattern '{b_pat}'.")
        res.info(f"Verified {bib_found}/{len(key_biblio_entries)} key IEEE bibliographic reference citations.")

    # =========================================================================
    # TC07: OMML Math Equations Check
    # =========================================================================
    def test_tc07_omml_math_equations(self):
        res = TestResult("TC07", "OMML Math Equations Count (<m:oMath> elements >= 50)", "OMML Math")
        self.results.append(res)
        print("\n--- [TC07] Verifying OMML Math Equations (<m:oMath> >= 50) ---")

        if not self.zip_archive or not self.doc_xml:
            res.fail("Document XML not available.")
            return

        # Find all <m:oMath> elements across document.xml and any footnotes/endnotes
        omath_tag = f"{{{NS['m']}}}oMath"
        omath_para_tag = f"{{{NS['m']}}}oMathPara"

        total_omath = 0
        total_omath_para = 0

        # Scan document.xml
        doc_omaths = self.xml_tree.findall(f".//{omath_tag}")
        doc_paras = self.xml_tree.findall(f".//{omath_para_tag}")
        total_omath += len(doc_omaths)
        total_omath_para += len(doc_paras)

        # Check footnotes/endnotes if present
        for extra in ['word/footnotes.xml', 'word/endnotes.xml']:
            if extra in self.zip_archive.namelist():
                try:
                    tree_extra = ET.fromstring(self.zip_archive.read(extra))
                    total_omath += len(tree_extra.findall(f".//{omath_tag}"))
                except Exception:
                    pass

        inline_omaths = total_omath - total_omath_para
        res.info(f"Total <m:oMath> elements discovered: {total_omath} (Display equations: {total_omath_para}, Inline equations/symbols: {inline_omaths})")

        MIN_OMATH = 50
        if total_omath >= MIN_OMATH:
            res.pass_check(f"OMML count {total_omath} meets the requirement of >= {MIN_OMATH} native Word equations.")
        else:
            res.fail(f"OMML count {total_omath} is BELOW the threshold of >= {MIN_OMATH} native Word equations (short by {MIN_OMATH - total_omath}).")

    # =========================================================================
    # TC08: Interactive Navigation Check
    # =========================================================================
    def test_tc08_interactive_navigation(self):
        res = TestResult("TC08", "Interactive Navigation (Bookmarks >= 65, Hyperlinks >= 65, Valid Targets)", "Interactivity")
        self.results.append(res)
        print("\n--- [TC08] Verifying Interactive Navigation (Bookmarks & Hyperlinks >= 65) ---")

        if not self.xml_tree:
            res.fail("XML tree not available.")
            return

        # 1. Evaluate Bookmarks
        all_bookmarks = set(self.bookmarks.keys())
        # Filter out MS Word internal bookmarks like _GoBack, _Toc...
        content_bookmarks = {bm for bm in all_bookmarks if not bm.startswith('_')}

        res.info(f"Total bookmarks: {len(all_bookmarks)} (Content-defined bookmarks: {len(content_bookmarks)})")

        MIN_BOOKMARKS = 65
        # We accept either total bookmarks >= 65 or content bookmarks >= 65
        bm_count_to_eval = len(content_bookmarks) if len(content_bookmarks) >= MIN_BOOKMARKS else len(all_bookmarks)

        if bm_count_to_eval >= MIN_BOOKMARKS:
            res.pass_check(f"Bookmark count {bm_count_to_eval} satisfies threshold >= {MIN_BOOKMARKS}.")
        else:
            res.fail(f"Bookmark count {bm_count_to_eval} is BELOW threshold >= {MIN_BOOKMARKS} (content bookmarks: {len(content_bookmarks)}).")

        # 2. Evaluate Internal Hyperlinks
        internal_hyperlinks = [hl for hl in self.hyperlinks if hl[0]]
        res.info(f"Total internal hyperlinks in TOC/LOT/LOF: {len(internal_hyperlinks)}")

        MIN_HYPERLINKS = 65
        if len(internal_hyperlinks) >= MIN_HYPERLINKS:
            res.pass_check(f"Internal hyperlink count {len(internal_hyperlinks)} satisfies threshold >= {MIN_HYPERLINKS}.")
        else:
            res.fail(f"Internal hyperlink count {len(internal_hyperlinks)} is BELOW threshold >= {MIN_HYPERLINKS} (found {len(internal_hyperlinks)}).")

        # 3. Check for Broken Hyperlinks (Dead Targets)
        broken_links = []
        valid_links = 0
        for anchor, txt in internal_hyperlinks:
            if anchor in all_bookmarks:
                valid_links += 1
            else:
                broken_links.append((anchor, txt))

        if len(broken_links) == 0 and valid_links > 0:
            res.pass_check(f"All {valid_links} hyperlinks point to valid, existing document bookmarks (Zero dead links).")
        elif len(broken_links) > 0:
            res.fail(f"Discovered {len(broken_links)} broken hyperlinks pointing to non-existent bookmarks!")
            for b_anchor, b_txt in broken_links[:5]:
                res.info(f"  Broken target: '{b_anchor}' (text: '{b_txt}')")
        else:
            res.fail("No valid hyperlinks found.")

    # =========================================================================
    # TC09: Key Empirical Metrics Check
    # =========================================================================
    def test_tc09_key_empirical_metrics(self):
        res = TestResult("TC09", "Key Empirical Metrics in Text & Tables", "Empirical Data")
        self.results.append(res)
        print("\n--- [TC09] Verifying Key Empirical Metrics Presence ---")

        full_corpus = self.full_text_corpus

        metric_checks = [
            # 1. Total Samples & Subsets
            ("1. Sample Counts (3.538 total, 2.091 ViWikiFC, 1.447 ViFactCheck)", [
                (r"(3[.,]538)", "Total test samples: 3,538 / 3.538"),
                (r"(2[.,]091)", "ViWikiFC test samples: 2,091 / 2.091"),
                (r"(1[.,]447)", "ViFactCheck test samples: 1,447 / 1.447")
            ]),

            # 2. Label Distribution (~34% Supports, 33% Refutes, 33% NEI)
            ("2. Balanced Label Distribution (~34% Supports, 33% Refutes, 33% NEI)", [
                (r"(34\s*%|34[.,][0-9]+\s*%)", "Supports distribution (~34% / 34.4% / 33.9% / 35.1%)"),
                (r"(33\s*%|33[.,][0-9]+\s*%)", "Refutes distribution (~33% / 33.2% / 33.8% / 32.3%)"),
                (r"(32[.,][0-9]+\s*%|33\s*%|33[.,][0-9]+\s*%)", "NEI distribution (~33% / 32.4% / 32.6%)")
            ]),

            # 3. Context Length Disparity
            ("3. Context & Sentence Length Disparity (719 vs 3.164 chars, 5.1 vs 20.7 sents)", [
                (r"\b719\b", "ViWikiFC mean length 719 chars"),
                (r"(3[.,]164)", "ViFactCheck mean length 3,164 / 3.164 chars"),
                (r"5[.,]1", "ViWikiFC 5.1 sentences/doc"),
                (r"20[.,]7", "ViFactCheck 20.7 sentences/doc")
            ]),

            # 4. Word Overlap / Jaccard
            ("4. Lexical Overlap / Jaccard Bias (0.944, 0.737, 0.891, 0.819)", [
                (r"0[.,]944", "ViFactCheck Supports overlap: 0.944"),
                (r"0[.,]737", "ViWikiFC Supports overlap: 0.737"),
                (r"0[.,]891", "ViFactCheck Refutes overlap: 0.891"),
                (r"0[.,]819", "ViFactCheck NEI overlap: 0.819")
            ]),

            # 5. Top 9 Press Sources & 12 Topics
            ("5. Top 9 Press Sources & 12 News Topics", [
                (r"(baochinhphu|Báo\s+Chính\s+phủ)", "Cổng TTĐT Chính phủ (234 bài)"),
                (r"(thanhnien|Thanh\s+Niên)", "Báo Thanh Niên (189 bài)"),
                (r"(dantri|Dân\s+trí)", "Báo Dân trí (176 bài)"),
                (r"(baotintuc|Báo\s+Tin\s+tức)", "Báo Tin tức TTXVN (165 bài)"),
                (r"(plo\.vn|Pháp\s+Luật\s+TP)", "Báo Pháp Luật TP.HCM (156 bài)"),
                (r"(tuoitre|Tuổi\s+Trẻ)", "Báo Tuổi Trẻ (153 bài)"),
                (r"(nld|Người\s+Lao\s+Động)", "Báo Người Lao Động (153 bài)"),
                (r"(vnexpress|VnExpress)", "Báo VnExpress (112 bài)"),
                (r"(tienphong|Tiền\s+Phong)", "Báo Tiền Phong (109 bài)"),
                (r"12\s+(chủ\s+đề|chuyên\s+mục|lĩnh\s+vực|nhóm\s+chủ\s+đề)", "12 News Topics")
            ]),

            # 6. SemViQA Investigation & BM25 Prefilter
            ("6. SemViQA Baseline & Domain Gap (82.31% vs 58.19%, -24.12%, BM25 +0.83%)", [
                (r"82[.,]31\s*%", "SemViQA ViWikiFC accuracy: 82.31%"),
                (r"58[.,]19\s*%", "SemViQA ViFactCheck accuracy: 58.19%"),
                (r"24[.,]12", "Domain drop: 24.12% / -24.12%"),
                (r"0[.,]83\s*%", "BM25 prefilter modest gain: +0.83%")
            ]),

            # 7. Recall@5 Performance
            ("7. Retrieval Recall@5 (~99.7% – 100%)", [
                (r"(99[.,]7\s*%|99[.,]7|100\s*%|100[.,]0\s*%)", "Recall@5: 99.7% - 100%")
            ]),

            # 8. Full Pipeline Results
            ("8. Full Pipeline Accuracy (46.52% overall, 49.31% ViWikiFC, 42.50% ViFactCheck)", [
                (r"46[.,]52\s*%", "Overall pipeline accuracy: 46.52%"),
                (r"49[.,]31\s*%", "ViWikiFC pipeline accuracy: 49.31%"),
                (r"42[.,]50\s*%", "ViFactCheck pipeline accuracy: 42.50%")
            ]),

            # 9. Systematic Error Analysis
            ("9. Error Analysis (6.5% JSON format errors, Supports bias)", [
                (r"6[.,]5\s*%", "JSON syntax/formatting error rate: 6.5%"),
                (r"(Supports\s+bias|thiên\s+lệch\s+Supports|thiên\s+vị\s+Supports)", "Small LLM Supports bias phenomenon")
            ]),

            # 10. Gemma Benchmark Upper Bound
            ("10. Fine-tuned Gemma Upper Bound (Macro F1 89.90% / 85.94%)", [
                (r"Gemma", "Gemma fine-tuned model reference"),
                (r"89[.,]90\s*%", "Gemma ViWikiFC Macro-F1: 89.90%"),
                (r"85[.,]94\s*%", "Gemma ViFactCheck Macro-F1: 85.94%")
            ])
        ]

        total_sub_checks = 0
        passed_sub_checks = 0

        for group_title, subchecks in metric_checks:
            group_failed = []
            for pat, desc in subchecks:
                total_sub_checks += 1
                if re.search(pat, full_corpus, re.IGNORECASE):
                    passed_sub_checks += 1
                else:
                    group_failed.append(f"{desc} (pattern: '{pat}')")

            if not group_failed:
                res.pass_check(f"Verified {group_title}.")
            else:
                res.fail(f"Deficiency in {group_title}: Missing items -> {'; '.join(group_failed)}")

        res.info(f"Sub-metrics verification rate: {passed_sub_checks}/{total_sub_checks} ({passed_sub_checks/total_sub_checks*100:.1f}%)")

    # =========================================================================
    # Diagnostic Reporting & Summary
    # =========================================================================
    def print_summary(self) -> bool:
        self.log_header("E2E VERIFICATION TEST SUMMARY REPORT")

        total_categories = len(self.results)
        passed_categories = sum(1 for r in self.results if r.passed)
        failed_categories = total_categories - passed_categories

        print(f"\n{'Test Code':<10} | {'Status':<8} | {'Category':<15} | {'Test Description'}")
        print("-" * 80)
        for r in self.results:
            status_str = "[PASS]" if r.passed else "[FAIL]"
            print(f"{r.code:<10} | {status_str:<8} | {r.category:<15} | {r.title}")

        print("\n" + "=" * 80)
        print("DETAILED LOGS & DIAGNOSTICS:")
        print("=" * 80)
        for r in self.results:
            print(f"\n>>> [{r.code}] {r.title} ({'PASSED' if r.passed else 'FAILED'})")
            for msg in r.messages:
                print(f"    {msg}")
            for w in r.warnings:
                print(f"    {w}")

        print("\n" + "=" * 80)
        print(f"FINAL RESULT: {passed_categories}/{total_categories} Test Suites Passed ({passed_categories/total_categories*100:.1f}%).")
        if failed_categories == 0 and total_categories >= 9:
            print(">>> OVERALL STATUS: ALL ACCEPTANCE CRITERIA & REQUIREMENTS VERIFIED (PASS)")
            print("=" * 80 + "\n")
            return True
        else:
            print(f">>> OVERALL STATUS: {failed_categories} TEST SUITE(S) FAILED (FAIL)")
            print("=" * 80 + "\n")
            return False


def main():
    parser = argparse.ArgumentParser(description="Automated E2E Verification Harness for HUIT Report docx.")
    parser.add_argument("doc_path", nargs="?", default=DEFAULT_DOC_PATH,
                        help=f"Path to the generated docx file (default: {DEFAULT_DOC_PATH})")
    args = parser.parse_args()

    verifier = DocxVerifier(args.doc_path)
    all_passed = verifier.run_all_tests()

    if all_passed:
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == '__main__':
    main()
