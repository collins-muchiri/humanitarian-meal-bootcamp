#!/usr/bin/env python3
"""Generate the reproducible, synthetic MMT MEAL Mastery data pack.

Canonical output is written to tools/data/mmt and mirrored byte-for-byte to
website/data/mmt. No real people, beneficiary records or safeguarding
narratives are used. The wash_sensors series uses an explicit 90-day training
window because the curriculum source specifies daily readings but no duration.
"""
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 2026
ROOT = Path(__file__).resolve().parents[3]
CANONICAL = ROOT / "tools" / "data" / "mmt"
MIRROR = ROOT / "website" / "data" / "mmt"


def write_csv(frame: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, index=False, lineterminator="\n", float_format="%.3f")


def make_household_panel(rng: np.random.Generator) -> pd.DataFrame:
    """Create 400 two-round households and retain the specified DiD DGP.

    RNG draw order is fixed as comparison-pre, comparison-endline,
    treatment-pre, treatment-endline. All income draws happen before ancillary
    FCS components so the canonical DiD demonstration remains reproducible.
    """
    arms = [(0, 8200, "C", 1000), (1, 8100, "T", 0)]
    income_draws: dict[tuple[int, int], np.ndarray] = {}
    for treatment, base, _prefix, _id_start in arms:
        for endline in (0, 1):
            noise = rng.normal(0, 1600, 200)
            income_draws[(treatment, endline)] = np.rint(
                base + 400 * endline + 1400 * treatment * endline + noise
            ).astype(int)

    component_rng = np.random.default_rng(SEED + 1)
    rows: list[dict[str, object]] = []
    for treatment, _base, prefix, id_start in arms:
        household_ids = [f"{prefix}{i:04d}" for i in range(id_start, id_start + 200)]
        for endline in (0, 1):
            income = income_draws[(treatment, endline)]
            cereals = component_rng.integers(2, 8, 200)
            pulses = component_rng.integers(0, 5, 200)
            vegetables = component_rng.integers(1, 8, 200)
            fruit = component_rng.integers(0, 5, 200)
            meat_fish = component_rng.integers(0, 5, 200)
            milk = component_rng.integers(0, 5, 200)
            oil = component_rng.integers(3, 8, 200)
            sugar = component_rng.integers(0, 5, 200)
            fcs = (
                cereals * 2 + pulses * 3 + vegetables + fruit + meat_fish * 4
                + milk * 4 + oil * 0.5 + sugar * 0.5
            )
            for i, household_id in enumerate(household_ids):
                rows.append({
                    "household_id": household_id,
                    "treatment": treatment,
                    "endline": endline,
                    "round": "endline" if endline else "baseline",
                    "county": "Marsabit" if i % 2 == 0 else "Laikipia",
                    "household_head_sex": "Female" if i % 5 == 0 else "Male",
                    "income_kes": int(income[i]),
                    "fcs_cereals_days": int(cereals[i]),
                    "fcs_pulses_days": int(pulses[i]),
                    "fcs_vegetables_days": int(vegetables[i]),
                    "fcs_fruit_days": int(fruit[i]),
                    "fcs_meat_fish_days": int(meat_fish[i]),
                    "fcs_milk_days": int(milk[i]),
                    "fcs_oil_days": int(oil[i]),
                    "fcs_sugar_days": int(sugar[i]),
                    "fcs_score": round(float(fcs[i]), 1),
                })
    frame = pd.DataFrame(rows)
    return frame.sort_values(["household_id", "endline"], kind="stable").reset_index(drop=True)


def make_plots(rng: np.random.Generator) -> pd.DataFrame:
    rows: list[dict[str, object]] = []
    for plot_number in range(96):
        conservancy = "Marsabit North" if plot_number < 48 else "Laikipia East"
        zone = "intervention" if plot_number % 2 == 0 else "comparison"
        base_lat, base_lon = (2.33, 37.98) if conservancy == "Marsabit North" else (0.25, 36.85)
        plot_id = f"P{plot_number + 1:03d}"
        initial_bare = float(rng.uniform(18, 52))
        initial_grass = float(np.clip(rng.normal(31, 8), 10, 55))
        for season_index, season in enumerate(("2026-dry", "2027-wet")):
            rainfall = float(rng.uniform(40, 115) if season_index == 0 else rng.uniform(180, 340))
            management_effect = -5.5 if zone == "intervention" and season_index == 1 else 0.0
            rainfall_effect = -0.035 * (rainfall - 120) if season_index else 0.0
            bare = float(np.clip(initial_bare + management_effect + rainfall_effect + rng.normal(0, 2.8), 3, 75))
            grass = float(np.clip(initial_grass - management_effect * 0.8 + (rainfall - 120) * 0.045 + rng.normal(0, 3.5), 3, 80))
            rows.append({
                "plot_id": plot_id,
                "conservancy": conservancy,
                "zone": zone,
                "season": season,
                "gps_latitude": base_lat + float(rng.normal(0, 0.045)),
                "gps_longitude": base_lon + float(rng.normal(0, 0.045)),
                "rainfall_mm": round(rainfall, 1),
                "bare_ground_pct": round(bare, 1),
                "perennial_grass_pct": round(grass, 1),
                "transect_points": 100,
            })
    return pd.DataFrame(rows).sort_values(["plot_id", "season"], kind="stable").reset_index(drop=True)


def make_cfm(rng: np.random.Generator) -> pd.DataFrame:
    channels = np.array(["phone", "helpdesk", "community_meeting", "suggestion_box", "staff_referral"])
    categories = rng.choice([1, 2, 3, 4, 5], size=340, p=[0.20, 0.23, 0.28, 0.18, 0.11])
    opened_dates = pd.Timestamp("2026-01-01") + pd.to_timedelta(rng.integers(0, 330, 340), unit="D")
    rows: list[dict[str, object]] = []
    generic_messages = {
        1: "The meeting notice arrived after the scheduled discussion.",
        2: "The water point opening hours were not displayed clearly.",
        3: "The household list appears to omit an eligible location.",
        4: "A committee decision was not explained to community members.",
        5: "Restricted record. Narrative withheld from the routine tracker.",
    }
    for i in range(340):
        category = int(categories[i])
        opened = pd.Timestamp(opened_dates[i])
        if category == 5:
            status = "referred"
            closed = ""
        else:
            draw = float(rng.random())
            if draw < 0.66:
                status = "closed"
                closed = (opened + pd.Timedelta(days=int(rng.integers(1, 18)))).date().isoformat()
            elif draw < 0.86:
                status = "in_progress"
                closed = ""
            else:
                status = "open"
                closed = ""
        rows.append({
            "record_id": f"CFM{i + 1:04d}",
            "channel": str(rng.choice(channels)),
            "category": category,
            "opened": opened.date().isoformat(),
            "closed": closed,
            "status": status,
            "sex": str(rng.choice(["Female", "Male", "Not stated"], p=[0.47, 0.47, 0.06])),
            "age_band": str(rng.choice(["18-24", "25-34", "35-49", "50+", "Not stated"], p=[0.16, 0.27, 0.36, 0.15, 0.06])),
            "message_text": generic_messages[category],
        })
    return pd.DataFrame(rows)


def make_scouts(rng: np.random.Generator) -> pd.DataFrame:
    rows = []
    for i in range(120):
        attendance = float(np.clip(rng.normal(86, 10), 45, 100))
        score = int(np.clip(round(rng.normal(74 + (attendance - 80) * 0.22, 13)), 25, 100))
        rows.append({
            "trainee_id": f"SC{i + 1:03d}",
            "conservancy": "Marsabit North" if i < 60 else "Laikipia East",
            "sex": "Female" if i % 4 == 0 else "Male",
            "attendance_pct": round(attendance, 1),
            "species_identification_score": score,
            "certified": "yes" if score >= 80 and attendance >= 80 else "no",
        })
    return pd.DataFrame(rows)


def make_wash(rng: np.random.Generator) -> pd.DataFrame:
    rows = []
    start = pd.Timestamp("2026-07-01")
    for borehole_number in range(14):
        borehole_id = f"BH{borehole_number + 1:02d}"
        baseline_yield = float(rng.uniform(7_000, 16_000))
        for day in range(90):
            date = start + pd.Timedelta(days=day)
            downtime = float(np.clip(rng.gamma(1.25, 1.1), 0, 12))
            yield_litres = max(0.0, baseline_yield * float(rng.normal(1.0, 0.12)) * (1 - downtime / 24))
            quality_flag = str(rng.choice(["pass", "review", "fail"], p=[0.91, 0.07, 0.02]))
            rows.append({
                "borehole_id": borehole_id,
                "date": date.date().isoformat(),
                "yield_litres": round(yield_litres, 1),
                "downtime_hours": round(downtime, 2),
                "quality_flag": quality_flag,
            })
    return pd.DataFrame(rows)


FGD_TEXTS = {
    "fgd_01_english.md": """# FGD 01: Benefit sharing and grazing plans\n\n**Language:** English  \n**Setting:** Fictional Marsabit community discussion  \n**Participants:** Synthetic participant labels only\n\nFacilitator: What makes a grazing plan understandable and fair?\n\nP01: People need to know which areas rest and when the decision will be reviewed. A notice should use words people use locally, not only a map.\n\nP02: The dates are not always clear when livestock move. Committees should explain how exceptions are decided.\n\nP03: Women who manage household herds should be invited before routes are agreed. A meeting after the decision is not participation.\n\nFacilitator: What would make revenue information easier to trust?\n\nP04: Show the amount received, the agreed costs and the date of the next update. People should be able to ask questions without being treated as opponents.\n\nP05: A public notice helps, but it should also be read out at meetings for people who do not visit the office.\n\n**Analyst note:** These are invented training statements. They are not quotations from real participants.\n""",
    "fgd_02_english.md": """# FGD 02: Feedback channels and response\n\n**Language:** English  \n**Setting:** Fictional Marsabit community discussion  \n**Participants:** Synthetic participant labels only\n\nFacilitator: Which feedback channels are practical when people travel seasonally?\n\nP01: A phone line is useful when there is network, but people need to know when someone will answer.\n\nP02: A helpdesk at a predictable market day can reach people who do not have airtime. It should not ask a person to explain a sensitive issue in a public queue.\n\nP03: If a concern is referred, the person should receive a safe explanation of what happens next. Staff should not promise an outcome they cannot control.\n\nFacilitator: What should be reported back to the community?\n\nP04: Tell people what changed because of feedback and also explain when a request could not be accepted.\n\n**Analyst note:** All statements are synthetic and suitable only for learning exercises.\n""",
    "fgd_03_english.md": """# FGD 03: Representation and ecological monitoring\n\n**Language:** English  \n**Setting:** Fictional Laikipia community discussion  \n**Participants:** Synthetic participant labels only\n\nFacilitator: Who should help interpret plot monitoring results?\n\nP01: Scouts know the transects, while herders know seasonal movement. Both views should be discussed before a result is presented as final.\n\nP02: The same people should not choose the plots, collect the readings and approve the conclusions without a check.\n\nP03: Committee membership should include women who use the rangeland and people who are often absent from formal meetings.\n\nFacilitator: What information is useful?\n\nP04: A simple map, the rainfall context and the method used to measure grass cover help people understand whether a difference is meaningful.\n\n**Analyst note:** This synthetic transcript does not represent any real community.\n""",
    "fgd_04_swahili.md": """# FGD 04: Ushirikishwaji na mgawanyo wa manufaa\n\n**Lugha:** Kiswahili  \n**Mahali:** Mazungumzo ya mfano katika jamii ya kubuniwa  \n**Washiriki:** Lebo za washiriki zilizobuniwa\n\nMwezeshaji: Ni nini hufanya mpango wa malisho uwe wazi na wa haki?\n\nM01: Wananchi wanahitaji kuelewa maeneo yatakayopumzishwa na muda wa mapitio. Ramani pekee haitoshi; maelezo yawe katika lugha inayoeleweka.\n\nM02: Wanawake wanaoshughulikia mifugo wanapaswa kushirikishwa kabla ya maamuzi kufanywa.\n\nMwezeshaji: Taarifa za mapato zinawezaje kuwa wazi zaidi?\n\nM03: Onyesheni kiasi kilichopokelewa, matumizi yaliyokubaliwa na tarehe ya taarifa inayofuata.\n\n**Dokezo la mchambuzi:** Maandishi haya ni ya mafunzo na yamebuniwa. Si ushuhuda wa watu halisi.\n""",
    "fgd_05_swahili.md": """# FGD 05: Njia za maoni na majibu\n\n**Lugha:** Kiswahili  \n**Mahali:** Mazungumzo ya mfano katika jamii ya kubuniwa  \n**Washiriki:** Lebo za washiriki zilizobuniwa\n\nMwezeshaji: Ni njia zipi za kutoa maoni zinafaa wakati watu wanasafiri?\n\nM01: Simu inasaidia pale mtandao unapopatikana, lakini watu wanahitaji kujua muda wa kupokea jibu.\n\nM02: Dawati la maoni siku ya soko linaweza kuwafikia watu wasio na salio la simu. Masuala nyeti yasizungumzwe kwenye foleni ya wazi.\n\nMwezeshaji: Jamii inapaswa kupewa taarifa gani?\n\nM03: Elezeni hatua zilizochukuliwa kutokana na maoni na sababu pale ombi haliwezi kukubaliwa.\n\n**Dokezo la mchambuzi:** Maudhui yote ni ya kubuni kwa matumizi ya kujifunza.\n""",
    "fgd_06_swahili.md": """# FGD 06: Ufuatiliaji wa mazingira na uwakilishi\n\n**Lugha:** Kiswahili  \n**Mahali:** Mazungumzo ya mfano katika jamii ya kubuniwa  \n**Washiriki:** Lebo za washiriki zilizobuniwa\n\nMwezeshaji: Nani anapaswa kusaidia kutafsiri matokeo ya vipimo vya malisho?\n\nM01: Waskauti wanajua maeneo ya vipimo, na wafugaji wanaelewa mabadiliko ya msimu. Mitazamo yote miwili isikilizwe.\n\nM02: Njia ya kuchagua maeneo na kupima nyasi ielezwe kabla ya matokeo kutangazwa.\n\nMwezeshaji: Ni taarifa zipi zitasaidia jamii?\n\nM03: Ramani, kiwango cha mvua na maelezo ya namna ya kupima husaidia watu kuelewa matokeo.\n\n**Dokezo la mchambuzi:** Haya ni maandishi ya mafunzo yaliyobuniwa, si maoni ya jamii halisi.\n""",
}

DATA_DICTIONARIES = {
    "hh_panel": [
        ("household_id", "string", "Synthetic stable household identifier; T0000-T0199 are treatment households and C1000-C1199 are comparison households."),
        ("treatment", "integer 0/1", "1 treatment arm, 0 comparison arm."),
        ("endline", "integer 0/1", "1 endline, 0 baseline."),
        ("round", "string", "Readable round label: baseline or endline."),
        ("county", "string", "Synthetic study county: Marsabit or Laikipia."),
        ("household_head_sex", "string", "Synthetic sex category for disaggregation practice."),
        ("income_kes", "integer KES", "Synthetic household income measure used for the DiD exercise."),
        ("fcs_*_days", "integer 0-7", "Synthetic frequency days for an FCS food group."),
        ("fcs_score", "decimal", "Synthetic weighted Food Consumption Score example."),
    ],
    "plots_transects": [
        ("plot_id", "string", "Synthetic plot identifier; 96 unique plots."),
        ("conservancy", "string", "Marsabit North or Laikipia East simulation stratum."),
        ("zone", "string", "intervention or comparison designation for practice."),
        ("season", "string", "2026-dry or 2027-wet synthetic season."),
        ("gps_latitude", "decimal degrees", "Synthetic approximate plot coordinate."),
        ("gps_longitude", "decimal degrees", "Synthetic approximate plot coordinate."),
        ("rainfall_mm", "decimal mm", "Synthetic seasonal rainfall covariate."),
        ("bare_ground_pct", "decimal percent", "Synthetic bare ground estimate."),
        ("perennial_grass_pct", "decimal percent", "Synthetic perennial grass cover estimate."),
        ("transect_points", "integer", "Number of line-point observations represented."),
    ],
    "cfm_log": [
        ("record_id", "string", "Synthetic feedback record identifier."),
        ("channel", "category", "Feedback channel used."),
        ("category", "integer 1-5", "Synthetic category code; category 5 is always referred."),
        ("opened", "ISO date", "Date record was opened."),
        ("closed", "ISO date or blank", "Completion date; blank unless status is closed."),
        ("status", "category", "open, in_progress, closed or referred. Referred is not closed."),
        ("sex", "category", "Synthetic broad sex grouping or not stated."),
        ("age_band", "category", "Synthetic age band or not stated."),
        ("message_text", "string", "Generic synthetic text only; category 5 narratives are withheld."),
    ],
    "scouts_assessments": [
        ("trainee_id", "string", "Synthetic trainee identifier."),
        ("conservancy", "string", "Synthetic training location."),
        ("sex", "category", "Synthetic sex grouping for disaggregation practice."),
        ("attendance_pct", "decimal percent", "Synthetic attendance percentage."),
        ("species_identification_score", "integer 0-100", "Synthetic practical identification test score."),
        ("certified", "yes/no", "yes only if score is at least 80 and attendance at least 80 percent."),
    ],
    "wash_sensors": [
        ("borehole_id", "string", "Synthetic borehole identifier."),
        ("date", "ISO date", "Synthetic daily sensor date in the 90-day training window."),
        ("yield_litres", "decimal litres", "Synthetic daily water yield."),
        ("downtime_hours", "decimal hours", "Synthetic daily downtime."),
        ("quality_flag", "category", "Synthetic flag: pass, review or fail."),
    ],
    "fgd_transcripts": [
        ("filename", "markdown", "One of six entirely synthetic English or Swahili discussion transcripts."),
        ("language", "category", "English or Swahili."),
        ("content", "text", "Short fictional training dialogue with synthetic participant labels; no real quotations."),
    ],
}

DQA_NOTES = {
    "hh_panel": "Expected design checks: 800 rows; 400 unique households; exactly two rounds per household; 200 households in each arm; treatment and comparison both represented in baseline and endline. With the committed seed and model, the recomputed difference-in-differences interaction is KES 1,510.69, HC1 robust standard error KES 233.02 and 95 percent confidence interval [KES 1,053.97, KES 1,967.41]. Recompute these values from the CSV before interpreting them. This is a synthetic demonstration, not an impact claim about a real programme. Income values are rounded to whole KES after generation.",
    "plots_transects": "Expected design checks: 96 unique plot IDs and 192 rows, with two seasons per plot. Check coordinate ranges, duplicate plot-season combinations, percentage bounds, rainfall units and the 100-point transect denominator. Seasonal differences are synthetic and are not evidence of actual ecological recovery. Do not interpret a GPS coordinate as a real field location.",
    "cfm_log": "Expected design checks: 340 records with unique record IDs and dates in the 2026 simulation period. Category 5 is always status=referred and has no closed date. A referral is a safe hand-off, not proof that the concern was resolved. Exclude restricted case narratives from routine analysis. The category 5 message text is deliberately withheld. Count closure using status=closed, not a nonblank referral date or any broad 'resolved' recode.",
    "scouts_assessments": "Expected design checks: 120 unique trainee IDs, score and attendance between 0 and 100, and certification consistent with the stated rule (score >=80 and attendance >=80). Report the number eligible and the denominator. Do not treat completion of attendance as proof of field competence.",
    "wash_sensors": "Expected design checks: 14 boreholes x 90 daily records = 1,260 rows, unique borehole-date pairs, non-negative yield and downtime between 0 and 24 hours. The 90-day window is a simulation assumption, not specified in the curriculum source. Check missing days, sensor drift and whether a quality flag is a measurement or a verified water safety result. These records are synthetic and must not guide real water safety decisions.",
    "fgd_transcripts": "Expected design checks: six markdown files, three English and three Swahili. All participant labels are fictional. These short examples illustrate coding practice only and do not establish thematic saturation. Preserve language context, document translation choices, search for negative cases and never infer participant identity.",
}


def write_docs() -> None:
    CANONICAL.mkdir(parents=True, exist_ok=True)
    for dataset, fields in DATA_DICTIONARIES.items():
        dictionary = [
            f"# {dataset} data dictionary", "", "**Data status:** fully synthetic training data.",
            "**Generation:** `generate_mmt_data.py`, NumPy seed 2026.", "",
            "| Field | Type | Definition |", "|---|---|---|",
        ]
        for field, dtype, definition in fields:
            dictionary.append(f"| `{field}` | {dtype} | {definition} |")
        dictionary += ["", "Do not use this dataset for operational decisions or to infer facts about real people or places.", ""]
        (CANONICAL / f"{dataset}_data_dictionary.md").write_text("\n".join(dictionary), encoding="utf-8", newline="\n")
        dqa = (
            f"# {dataset} data quality assurance note\n\n"
            "**Status:** synthetic teaching data. The checks below are design checks, not independent validation of a real data collection process.\n\n"
            f"{DQA_NOTES[dataset]}\n\n"
            "## Minimum review log\n\n"
            "| Check | Result | Reviewer action |\n|---|---|---|\n"
            "| Row count and expected grain | To be recomputed by learner | Record the observed result and date |\n"
            "| Duplicate keys | To be recomputed by learner | List keys and disposition |\n"
            "| Missingness and range checks | To be recomputed by learner | Keep missing distinct from zero |\n"
            "| Denominators and definitions | To be recomputed by learner | State numerator, denominator and exclusions |\n\n"
            "Do not silently overwrite raw files. Keep any cleaned analysis copy and change log separate.\n"
        )
        (CANONICAL / f"{dataset}_DQA.md").write_text(dqa, encoding="utf-8", newline="\n")


def generate() -> None:
    rng = np.random.default_rng(SEED)
    frames = {
        "hh_panel.csv": make_household_panel(rng),
        "plots_transects.csv": make_plots(rng),
        "cfm_log.csv": make_cfm(rng),
        "scouts_assessments.csv": make_scouts(rng),
        "wash_sensors.csv": make_wash(rng),
    }
    for name, frame in frames.items():
        write_csv(frame, CANONICAL / name)

    transcript_dir = CANONICAL / "fgd_transcripts"
    transcript_dir.mkdir(parents=True, exist_ok=True)
    for filename, content in FGD_TEXTS.items():
        (transcript_dir / filename).write_text(content, encoding="utf-8", newline="\n")

    write_docs()
    readme = """# MMT synthetic data pack\n\nAll records and dialogue in this directory are synthetic. They do not describe real beneficiaries, staff, conservancies, boreholes or communities. Do not merge these records with real programme data.\n\n## Regeneration\n\nFrom the repository root, run:\n\n```bash\npython tools/data/mmt/generate_mmt_data.py\n```\n\nThe generator uses NumPy seed `2026` and writes canonical outputs to `tools/data/mmt/`, then mirrors the data pack and documentation byte-for-byte to `website/data/mmt/`. The generator source itself is not copied into the public data directory. CSV files use UTF-8, a header row, LF line endings and stable column order.\n\n## Files and expected grains\n\n| Asset | Rows / files | Grain |\n|---|---:|---|\n| `hh_panel.csv` | 800 | 400 households x 2 rounds |\n| `plots_transects.csv` | 192 | 96 plots x 2 seasons |\n| `cfm_log.csv` | 340 | one feedback record per row |\n| `scouts_assessments.csv` | 120 | one trainee assessment per row |\n| `wash_sensors.csv` | 1,260 | 14 boreholes x 90 days |\n| `fgd_transcripts/` | 6 | one synthetic dialogue per file |\n\nThe 90-day WASH sensor period is an explicit design assumption. The curriculum source specifies daily records but no duration.\n\n## Safeguards and handling\n\n- The CFM dataset contains generic text only. Category 5 narratives are withheld.\n- Category 5 records are status `referred` and must never be counted as closed.\n- A referral is not an investigation or an outcome guarantee. MEAL staff do not investigate safeguarding allegations.\n- Keep raw files immutable. Store corrections in separate derived files and log each change.\n- Every percentage must display its denominator.\n- Do not make causal claims beyond the design strength.\n\nEach asset has a data dictionary and a DQA note. Review both before analysis.\n"""
    (CANONICAL / "README.md").write_text(readme, encoding="utf-8", newline="\n")

    MIRROR.mkdir(parents=True, exist_ok=True)
    stale_generator_copy = MIRROR / "generate_mmt_data.py"
    if stale_generator_copy.exists():
        stale_generator_copy.unlink()
    for path in CANONICAL.iterdir():
        # The generator is executable source, not a dataset or website data asset.
        if path.name in {"__pycache__", "generate_mmt_data.py"}:
            continue
        target = MIRROR / path.name
        if path.is_dir():
            if target.exists():
                shutil.rmtree(target)
            shutil.copytree(path, target)
        else:
            shutil.copy2(path, target)

    # Verify byte identity for every data or documentation file, including nested transcripts.
    for source in sorted(p for p in CANONICAL.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc" and p.name != "generate_mmt_data.py"):
        relative = source.relative_to(CANONICAL)
        target = MIRROR / relative
        if not target.exists() or source.read_bytes() != target.read_bytes():
            raise RuntimeError(f"Mirror mismatch: {relative}")

    panel = frames["hh_panel.csv"]
    means = panel.groupby(["treatment", "endline"])["income_kes"].mean()
    did = (means.loc[(1, 1)] - means.loc[(1, 0)]) - (means.loc[(0, 1)] - means.loc[(0, 0)])
    print(f"Generated MMT data pack with seed {SEED}.")
    print(f"hh_panel.csv: {len(panel)} rows; DiD estimate: KES {did:,.2f}.")
    print(f"plots_transects.csv: {len(frames['plots_transects.csv'])} rows.")
    print(f"cfm_log.csv: {len(frames['cfm_log.csv'])} rows.")
    print(f"scouts_assessments.csv: {len(frames['scouts_assessments.csv'])} rows.")
    print(f"wash_sensors.csv: {len(frames['wash_sensors.csv'])} rows (90-day assumption).")
    print("Canonical and website mirrors match byte-for-byte.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true", help="Not used; retained for command compatibility.")
    args = parser.parse_args()
    if args.check_only:
        raise SystemExit("Use scripts/mastery/validate_mastery.py for validation.")
    generate()


if __name__ == "__main__":
    main()
