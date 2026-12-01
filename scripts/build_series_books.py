import os, re, json, time
from collections import Counter, defaultdict
import jsonschema

REPO = r"C:\Users\고보민\.gemini\antigravity\scratch\great-writing-foundations-blueprint"

BOOKS_CFG = [
    {
        "slug": "book-1",
        "book_id": "BOOK_002",
        "book_title": "Great Writing 1: Great Sentences for Great Paragraphs",
        "edition": "Fourth Edition",
        "authors": ["Keith S. Folse", "April Muchmore-Vokoun", "Elena Vestri Solomon"],
        "publisher": "National Geographic Learning",
        "source_pdf": "GREAT WRITING1.pdf",
        "file_size_bytes": 151646000,
        "total_pages": 286,
        "offset": 16,
        "cefr": "A2 (High-Beginner)",
        "accent_primary": "#0066A4",
        "accent_secondary": "#9B3A2E",
        "units": [
            {"unit_id": "FRONT_MATTER", "unit_number": None, "title": "Front Matter (Title, Contents, Scope & Sequence, Overview)", "pdf_start_page": 1, "pdf_end_page": 17, "printed_start_page": "i", "printed_end_page": "xvii", "grammar_focus": None, "writing_focus": None},
            {"unit_id": "UNIT_001", "unit_number": 1, "title": "Understanding Sentence Basics", "pdf_start_page": 18, "pdf_end_page": 47, "printed_start_page": 2, "printed_end_page": 31, "grammar_focus": "Subjects, Verbs, Objects, Fragments, Be, Prepositions at/on/in", "writing_focus": "What Is a Sentence?, Capitalization, Editing, Journal Writing"},
            {"unit_id": "UNIT_002", "unit_number": 2, "title": "Understanding Paragraph Basics", "pdf_start_page": 48, "pdf_end_page": 85, "printed_start_page": 32, "printed_end_page": 69, "grammar_focus": "Adjectives, Word Order, Subject/Object Pronouns, Possessive Adjectives", "writing_focus": "Topic Sentence, Body, Concluding Sentence"},
            {"unit_id": "UNIT_003", "unit_number": 3, "title": "Writing about the Present", "pdf_start_page": 86, "pdf_end_page": 113, "printed_start_page": 70, "printed_end_page": 97, "grammar_focus": "Simple Present, There Is/Are, Compound Sentences, A/An", "writing_focus": "Writing about the Present"},
            {"unit_id": "UNIT_004", "unit_number": 4, "title": "Writing about the Past", "pdf_start_page": 114, "pdf_end_page": 143, "printed_start_page": 98, "printed_end_page": 127, "grammar_focus": "Simple Past Regular & Irregular, Past of Be, Complex Sentences", "writing_focus": "Writing about the Past"},
            {"unit_id": "UNIT_005", "unit_number": 5, "title": "Describing Actions", "pdf_start_page": 144, "pdf_end_page": 167, "printed_start_page": 128, "printed_end_page": 151, "grammar_focus": "Present Progressive, Adverbs of Manner, Connectors", "writing_focus": "Describing Actions in Progress"},
            {"unit_id": "UNIT_006", "unit_number": 6, "title": "Writing about the Future", "pdf_start_page": 168, "pdf_end_page": 195, "printed_start_page": 152, "printed_end_page": 179, "grammar_focus": "Be Going To, Will, Time Clauses, Articles", "writing_focus": "Writing about Future Plans & Predictions"},
            {"unit_id": "UNIT_007", "unit_number": 7, "title": "Writing Complex Sentences with Adjective Clauses", "pdf_start_page": 196, "pdf_end_page": 221, "printed_start_page": 180, "printed_end_page": 205, "grammar_focus": "Adjective Clauses (who, which, that), Modals", "writing_focus": "Sentence Variety with Adjective Clauses"},
            {"unit_id": "UNIT_008", "unit_number": 8, "title": "Pulling It All Together and Preparing for More", "pdf_start_page": 222, "pdf_end_page": 244, "printed_start_page": 206, "printed_end_page": 228, "grammar_focus": "Integrated Grammar Review", "writing_focus": "Paragraph-to-Essay Transition"},
            {"unit_id": "WRITERS_HANDBOOK", "unit_number": None, "title": "Brief Writer's Handbook", "pdf_start_page": 245, "pdf_end_page": 266, "printed_start_page": 229, "printed_end_page": 250, "grammar_focus": "Grammar, Punctuation, Spelling, AWL Reference", "writing_focus": "Editing & Mechanics"},
            {"unit_id": "APPENDICES", "unit_number": None, "title": "Appendices (Building Better Sentences, Extra Activities, Peer Editing)", "pdf_start_page": 267, "pdf_end_page": 283, "printed_start_page": 251, "printed_end_page": 267, "grammar_focus": "Sentence Combining & Extra Practice", "writing_focus": "Peer Editing Samples"},
            {"unit_id": "INDEX", "unit_number": None, "title": "Index", "pdf_start_page": 284, "pdf_end_page": 286, "printed_start_page": 268, "printed_end_page": 270, "grammar_focus": None, "writing_focus": None},
        ]
    },
    {
        "slug": "book-2",
        "book_id": "BOOK_003",
        "book_title": "Great Writing 2: Great Paragraphs",
        "edition": "Fourth Edition",
        "authors": ["Keith S. Folse", "April Muchmore-Vokoun", "Elena Vestri Solomon"],
        "publisher": "National Geographic Learning",
        "source_pdf": "Great Writing 2.pdf",
        "file_size_bytes": 178992000,
        "total_pages": 322,
        "offset": 18,
        "cefr": "A2–B1 (Low-Intermediate)",
        "accent_primary": "#0066A4",
        "accent_secondary": "#9A5B36",
        "units": [
            {"unit_id": "FRONT_MATTER", "unit_number": None, "title": "Front Matter (Cover, Copyright, Contents, Scope & Sequence, Overview)", "pdf_start_page": 1, "pdf_end_page": 19, "printed_start_page": "i", "printed_end_page": "xix", "grammar_focus": None, "writing_focus": None},
            {"unit_id": "UNIT_001", "unit_number": 1, "title": "Paragraphs", "pdf_start_page": 20, "pdf_end_page": 49, "printed_start_page": 2, "printed_end_page": 31, "grammar_focus": "Simple Present, Subject-Verb Agreement", "writing_focus": "Four Features of a Good Paragraph"},
            {"unit_id": "UNIT_002", "unit_number": 2, "title": "Developing Ideas for Writing a Paragraph", "pdf_start_page": 50, "pdf_end_page": 63, "printed_start_page": 32, "printed_end_page": 45, "grammar_focus": "Descriptive Adjectives, Subject/Object Pronouns", "writing_focus": "Brainstorming & Idea Generation"},
            {"unit_id": "UNIT_003", "unit_number": 3, "title": "Topic Sentences", "pdf_start_page": 64, "pdf_end_page": 87, "printed_start_page": 46, "printed_end_page": 69, "grammar_focus": "Commas, Complex Sentences", "writing_focus": "Controlling Ideas & Effective Topic Sentences"},
            {"unit_id": "UNIT_004", "unit_number": 4, "title": "Supporting and Concluding Sentences", "pdf_start_page": 88, "pdf_end_page": 111, "printed_start_page": 70, "printed_end_page": 93, "grammar_focus": "Pronoun Reference, Sentence Fragments", "writing_focus": "Supporting Details & Concluding Sentences"},
            {"unit_id": "UNIT_005", "unit_number": 5, "title": "Paragraph Review", "pdf_start_page": 112, "pdf_end_page": 133, "printed_start_page": 94, "printed_end_page": 115, "grammar_focus": "Articles, Proofreading Review", "writing_focus": "Unity, Coherence & Paragraph Revision"},
            {"unit_id": "UNIT_006", "unit_number": 6, "title": "Definition Paragraphs", "pdf_start_page": 134, "pdf_end_page": 155, "printed_start_page": 116, "printed_end_page": 137, "grammar_focus": "Adjective Clauses, Simple Adjective Clauses", "writing_focus": "Writing Extended Definitions"},
            {"unit_id": "UNIT_007", "unit_number": 7, "title": "Process Paragraphs", "pdf_start_page": 156, "pdf_end_page": 171, "printed_start_page": 138, "printed_end_page": 153, "grammar_focus": "Sequence Words, Imperatives", "writing_focus": "Step-by-Step Process Writing"},
            {"unit_id": "UNIT_008", "unit_number": 8, "title": "Descriptive Paragraphs", "pdf_start_page": 172, "pdf_end_page": 197, "printed_start_page": 154, "printed_end_page": 179, "grammar_focus": "Adjectives, Prepositions of Location, Denotation/Connotation", "writing_focus": "Sensory Descriptive Writing"},
            {"unit_id": "UNIT_009", "unit_number": 9, "title": "Opinion Paragraphs", "pdf_start_page": 198, "pdf_end_page": 215, "printed_start_page": 180, "printed_end_page": 197, "grammar_focus": "Word Forms, Fact vs. Opinion", "writing_focus": "Persuasive Opinion Paragraphs"},
            {"unit_id": "UNIT_010", "unit_number": 10, "title": "Narrative Paragraphs", "pdf_start_page": 216, "pdf_end_page": 239, "printed_start_page": 198, "printed_end_page": 221, "grammar_focus": "Simple Past vs. Past Progressive", "writing_focus": "Chronological Narrative Writing"},
            {"unit_id": "UNIT_011", "unit_number": 11, "title": "Paragraphs in an Essay: Putting It All Together", "pdf_start_page": 240, "pdf_end_page": 260, "printed_start_page": 222, "printed_end_page": 242, "grammar_focus": "Essay Connectors & Transitions", "writing_focus": "Five-Paragraph Essay Architecture"},
            {"unit_id": "WRITERS_HANDBOOK", "unit_number": None, "title": "Brief Writer's Handbook with Activities", "pdf_start_page": 261, "pdf_end_page": 299, "printed_start_page": 243, "printed_end_page": 281, "grammar_focus": "7-Step Writing Process, Grammar, Citations, AWL", "writing_focus": "Editing & Mechanics"},
            {"unit_id": "APPENDICES", "unit_number": None, "title": "Appendices (Building Better Sentences, Peer Editing)", "pdf_start_page": 300, "pdf_end_page": 318, "printed_start_page": 282, "printed_end_page": 300, "grammar_focus": "Sentence Combining Practice", "writing_focus": "Peer Editing Sheet Sample"},
            {"unit_id": "INDEX", "unit_number": None, "title": "Index", "pdf_start_page": 319, "pdf_end_page": 322, "printed_start_page": 301, "printed_end_page": 304, "grammar_focus": None, "writing_focus": None},
        ]
    }
]

def to_roman(n):
    vals = [(10,"x"),(9,"ix"),(5,"v"),(4,"iv"),(1,"i")]
    res = ""
    for v, s in vals:
        while n >= v:
            res += s; n -= v
    return res

def get_unit(units, pno):
    for u in units:
        if u["pdf_start_page"] <= pno <= u["pdf_end_page"]:
            return u
    return units[-1]

def classify_page(pno, u, vis, ocr_lines):
    uid = u["unit_id"]
    joined = " ".join(l.get("text", "") for l in ocr_lines).upper()
    if uid == "FRONT_MATTER":
        if pno == 1: return "cover_title", "TPL_COVER_TITLE", "SEC_FRONT", "Book cover / title page."
        if "CONTENTS" in joined: return "table_of_contents", "TPL_FRONT_MATTER", "SEC_FRONT", "Table of Contents."
        if "SCOPE AND SEQUENCE" in joined: return "scope_and_sequence", "TPL_FRONT_MATTER", "SEC_FRONT", "Curriculum Scope and Sequence matrix."
        return "preface_overview", "TPL_FRONT_MATTER", "SEC_FRONT", "Front matter overview and series introduction."
    if uid == "WRITERS_HANDBOOK":
        return "handbook_reference", "TPL_HANDBOOK_REFERENCE", "SEC_HANDBOOK", "Brief Writer's Handbook reference & editing practice."
    if uid == "APPENDICES":
        return "appendix_practice", "TPL_GRAMMAR_ACTIVITY", "SEC_APPENDICES", "Appendix: Building Better Sentences & Peer Editing."
    if uid == "INDEX":
        return "index_page", "TPL_INDEX", "SEC_INDEX", "Alphabetical index."

    if pno == u["pdf_start_page"]:
        return "unit_opener_left", "TPL_UNIT_OPENER_LEFT", "SEC_OPENER", f"Unit {u['unit_number']} left opener with hero photograph and objectives."
    if pno == u["pdf_start_page"] + 1:
        return "unit_opener_right", "TPL_UNIT_OPENER_RIGHT", "SEC_OPENER", f"Unit {u['unit_number']} right opener with continuation photo and Freewrite."
    if "BUILDING BETTER VOCABULARY" in joined:
        return "vocabulary_grid", "TPL_VOCAB_GRID", "SEC_VOCAB", f"Unit {u['unit_number']} Building Better Vocabulary (Word Associations, Collocations, Parts of Speech)."
    if "BUILDING BETTER SENTENCES" in joined:
        return "sentences_workshop", "TPL_SENTENCES_WORKSHOP", "SEC_SENTENCES", f"Unit {u['unit_number']} Building Better Sentences workshop."
    if "ORIGINAL STUDENT WRITING" in joined or "TIMED WRITING" in joined or "PEER EDITING" in joined:
        return "writing_production", "TPL_WRITING_PRODUCTION", "SEC_WRITING", f"Unit {u['unit_number']} Original Student Writing, Peer Editing & Timed Writing."
    if "GRAMMAR FOR WRITING" in joined:
        return "grammar_intro", "TPL_GRAMMAR_INTRO", "SEC_GRAMMAR", f"Unit {u['unit_number']} Grammar for Writing rules and structured tables."
    return "grammar_activity", "TPL_GRAMMAR_ACTIVITY", "SEC_PRACTICE", f"Unit {u['unit_number']} guided writing, model paragraphs, and practice activities."

def classify_line(txt, y_mm, h_mm, page_type):
    t_up = txt.strip().upper()
    if y_mm > 248:
        if re.fullmatch(r"[0-9]{1,3}|[ivxIVX]{1,4}", txt.strip()):
            return "page_number", "folio", "STYLE_PAGE_NUMBER", True
        return "running_footer", "footer", "STYLE_FOOTER", True
    if any(k in t_up for k in ("GRAMMAR FOR WRITING", "BUILDING BETTER VOCABULARY", "BUILDING BETTER SENTENCES", "ORIGINAL STUDENT WRITING", "CONTENTS", "SCOPE AND SEQUENCE", "BRIEF WRITER")) and y_mm < 55:
        return "section_title", "heading", "STYLE_SECTION_TITLE", True
    if re.match(r"^ACTIVITY\s+\d+", t_up):
        return "activity_header", "activity", "STYLE_ACTIVITY_HEADER", False
    if re.match(r"^\d+\.\s+", txt.strip()):
        return "exercise_item", "exercise", "STYLE_EXERCISE_ITEM", False
    if page_type in ("unit_opener_left", "unit_opener_right"):
        if y_mm < 70: return "unit_title", "heading", "STYLE_UNIT_TITLE", False
        if y_mm > 205: return "opener_text", "objective", "STYLE_OBJECTIVES", False
        return "photo_caption", "caption", "STYLE_CAPTION", False
    if h_mm > 5.5 and y_mm < 80:
        return "subsection_title", "heading", "STYLE_SUBSECTION_TITLE", False
    return "body_text", "body", "STYLE_GRAMMAR_BODY", False

def build_book(cfg):
    t0 = time.time()
    broot = os.path.join(REPO, "books", cfg["slug"])
    for sub in ["data/original/pages", "data/original/units", "data/architecture", "data/design", "data/components", "data/learning", "data/reproduction"]:
        os.makedirs(os.path.join(broot, sub), exist_ok=True)

    with open(os.path.join(broot, "scripts", "visual_meta.json"), encoding="utf-8") as f:
        vis_by_p = {v["pdf_page"]: v for v in json.load(f)}
    with open(os.path.join(broot, "scripts", "ocr_raw.json"), encoding="utf-8") as f:
        ocr_by_p = {o["pdf_page"]: o for o in json.load(f)}

    pages_master = []
    pages_by_unit = defaultdict(list)
    page_type_counts = Counter()
    layout_counts = Counter()
    text_index_entries = []
    total_blocks = 0
    total_chars = 0
    offset = cfg["offset"]
    n_pages = cfg["total_pages"]

    for pno in range(1, n_pages + 1):
        u = get_unit(cfg["units"], pno)
        vis = vis_by_p[pno]
        ocr = ocr_by_p.get(pno, {"lines": [], "pixel_width": vis["pixel_width"], "pixel_height": vis["pixel_height"]})
        w_px = ocr.get("pixel_width") or vis["pixel_width"] or 991
        h_px = ocr.get("pixel_height") or vis["pixel_height"] or 1298
        w_mm, h_mm = vis["width_mm"], vis["height_mm"]

        printed_page = to_roman(pno) if pno <= (offset + 1) else (pno - offset)
        page_type, layout_id, section_id, purpose = classify_page(pno, u, vis, ocr.get("lines", []))

        raw_lines = sorted(ocr.get("lines", []), key=lambda l: (round(l["y"] / 14.0), l["x"]))
        text_blocks = []
        for idx, l in enumerate(raw_lines, 1):
            txt = l.get("text", "").strip()
            if not txt: continue
            x_mm = round(l["x"] / w_px * w_mm, 2)
            y_mm = round(l["y"] / h_px * h_mm, 2)
            bw_mm = round(max(l["w"] / w_px * w_mm, 1.0), 2)
            bh_mm = round(max(l["h"] / h_px * h_mm, 1.0), 2)
            ctype, content_type, style_id, is_fixed = classify_line(txt, y_mm, bh_mm, page_type)
            norm = re.sub(r"\s+", " ", txt)
            text_blocks.append({
                "block_id": f"BLOCK_{idx:03d}",
                "component_type": ctype,
                "content_type": content_type,
                "original_text": txt,
                "normalized_text": norm,
                "position": {"x": x_mm, "y": y_mm, "width": bw_mm, "height": bh_mm, "unit": "mm"},
                "style_id": style_id,
                "slot_id": None if is_fixed else f"slot_{ctype}_{idx:03d}",
                "is_fixed": is_fixed,
                "ocr_corrected": False,
                "confidence": 0.88
            })

        page_obj = {
            "page_id": f"PAGE_{pno:03d}",
            "page_number": pno,
            "printed_page": printed_page,
            "unit_id": u["unit_id"],
            "section_id": section_id,
            "page_type": page_type,
            "pedagogical_purpose": purpose,
            "layout_id": layout_id,
            "source_image": vis["image_path"],
            "dimensions": {"width_mm": w_mm, "height_mm": h_mm, "width_pt": vis["width_pt"], "height_pt": vis["height_pt"]},
            "visual_flags": {"has_top_bar": vis["has_top_bar"], "is_full_bleed": vis["is_full_bleed"], "non_white_ratio": vis["non_white_ratio"]},
            "reading_order": [b["block_id"] for b in text_blocks],
            "text_blocks": text_blocks,
            "image_regions": vis["image_regions"]
        }

        with open(os.path.join(broot, "data/original/pages", f"page_{pno:03d}.json"), "w", encoding="utf-8") as f:
            json.dump(page_obj, f, ensure_ascii=False, indent=2)

        pages_master.append(page_obj)
        pages_by_unit[u["unit_id"]].append(page_obj)
        page_type_counts[page_type] += 1
        layout_counts[layout_id] += 1
        total_blocks += len(text_blocks)
        full_txt = " ".join(b["normalized_text"] for b in text_blocks)
        total_chars += len(full_txt)
        text_index_entries.append({
            "page_id": page_obj["page_id"],
            "page_number": pno,
            "printed_page": printed_page,
            "unit_id": u["unit_id"],
            "page_type": page_type,
            "block_count": len(text_blocks),
            "snippet": full_txt[:260],
            "full_text": full_txt
        })

    w0, h0 = vis_by_p[1]["width_mm"], vis_by_p[1]["height_mm"]
    wp0, hp0 = vis_by_p[1]["width_pt"], vis_by_p[1]["height_pt"]
    core_units = [u for u in cfg["units"] if u["unit_number"] is not None]

    # Master JSON
    master_obj = {
        "schema_version": "1.0.0",
        "book_id": cfg["book_id"],
        "book_title": cfg["book_title"],
        "edition": cfg["edition"],
        "authors": cfg["authors"],
        "publisher": cfg["publisher"],
        "source": {"file_name": cfg["source_pdf"], "total_pages": n_pages, "page_width": w0, "page_height": h0, "unit": "mm", "is_scanned": True, "dpi": 300},
        "units": [{"unit_id": u["unit_id"], "unit_number": u["unit_number"], "title": u["title"], "pdf_start_page": u["pdf_start_page"], "pdf_end_page": u["pdf_end_page"], "printed_start_page": u["printed_start_page"], "printed_end_page": u["printed_end_page"], "page_count": u["pdf_end_page"] - u["pdf_start_page"] + 1} for u in cfg["units"]],
        "pages": pages_master
    }
    with open(os.path.join(broot, "data/original/original_textbook_master.json"), "w", encoding="utf-8") as f:
        json.dump(master_obj, f, ensure_ascii=False)

    # Metadata JSON
    meta_obj = {
        "schema_version": "1.0.0",
        "book_id": cfg["book_id"],
        "book_title": cfg["book_title"],
        "edition": cfg["edition"],
        "authors": cfg["authors"],
        "publisher": cfg["publisher"],
        "source_pdf": cfg["source_pdf"],
        "file_size_bytes": cfg["file_size_bytes"],
        "total_pages": n_pages,
        "page_dimensions_mm": {"width": w0, "height": h0},
        "page_dimensions_pt": {"width": wp0, "height": hp0},
        "is_scanned": True,
        "scan_producer": "SAMSUNG MFP (PDF - 300X300 dpi)",
        "ocr_engine": "Windows.Media.Ocr + OpenCV Visual Region Analysis",
        "pagination_offset": offset,
        "unit_count": len(core_units),
        "total_text_blocks": total_blocks,
        "total_extracted_chars": total_chars,
        "gold_verified_pages": [core_units[0]["pdf_start_page"], core_units[0]["pdf_start_page"] + 1],
        "page_type_distribution": dict(page_type_counts),
        "layout_distribution": dict(layout_counts),
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S")
    }
    with open(os.path.join(broot, "data/original/book_metadata.json"), "w", encoding="utf-8") as f:
        json.dump(meta_obj, f, ensure_ascii=False, indent=2)

    # Unit JSONs
    for u in cfg["units"]:
        u_pages = pages_by_unit[u["unit_id"]]
        with open(os.path.join(broot, "data/original/units", f"{u['unit_id'].lower()}.json"), "w", encoding="utf-8") as f:
            json.dump({
                "unit_id": u["unit_id"], "unit_number": u["unit_number"], "title": u["title"],
                "pdf_start_page": u["pdf_start_page"], "pdf_end_page": u["pdf_end_page"],
                "printed_start_page": u["printed_start_page"], "printed_end_page": u["printed_end_page"],
                "page_count": len(u_pages), "grammar_focus": u.get("grammar_focus"), "writing_focus": u.get("writing_focus"),
                "page_ids": [p["page_id"] for p in u_pages], "pages": u_pages
            }, f, ensure_ascii=False, indent=2)

    # Text Index
    with open(os.path.join(broot, "data/original/text_index.json"), "w", encoding="utf-8") as f:
        json.dump({"schema_version": "1.0.0", "book_id": cfg["book_id"], "total_pages": n_pages, "pages": text_index_entries}, f, ensure_ascii=False)

    # Architecture JSONs
    fm = cfg["units"][0]
    u_first, u_last = core_units[0]["pdf_start_page"], core_units[-1]["pdf_end_page"]
    hb = [u for u in cfg["units"] if u["unit_id"] == "WRITERS_HANDBOOK"][0]
    ap = [u for u in cfg["units"] if u["unit_id"] == "APPENDICES"][0]
    ix = [u for u in cfg["units"] if u["unit_id"] == "INDEX"][0]

    arch_obj = {
        "schema_version": "1.0.0",
        "book_id": cfg["book_id"],
        "book_title": f"{cfg['book_title']} ({cfg['edition']})",
        "total_pages": n_pages,
        "pagination_rule": f"pdf_page = printed_page + {offset} (for pages {u_first}-{n_pages})",
        "macro_sections": [
            {"id": "FRONT_MATTER", "label": "Front Matter", "pdf_range": [fm["pdf_start_page"], fm["pdf_end_page"]], "page_count": fm["pdf_end_page"] - fm["pdf_start_page"] + 1},
            {"id": "CORE_UNITS", "label": f"{len(core_units)} Instructional Units", "pdf_range": [u_first, u_last], "page_count": u_last - u_first + 1},
            {"id": "WRITERS_HANDBOOK", "label": "Brief Writer's Handbook", "pdf_range": [hb["pdf_start_page"], hb["pdf_end_page"]], "page_count": hb["pdf_end_page"] - hb["pdf_start_page"] + 1},
            {"id": "APPENDICES_INDEX", "label": "Appendices & Index", "pdf_range": [ap["pdf_start_page"], ix["pdf_end_page"]], "page_count": ix["pdf_end_page"] - ap["pdf_start_page"] + 1}
        ],
        "units": [
            {
                "unit_id": u["unit_id"], "unit_number": u["unit_number"], "title": u["title"],
                "pdf_range": [u["pdf_start_page"], u["pdf_end_page"]],
                "printed_range": [u["printed_start_page"], u["printed_end_page"]],
                "page_count": u["pdf_end_page"] - u["pdf_start_page"] + 1,
                "phonics": u.get("writing_focus") or "Academic Writing",
                "grammar_focus": u.get("grammar_focus") or ""
            } for u in core_units
        ],
        "page_type_distribution": dict(page_type_counts)
    }
    with open(os.path.join(broot, "data/architecture/book_architecture.json"), "w", encoding="utf-8") as f:
        json.dump(arch_obj, f, ensure_ascii=False, indent=2)

    with open(os.path.join(broot, "data/architecture/page_templates.json"), "w", encoding="utf-8") as f:
        json.dump({
            "schema_version": "1.0.0", "book_id": cfg["book_id"],
            "templates": [{"layout_id": k, "name": k.replace("TPL_", "").replace("_", " ").title(), "count": v} for k, v in layout_counts.most_common()]
        }, f, ensure_ascii=False, indent=2)

    # Copy shared structural templates (design/components/learning) customized with book_id & trim size
    for rel in [
        "data/architecture/component_tree.json",
        "data/architecture/dependency_map.json",
        "data/design/typography.json",
        "data/design/styles.json",
        "data/components/components.json",
        "data/learning/sentence_rules.json",
        "data/learning/exercise_patterns.json"
    ]:
        with open(os.path.join(REPO, rel), encoding="utf-8") as sf:
            obj = json.load(sf)
        obj["book_id"] = cfg["book_id"]
        with open(os.path.join(broot, rel), "w", encoding="utf-8") as df:
            json.dump(obj, df, ensure_ascii=False, indent=2)

    # Book-specific design tokens, colors, grid
    with open(os.path.join(REPO, "data/design/design_tokens.json"), encoding="utf-8") as sf:
        dt = json.load(sf)
    dt["book_id"] = cfg["book_id"]
    dt["book_title"] = f"{cfg['book_title']} ({cfg['edition']})"
    dt["tokens"]["page"]["width_mm"] = w0
    dt["tokens"]["page"]["height_mm"] = h0
    dt["tokens"]["page"]["width_pt"] = wp0
    dt["tokens"]["page"]["height_pt"] = hp0
    dt["tokens"]["color"]["brand_teal_primary"] = cfg["accent_primary"]
    dt["tokens"]["color"]["brand_teal_dark"] = cfg["accent_secondary"]
    with open(os.path.join(broot, "data/design/design_tokens.json"), "w", encoding="utf-8") as df:
        json.dump(dt, df, ensure_ascii=False, indent=2)

    with open(os.path.join(REPO, "data/design/colors.json"), encoding="utf-8") as sf:
        col = json.load(sf)
    col["book_id"] = cfg["book_id"]
    col["palette"][0]["hex"] = cfg["accent_primary"]
    col["palette"][1]["hex"] = cfg["accent_secondary"]
    with open(os.path.join(broot, "data/design/colors.json"), "w", encoding="utf-8") as df:
        json.dump(col, df, ensure_ascii=False, indent=2)

    with open(os.path.join(REPO, "data/design/grid_system.json"), encoding="utf-8") as sf:
        gs = json.load(sf)
    gs["book_id"] = cfg["book_id"]
    gs["page_size_mm"] = {"width": w0, "height": h0}
    with open(os.path.join(broot, "data/design/grid_system.json"), "w", encoding="utf-8") as df:
        json.dump(gs, df, ensure_ascii=False, indent=2)

    # Book-specific learning_structure, grammar_rules, vocabulary_rules
    with open(os.path.join(broot, "data/learning/learning_structure.json"), "w", encoding="utf-8") as f:
        json.dump({
            "schema_version": "1.0.0", "book_id": cfg["book_id"],
            "target_level": {"cefr": cfg["cefr"], "audience": "Academic English writing learners", "pedagogical_model": "Model Analysis -> Grammar for Writing -> Building Better Vocabulary -> Building Better Sentences -> Original Student Writing"},
            "unit_pedagogical_cycle": [
                {"stage": 1, "section_id": "SEC_OPENER", "name": "Unit Opener & Freewrite", "pages_per_unit": 2, "purpose": "Visual schema activation, unit goals, and diagnostic freewrite."},
                {"stage": 2, "section_id": "SEC_WRITING_MODEL", "name": "Writing Focus & Model Analysis", "pages_per_unit": "6-12", "purpose": "Analyze authentic model paragraphs, topic/supporting/concluding sentences, and rhetorical patterns."},
                {"stage": 3, "section_id": "SEC_GRAMMAR", "name": "Grammar for Writing", "pages_per_unit": "6-10", "purpose": "Targeted sentence/clause grammar rules with editing practice."},
                {"stage": 4, "section_id": "SEC_VOCAB", "name": "Building Better Vocabulary", "pages_per_unit": "3-4", "purpose": "Word Associations, Collocations, and Parts of Speech academic vocabulary drills."},
                {"stage": 5, "section_id": "SEC_WRITING", "name": "Original Student Writing & Timed Writing", "pages_per_unit": "4-6", "purpose": "Scaffolded original writing, Peer Editing, Photo Topic, and Timed Writing."}
            ]
        }, f, ensure_ascii=False, indent=2)

    with open(os.path.join(broot, "data/learning/grammar_rules.json"), "w", encoding="utf-8") as f:
        json.dump({
            "schema_version": "1.0.0", "book_id": cfg["book_id"],
            "grammar_scope_and_sequence": [{"unit": u["unit_number"], "topic": u["title"], "subtopics": [s.strip() for s in (u.get("grammar_focus") or "").split(",") if s.strip()]} for u in core_units],
            "presentation_rules": {"rule_explanation_max_words": 90, "always_pair_rule_with_table": True, "bold_target_forms_in_examples": True}
        }, f, ensure_ascii=False, indent=2)

    with open(os.path.join(broot, "data/learning/vocabulary_rules.json"), "w", encoding="utf-8") as f:
        json.dump({
            "schema_version": "1.0.0", "book_id": cfg["book_id"],
            "phonics_curriculum_14_units": [{"unit": u["unit_number"], "sound": u["title"], "ipa": "AWL / Collocations", "primary_spellings": ["Word Associations", "Using Collocations", "Parts of Speech"]} for u in core_units],
            "generation_rules": {"academic_word_focus": True, "recycle_in_writing": True, "cefr_band": cfg["cefr"]}
        }, f, ensure_ascii=False, indent=2)

    # Book-specific sample reproduction payload (Unit 1 opener + core templates)
    u1_start = core_units[0]["pdf_start_page"]
    sample_repro = {
        "project_id": f"REPRO_{cfg['book_id']}",
        "target_book_id": cfg["book_id"],
        "theme": "Sustainable Cities & Ocean Innovation",
        "cefr_level": cfg["cefr"],
        "generated_without_pdf": True,
        "units": [{
            "unit_id": "UNIT_001",
            "new_title": core_units[0]["title"],
            "new_theme": "Eco-Architecture & Smart Transit",
            "pages": [
                {
                    "page_id": f"PAGE_{u1_start:03d}", "printed_page": 2, "layout_id": "TPL_UNIT_OPENER_LEFT",
                    "slots": {
                        "unit_number": 1, "unit_title": core_units[0]["title"],
                        "photo_prompt": "Aerial view of a green rooftop garden tower in Singapore at sunrise",
                        "objectives": [
                            f"Master {core_units[0]['title'].lower()} structure",
                            "Apply academic collocations and editing techniques",
                            "Write a cohesive paragraph about a sustainable city"
                        ]
                    }
                },
                {
                    "page_id": f"PAGE_{u1_start+1:03d}", "printed_page": 3, "layout_id": "TPL_UNIT_OPENER_RIGHT",
                    "slots": {
                        "photo_caption": "Vertical forest apartments in a coastal metropolis",
                        "freewrite_prompt": "Write five sentences describing how nature and cities work together in this photo."
                    }
                },
                {
                    "page_id": f"PAGE_{u1_start+2:03d}", "printed_page": 4, "layout_id": "TPL_GRAMMAR_INTRO",
                    "slots": {
                        "section_title": "GRAMMAR FOR WRITING",
                        "subsection_title": core_units[0]["title"],
                        "intro_text": "Strong academic writing relies on clear clause structure and unified ideas:",
                        "bullet_points": [
                            "Every sentence requires a clear subject and main verb",
                            "Supporting sentences connect directly to the controlling idea",
                            "Consistent punctuation and capitalization ensure readability"
                        ],
                        "closing_intro": "Study how the subject, verb, and controlling idea work together in each model sentence.",
                        "table_headers": ["SENTENCE", "SUBJECT", "VERB"],
                        "table_rows": [
                            ["Solar panels power the green library.", "Solar panels", "power"],
                            ["Urban parks cool busy neighborhoods.", "Urban parks", "cool"],
                            ["Electric ferries cross the harbor quietly.", "Electric ferries", "cross"]
                        ],
                        "punctuation_note": "Check every sentence for subject-verb agreement and end punctuation before finalizing your paragraph.",
                        "examples": [
                            "Singapore designs gardens on tall buildings. (statement)",
                            "How can cities reduce heat naturally? (question)"
                        ],
                        "photo_caption": "Architects inspect rainwater gardens atop a municipal transit hub.",
                        "running_footer": f"4   UNIT 1 • {core_units[0]['title']}"
                    }
                }
            ]
        }]
    }
    with open(os.path.join(broot, "data/reproduction/sample_new_unit1.json"), "w", encoding="utf-8") as f:
        json.dump(sample_repro, f, ensure_ascii=False, indent=2)

    # Validate against Schemas
    with open(os.path.join(REPO, "data/schemas/original_textbook.schema.json"), encoding="utf-8") as f:
        m_schema = json.load(f)
    with open(os.path.join(REPO, "data/schemas/page.schema.json"), encoding="utf-8") as f:
        p_schema = json.load(f)
    with open(os.path.join(REPO, "data/schemas/content.schema.json"), encoding="utf-8") as f:
        c_schema = json.load(f)

    jsonschema.validate(instance=master_obj, schema=m_schema)
    jsonschema.validate(instance=sample_repro, schema=c_schema)
    for p in pages_master:
        jsonschema.validate(instance=p, schema=p_schema)

    print(f"[{cfg['slug']}] SUCCESS in {time.time()-t0:.1f}s | Pages: {n_pages} | Blocks: {total_blocks:,} | Chars: {total_chars:,} | Schema errors: 0")

if __name__ == "__main__":
    for c in BOOKS_CFG:
        build_book(c)
