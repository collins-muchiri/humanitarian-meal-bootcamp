#!/usr/bin/env python3
"""Build static MEAL Mastery chapter pages from Markdown source files.

Dependencies: Python Markdown and python-frontmatter. Run from any directory:
`python scripts/mastery/build_notes.py`
"""
from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path
from typing import Any

try:
    import frontmatter
    import markdown
except ImportError as exc:  # pragma: no cover - exercised in user environment
    raise SystemExit(
        "Missing build dependency. Install with: "
        "python -m pip install -r scripts/mastery/requirements.txt"
    ) from exc

ROOT = Path(__file__).resolve().parents[2]
SOURCE_DIR = ROOT / "curriculum" / "mastery"
OUTPUT_DIR = ROOT / "website" / "mastery"
DATA_DIR = ROOT / "website" / "data"
TEMPLATE_PATH = ROOT / "scripts" / "mastery" / "template.html"
CATALOGUE_PATH = DATA_DIR / "mastery-content.json"
CHAPTER_PATTERN = re.compile(r"^c(\d{2})$")

CHAPTER_PLAN = [
    ("c01", "What MEAL Is and Why It Exists", "L0", 5),
    ("c02", "Programme Cycle and Aid Ecosystem", "L0", 5),
    ("c03", "Results Chains and Logframes", "L0", 6),
    ("c04", "Theory of Change", "L0", 6),
    ("c05", "Indicators", "L1", 10),
    ("c06", "Designing the MEAL System", "L1", 10),
    ("c07", "Quantitative Methods and Sampling", "L1", 12),
    ("c08", "Qualitative and Participatory Methods", "L1", 10),
    ("c09", "Digital Data Collection", "L1", 12),
    ("c10", "Data Management, Ethics and Protection", "L1", 10),
    ("c11", "Quantitative Analysis", "L2", 12),
    ("c12", "Qualitative Analysis", "L2", 10),
    ("c13", "Monitoring Operations", "L2", 12),
    ("c14", "Visualisation, Reporting and Use", "L2", 12),
    ("c15", "Evaluation Fundamentals and Management", "L3", 14),
    ("c16", "Impact Evaluation and Causal Inference", "L3", 16),
    ("c17", "Theory-Based and Participatory Evaluation", "L3", 14),
    ("c18", "Economic Evaluation and Value for Money", "L3", 12),
    ("c19", "Accountability to Affected Populations", "L4", 14),
    ("c20", "Learning and Adaptive Management", "L4", 12),
    ("c21", "Sector Playbooks and Biodiversity MRV", "L4", 16),
    ("c22", "Digital and Advanced MEAL", "L5", 12),
    ("c23", "MEAL Leadership and the Profession", "L5", 12),
    ("c24", "Capstone: Full MEAL System Defence", "L5", 20),
]

REQUIRED_FIELDS = {
    "id", "title", "level", "hours", "prerequisites", "outcomes",
    "verified_on", "sources", "datasets_used",
}

GATE_CHAPTERS = {"c04": "G1", "c10": "G2", "c14": "G3", "c18": "G4", "c21": "G5", "c24": "Capstone"}

LEVELS = [
    {"id": "L0", "title": "Foundations: results thinking", "chapters": ["c01", "c02", "c03", "c04"], "gate": "G1"},
    {"id": "L1", "title": "Practitioner core", "chapters": [f"c{i:02d}" for i in range(5, 11)], "gate": "G2"},
    {"id": "L2", "title": "Analyst", "chapters": [f"c{i:02d}" for i in range(11, 15)], "gate": "G3"},
    {"id": "L3", "title": "Evaluator", "chapters": [f"c{i:02d}" for i in range(15, 19)], "gate": "G4"},
    {"id": "L4", "title": "Accountability and Learning specialist", "chapters": [f"c{i:02d}" for i in range(19, 22)], "gate": "G5"},
    {"id": "L5", "title": "Masters", "chapters": [f"c{i:02d}" for i in range(22, 25)], "gate": "Capstone"},
]


def _as_list(value: Any) -> list[Any]:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def _metadata_for(path: Path) -> tuple[dict[str, Any], str]:
    post = frontmatter.load(str(path))
    metadata = dict(post.metadata)
    missing = sorted(REQUIRED_FIELDS - set(metadata))
    if missing:
        raise ValueError(f"{path.relative_to(ROOT)} is missing frontmatter fields: {', '.join(missing)}")
    chapter_id = str(metadata.get("id", "")).strip()
    if not CHAPTER_PATTERN.fullmatch(chapter_id):
        raise ValueError(f"Invalid chapter id in {path}: use c01 through c24")
    if path.parent.name != chapter_id:
        raise ValueError(f"Folder id and frontmatter id differ in {path}")
    if not isinstance(metadata.get("hours"), (int, float)) or metadata["hours"] <= 0:
        raise ValueError(f"{path}: hours must be a positive number")
    planned = next((row for row in CHAPTER_PLAN if row[0] == chapter_id), None)
    if planned is None or int(metadata["hours"]) != planned[3] or str(metadata["level"]) != planned[2]:
        raise ValueError(f"{path}: level and hours must match the approved chapter plan")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(metadata.get("verified_on", ""))):
        raise ValueError(f"{path}: verified_on must use YYYY-MM-DD")
    outcomes = _as_list(metadata.get("outcomes"))
    if not 3 <= len(outcomes) <= 5:
        raise ValueError(f"{path}: outcomes must contain 3 to 5 measurable items")
    if not isinstance(metadata.get("sources"), list):
        raise ValueError(f"{path}: sources must be a list of URLs")
    if not metadata["sources"] or any(not isinstance(url, str) or not url.startswith("https://") for url in metadata["sources"]):
        raise ValueError(f"{path}: sources must be a non-empty list of HTTPS URLs")
    if not isinstance(metadata.get("datasets_used"), list):
        raise ValueError(f"{path}: datasets_used must be a list")
    return metadata, post.content


def _word_count(markdown_text: str) -> int:
    stripped = re.sub(r"```.*?```", " ", markdown_text, flags=re.S)
    stripped = re.sub(r"`[^`]*`", " ", stripped)
    return len(re.findall(r"\b[\w'-]+\b", stripped, flags=re.UNICODE))


def _chapter_sidebar(chapters: list[dict[str, Any]], active_id: str) -> str:
    items: list[str] = []
    for chapter in chapters:
        title = html.escape(str(chapter.get("title", chapter["id"])))
        code = chapter["id"].upper()
        if chapter["id"] == active_id:
            items.append(
                f'<a class="mastery-sidebar-link" href="{chapter["id"]}.html" aria-current="page">'
                f'<span>{code}</span><span>{title}</span></a>'
            )
        elif chapter.get("available"):
            items.append(
                f'<a class="mastery-sidebar-link" href="{chapter["id"]}.html">'
                f'<span>{code}</span><span>{title}</span></a>'
            )
        else:
            # Unpublished chapters get a dimmed, non-interactive row so the
            # sidebar never advertises a link to a page that does not exist.
            items.append(
                f'<span class="mastery-sidebar-link mastery-sidebar-locked">'
                f'<span>{code}</span><span>{title}</span></span>'
            )
    return "\n".join(items)


def _available_neighbour(chapters: list[dict[str, Any]], index: int, step: int) -> dict[str, Any] | None:
    """Return the nearest published chapter before or after index, or None."""
    position = index + step
    while 0 <= position < len(chapters):
        if chapters[position].get("available"):
            return chapters[position]
        position += step
    return None


def _render_page(template: str, metadata: dict[str, Any], body_html: str, toc: str,
                 chapters: list[dict[str, Any]], index: int, markdown_text: str) -> str:
    chapter_id = str(metadata["id"])
    title = html.escape(str(metadata["title"]))
    level = html.escape(str(metadata["level"]))
    hours = html.escape(str(metadata["hours"]))
    words = _word_count(markdown_text)
    minutes = max(1, round(words / 200))
    prev = _available_neighbour(chapters, index, -1)
    prev_link = ""
    if prev is not None:
        prev_link = f'<a class="chapter-step" href="{prev["id"]}.html"><span>Previous</span><strong>{html.escape(prev["title"])}</strong></a>'
    nxt = _available_neighbour(chapters, index, 1)
    if nxt is not None:
        next_link = f'<a class="chapter-step chapter-step-next" href="{nxt["id"]}.html"><span>Next</span><strong>{html.escape(nxt["title"])}</strong></a>'
    else:
        next_link = '<a class="chapter-step chapter-step-next" href="index.html"><span>Next</span><strong>Return to track overview</strong></a>'
    replacements = {
        "{{PAGE_TITLE}}": title,
        "{{CHAPTER_ID}}": chapter_id,
        "{{LEVEL}}": level,
        "{{HOURS}}": hours,
        "{{READING_MINUTES}}": str(minutes),
        "{{SIDEBAR_LINKS}}": _chapter_sidebar(chapters, chapter_id),
        "{{TOC}}": toc or '<p class="toc-empty">Use the chapter headings to navigate this lecture.</p>',
        "{{CONTENT}}": body_html,
        "{{PREVIOUS_LINK}}": prev_link,
        "{{NEXT_LINK}}": next_link,
        "{{SOURCE_LINK}}": f"source/{chapter_id}.md",
        "{{VERIFIED_ON}}": html.escape(str(metadata.get("verified_on", "Not recorded"))),
    }
    output = template
    for token, value in replacements.items():
        output = output.replace(token, value)
    return output


def main() -> None:
    if not TEMPLATE_PATH.exists():
        raise SystemExit(f"Missing template: {TEMPLATE_PATH}")
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    chapter_sources: list[tuple[Path, dict[str, Any], str]] = []
    if SOURCE_DIR.exists():
        for notes_path in sorted(SOURCE_DIR.glob("c[0-9][0-9]/notes.md")):
            metadata, markdown_text = _metadata_for(notes_path)
            chapter_sources.append((notes_path, metadata, markdown_text))
    chapter_sources.sort(key=lambda row: str(row[1]["id"]))
    metadata_by_id = {str(meta["id"]): (meta, text) for _path, meta, text in chapter_sources}
    catalogue = []
    for chapter_id, plan_title, plan_level, plan_hours in CHAPTER_PLAN:
        found = metadata_by_id.get(chapter_id)
        meta, markdown_text = found if found else ({}, "")
        catalogue.append({
            "id": chapter_id,
            "title": str(meta.get("title", plan_title)),
            "level": str(meta.get("level", plan_level)),
            "hours": int(meta.get("hours", plan_hours)),
            "prerequisites": _as_list(meta.get("prerequisites")),
            "outcomes": _as_list(meta.get("outcomes")),
            "verified_on": str(meta.get("verified_on", "")),
            "sources": _as_list(meta.get("sources")),
            "datasets_used": _as_list(meta.get("datasets_used")),
            "gate": meta.get("gate", GATE_CHAPTERS.get(chapter_id)),
            "page": f"mastery/{chapter_id}.html",
            "source": f"mastery/source/{chapter_id}.md",
            "quiz": f"mastery/quizzes/{chapter_id}.json",
            "reading_minutes": max(1, round(_word_count(markdown_text) / 200)) if found else None,
            "available": bool(found),
        })
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "source").mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "quizzes").mkdir(parents=True, exist_ok=True)

    for notes_path, metadata, markdown_text in chapter_sources:
        chapter_index = next(i for i, item in enumerate(catalogue) if item["id"] == metadata["id"])
        md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"])
        body_html = md.convert(markdown_text)
        rendered = _render_page(
            template, metadata, body_html, md.toc, catalogue, chapter_index, markdown_text
        )
        chapter_id = str(metadata["id"])
        (OUTPUT_DIR / f"{chapter_id}.html").write_text(rendered, encoding="utf-8", newline="\n")
        shutil.copyfile(notes_path, OUTPUT_DIR / "source" / f"{chapter_id}.md")
        quiz_path = notes_path.parent / "quiz.json"
        if quiz_path.exists():
            shutil.copyfile(quiz_path, OUTPUT_DIR / "quizzes" / f"{chapter_id}.json")

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    output_data = {
        "track": {
            "id": "meal-mastery",
            "title": "MEAL Mastery: From Basics to Masters",
            "organisation": "Mazingira na Maisha Trust (MMT)",
            "chapter_count": 24,
            "level_count": 6,
            "planned_hours": 274,
            "display_hours": "approximately 280",
            "levels": LEVELS,
        },
        "chapters": catalogue,
    }
    # Stable JSON output makes reviews and repeated builds reproducible.
    CATALOGUE_PATH.write_text(
        json.dumps(output_data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n"
    )
    print(f"Built {len(chapter_sources)} Mastery chapter page(s).")
    print(f"Catalogue written to {CATALOGUE_PATH.relative_to(ROOT)}.")
    if not chapter_sources:
        print("No lecture notes found yet. The chapter catalogue is a planned-course index only.")


if __name__ == "__main__":
    main()
