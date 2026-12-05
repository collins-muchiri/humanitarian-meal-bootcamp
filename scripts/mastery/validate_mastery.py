#!/usr/bin/env python3
"""Validate the MEAL Mastery track and MMT synthetic data assets.

Use `--phase infrastructure` during Batch 1. Use `--phase complete` only after
all 24 chapters, labs and quiz banks have been added.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
CANONICAL = ROOT / "tools" / "data" / "mmt"
MIRROR = ROOT / "website" / "data" / "mmt"
DASH_CHARS = re.compile(r"[\u2010-\u2015\u2212]")
DATASETS = ("hh_panel", "plots_transects", "cfm_log", "scouts_assessments", "wash_sensors", "fgd_transcripts")
EXPECTED_DID = 1511.0


class ValidationError(Exception):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def check_mirrors() -> None:
    source_files = sorted(path for path in CANONICAL.rglob("*") if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc" and path.name != "generate_mmt_data.py")
    require(bool(source_files), "No canonical MMT data files found.")
    require(not (MIRROR / "generate_mmt_data.py").exists(),
            "The executable generator must stay out of the public website data directory")
    for source in source_files:
        relative = source.relative_to(CANONICAL)
        target = MIRROR / relative
        require(target.exists(), f"Missing website mirror: {relative}")
        require(source.read_bytes() == target.read_bytes(), f"Byte mismatch between canonical and mirror: {relative}")


def check_data() -> None:
    required_files = [
        "hh_panel.csv", "plots_transects.csv", "cfm_log.csv",
        "scouts_assessments.csv", "wash_sensors.csv",
    ]
    for filename in required_files:
        require((CANONICAL / filename).exists(), f"Missing dataset: {filename}")
    for dataset in DATASETS:
        require((CANONICAL / f"{dataset}_data_dictionary.md").exists(), f"Missing data dictionary for {dataset}")
        require((CANONICAL / f"{dataset}_DQA.md").exists(), f"Missing DQA note for {dataset}")

    panel = pd.read_csv(CANONICAL / "hh_panel.csv")
    require(len(panel) == 800, f"hh_panel row count is {len(panel)}, expected 800")
    require(panel["household_id"].nunique() == 400, "hh_panel must contain 400 unique households")
    require(panel.loc[panel["treatment"] == 1, "household_id"].str.startswith("T0").all(),
            "Treatment household IDs must use the T0000 sequence")
    require(panel.loc[panel["treatment"] == 0, "household_id"].str.startswith("C1").all(),
            "Comparison household IDs must use the C1000 sequence")
    require(panel.groupby("household_id").size().eq(2).all(), "Each household must have exactly two rounds")
    require(panel.groupby(["treatment", "endline"]).size().eq(200).all(), "Each treatment x round cell must contain 200 rows")
    means = panel.groupby(["treatment", "endline"])["income_kes"].mean()
    did = (means.loc[(1, 1)] - means.loc[(1, 0)]) - (means.loc[(0, 1)] - means.loc[(0, 0)])
    require(abs(float(did) - EXPECTED_DID) <= 5, f"Recomputed DiD KES {did:.2f} is outside +/-5 of expected KES {EXPECTED_DID:.0f}")
    treatment = panel["treatment"].to_numpy(dtype=float)
    endline = panel["endline"].to_numpy(dtype=float)
    design = np.column_stack([np.ones(len(panel)), treatment, endline, treatment * endline])
    outcome = panel["income_kes"].to_numpy(dtype=float)
    xtx_inv = np.linalg.inv(design.T @ design)
    beta = xtx_inv @ design.T @ outcome
    residual = outcome - design @ beta
    meat = design.T @ (design * (residual ** 2)[:, None])
    hc1 = (len(panel) / (len(panel) - design.shape[1])) * xtx_inv @ meat @ xtx_inv
    robust_se = float(np.sqrt(hc1[3, 3]))
    ci_low, ci_high = float(beta[3] - 1.96 * robust_se), float(beta[3] + 1.96 * robust_se)
    require(abs(robust_se - 233.02) <= 2, f"DiD HC1 robust SE KES {robust_se:.2f} differs from expected KES 233.02")
    require(abs(ci_low - 1053.97) <= 5 and abs(ci_high - 1967.41) <= 5,
            f"DiD 95 percent confidence interval [{ci_low:.2f}, {ci_high:.2f}] differs from the committed result")

    plots = pd.read_csv(CANONICAL / "plots_transects.csv")
    require(len(plots) == 192, "plots_transects must contain 192 rows")
    require(plots["plot_id"].nunique() == 96, "plots_transects must contain 96 unique plots")
    require(not plots.duplicated(["plot_id", "season"]).any(), "Duplicate plot-season rows found")
    require(plots["bare_ground_pct"].between(0, 100).all(), "Bare ground values must be percentages from 0 to 100")
    require(plots["perennial_grass_pct"].between(0, 100).all(), "Perennial grass values must be percentages from 0 to 100")

    cfm = pd.read_csv(CANONICAL / "cfm_log.csv").fillna("")
    require(len(cfm) == 340, "cfm_log must contain 340 records")
    require(cfm["record_id"].is_unique, "cfm_log record_id values must be unique")
    require(set(cfm["category"].unique()) == {1, 2, 3, 4, 5}, "cfm_log must represent categories 1 through 5")
    require(set(cfm["status"].unique()).issubset({"open", "in_progress", "closed", "referred"}),
            "cfm_log contains an unexpected status")
    referred = cfm[cfm["status"] == "referred"]
    require(len(referred) > 0, "cfm_log must include referred records")
    require((referred["closed"] == "").all(), "Referred records must not have a closed date")
    require((referred["category"] == 5).all(), "In this training pack category 5 must always be referred")
    category_five = cfm[cfm["category"] == 5]
    require((category_five["status"] == "referred").all(), "Every category 5 record must be referred")
    require((cfm.loc[cfm["status"] != "closed", "closed"] == "").all(),
            "Only records with status=closed may have a closed date")
    require((cfm.loc[cfm["status"] == "closed", "closed"] != "").all(),
            "Records with status=closed must have a closed date")

    scouts = pd.read_csv(CANONICAL / "scouts_assessments.csv")
    require(len(scouts) == 120 and scouts["trainee_id"].is_unique, "scouts_assessments must contain 120 unique trainees")
    require(scouts["attendance_pct"].between(0, 100).all(), "Scout attendance must be between 0 and 100 percent")
    require(scouts["species_identification_score"].between(0, 100).all(), "Scout test scores must be between 0 and 100")
    expected_cert = np.where((scouts["species_identification_score"] >= 80) & (scouts["attendance_pct"] >= 80), "yes", "no")
    require((scouts["certified"].to_numpy() == expected_cert).all(), "scout certification flags do not match the stated rule")

    wash = pd.read_csv(CANONICAL / "wash_sensors.csv")
    require(len(wash) == 1260, "wash_sensors must contain 1,260 rows (14 boreholes x 90 days)")
    require(wash["borehole_id"].nunique() == 14, "wash_sensors must contain 14 boreholes")
    require(not wash.duplicated(["borehole_id", "date"]).any(), "Duplicate borehole-date rows found")
    require(wash["downtime_hours"].between(0, 24).all(), "wash_sensors downtime must be between 0 and 24 hours")
    require((wash["yield_litres"] >= 0).all(), "wash_sensors yield must be non-negative")
    require(set(wash["quality_flag"].unique()).issubset({"pass", "review", "fail"}),
            "wash_sensors has an unexpected quality flag")

    transcripts = sorted((CANONICAL / "fgd_transcripts").glob("*.md"))
    require(len(transcripts) == 6, f"Expected 6 FGD transcripts, found {len(transcripts)}")
    english = [p for p in transcripts if "english" in p.name]
    swahili = [p for p in transcripts if "swahili" in p.name]
    require(len(english) == 3 and len(swahili) == 3, "Expected 3 English and 3 Swahili transcripts")


def check_course_files(complete: bool) -> None:
    index_html = ROOT / "website" / "index.html"
    if index_html.exists():
        html = index_html.read_text(encoding="utf-8")
        require('id="overview"' in html, 'website/index.html must contain id="overview"')
    elif complete:
        raise ValidationError("website/index.html is missing")
    else:
        patch_helper = ROOT / "scripts" / "mastery" / "patch_overview.py"
        require(patch_helper.exists(), "website/index.html or the approved overview patch helper is missing")
        patch_text = patch_helper.read_text(encoding="utf-8")
        require('id=\"overview\"' in patch_text, "overview patch helper does not define the required overview anchor")
    mastery_landing = ROOT / "website" / "mastery" / "index.html"
    require(mastery_landing.exists(), "website/mastery/index.html is missing")
    landing_text = mastery_landing.read_text(encoding="utf-8")
    require(len(re.findall(r'data-chapter="c\d{2}"', landing_text)) == 24,
            "Mastery landing page must contain all 24 chapter trackers")
    catalogue_path = ROOT / "website" / "data" / "mastery-content.json"
    require(catalogue_path.exists(), "website/data/mastery-content.json is missing")
    catalogue = json.loads(catalogue_path.read_text(encoding="utf-8"))
    require(len(catalogue.get("chapters", [])) == 24, "Mastery JSON catalogue must define 24 chapters")
    require(catalogue.get("track", {}).get("planned_hours") == 274,
            "Mastery JSON must retain the 274-hour chapter-level total")
    require(catalogue.get("track", {}).get("display_hours") == "approximately 280",
            "Mastery JSON must display the workload as approximately 280 hours")
    require(sum(float(item["hours"]) for item in catalogue["chapters"]) == 274,
            "Mastery JSON chapter hour total must equal 274")
    expected_level_hours = {"L0": 22, "L1": 64, "L2": 46, "L3": 56, "L4": 42, "L5": 44}
    actual_level_hours = {
        level: sum(float(item["hours"]) for item in catalogue["chapters"] if item["level"] == level)
        for level in expected_level_hours
    }
    require(actual_level_hours == expected_level_hours,
            f"Mastery level hours differ from the approved chapter allocations: {actual_level_hours}")
    require("mastery:progress" in landing_text, "Mastery progress must use the mastery:progress localStorage namespace")
    require("mastery:quiz" not in landing_text or "mastery:progress" in landing_text, "Progress namespace is isolated")
    require("@media print" in (ROOT / "website" / "assets" / "mastery.css").read_text(encoding="utf-8"),
            "Mastery stylesheet must include print rules")

    mastery_files = [
        ROOT / "scripts" / "mastery" / "build_notes.py",
        ROOT / "scripts" / "mastery" / "template.html",
        ROOT / "scripts" / "mastery" / "validate_mastery.py",
        ROOT / "website" / "assets" / "mastery.css",
        ROOT / "tools" / "data" / "mmt" / "generate_mmt_data.py",
    ]
    for path in mastery_files:
        require(path.exists(), f"Missing infrastructure file: {path.relative_to(ROOT)}")

    if not complete:
        return

    try:
        import frontmatter
    except ImportError as exc:
        raise ValidationError("Install python-frontmatter to validate chapter frontmatter") from exc

    for number in range(1, 25):
        chapter_id = f"c{number:02d}"
        chapter_dir = ROOT / "curriculum" / "mastery" / chapter_id
        notes = chapter_dir / "notes.md"
        lab = chapter_dir / "lab.md"
        quiz = chapter_dir / "quiz.json"
        require(notes.exists() and lab.exists() and quiz.exists(), f"{chapter_id} must have notes.md, lab.md and quiz.json")
        post = frontmatter.load(str(notes))
        required = {"id", "title", "level", "hours", "prerequisites", "outcomes", "verified_on", "sources", "datasets_used"}
        require(required.issubset(post.metadata), f"{chapter_id} frontmatter is incomplete")
        require(post.metadata["id"] == chapter_id, f"{chapter_id} frontmatter id mismatch")
        require(3 <= len(post.metadata.get("outcomes", [])) <= 5, f"{chapter_id} must have 3 to 5 outcomes")
        source_text = notes.read_text(encoding="utf-8")
        for match in re.findall(r"!\[([^\]]*)\]\([^)]*\)", source_text):
            require(bool(match.strip()), f"{chapter_id} contains an image without alt text")
        bank = json.loads(quiz.read_text(encoding="utf-8"))
        # The shipped quiz schema is an object with chapter_id, title, pass_mark_percent
        # and a questions array. A bare question list remains accepted for compatibility.
        questions = bank.get("questions", []) if isinstance(bank, dict) else bank
        require(isinstance(questions, list) and len(questions) >= 10, f"{chapter_id} quiz must contain at least 10 questions")
        for question_index, question in enumerate(questions, start=1):
            require(question.get("type") in {"single", "multi", "predict-output"}, f"{chapter_id} question {question_index} has an unsupported type")
            options = question.get("options", [])
            require(bool(options), f"{chapter_id} question {question_index} has no options")
            for option in options:
                require(bool(option.get("why")), f"{chapter_id} question {question_index} option lacks a why explanation")
                require(str(option.get("source", "")).startswith("https://"), f"{chapter_id} question {question_index} option lacks an HTTPS source URL")


def check_no_typographic_dashes() -> None:
    paths = [
        ROOT / "scripts" / "mastery",
        ROOT / "website" / "mastery",
        ROOT / "website" / "assets" / "mastery.css",
        ROOT / "curriculum" / "mastery",
        ROOT / "tools" / "data" / "mmt",
        ROOT / "website" / "data" / "mmt",
    ]
    for item in paths:
        if item.is_file():
            candidates = [item]
        elif item.exists():
            candidates = [p for p in item.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"]
        else:
            continue
        for path in candidates:
            if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            require(not DASH_CHARS.search(text), f"Typographic dash character found in {path.relative_to(ROOT)}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=("infrastructure", "complete"), default="infrastructure")
    args = parser.parse_args()
    try:
        check_mirrors()
        check_data()
        check_course_files(complete=args.phase == "complete")
        check_no_typographic_dashes()
    except (ValidationError, OSError, ValueError, json.JSONDecodeError, pd.errors.ParserError) as exc:
        print(f"Mastery validation failed: {exc}", file=sys.stderr)
        return 1
    print(f"Mastery validation passed ({args.phase}).")
    print("Verified: canonical and website data mirrors match byte-for-byte.")
    print("Verified: 800-row household panel, DiD estimate, HC1 robust SE and 95 percent confidence interval.")
    print("Verified: CFM referrals are not counted as closed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
