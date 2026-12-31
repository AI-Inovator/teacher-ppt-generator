"""Offline command-line entry point and cross-field plan validation."""

import argparse
import json
import math
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = (
    "starter",
    "learning_objectives",
    "success_criteria",
    "new_knowledge",
    "scaffolding",
    "activity",
    "differentiation",
    "check_understanding",
    "plenary",
)
REQUIRED = {"success_criteria", "differentiation", "check_understanding", "plenary"}


class PlanError(ValueError):
    pass


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(
            f,
            parse_constant=lambda value: (_ for _ in ()).throw(
                PlanError(f"Invalid JSON number: {value}")
            ),
        )


def allocate_minutes(duration, weights):
    """One minute per slide, then largest remainder; tie breaks by slide order."""
    if not weights or any(type(w) is not int or w <= 0 for w in weights):
        raise PlanError("Weights must be positive integers.")
    if type(duration) is not int or duration < len(weights):
        raise PlanError("Duration must allow at least one minute per slide.")
    remaining = duration - len(weights)
    total = sum(weights)
    quotients = [divmod(remaining * w, total) for w in weights]
    result = [1 + q for q, _ in quotients]
    order = sorted(range(len(weights)), key=lambda i: (-quotients[i][1], i))
    for i in order[: duration - sum(result)]:
        result[i] += 1
    return result


def validate_plan(plan, retime=False):
    schema = read_json(ROOT / "schema/lesson.schema.json")
    errors = list(Draft202012Validator(schema).iter_errors(plan))
    if errors:
        # oneOf branches are verbose; show closest matching slide branch when possible
        from jsonschema.exceptions import best_match

        error = best_match(errors)
        raise PlanError(
            f"Schema error at {'/'.join(map(str,error.absolute_path)) or 'root'}: {error.message}"
        )
    slides = plan["slides"]
    sections = plan["selected_sections"]
    if plan["slide_count"] != len(slides):
        raise PlanError("slide_count must equal number of slides.")
    if slides[0]["type"] != "title" or any(s["type"] == "title" for s in slides[1:]):
        raise PlanError("Exactly one title slide is required, first.")
    if not REQUIRED.issubset(sections):
        raise PlanError(
            "Success criteria, differentiation, check understanding and plenary are mandatory."
        )
    if sections != [s for s in SECTIONS if s in sections]:
        raise PlanError("Sections must follow canonical teaching order.")
    observed = list(dict.fromkeys(s["section"] for s in slides[1:]))
    if observed != sections or any(
        sections.index(a["section"]) > sections.index(b["section"])
        for a, b in zip(slides[1:], slides[2:])
    ):
        raise PlanError(
            "Slides must cover every selected section, in order, without returning to earlier sections."
        )
    for section in sections:
        if not any(s["section"] == section and s["type"] != "divider" for s in slides):
            raise PlanError(f"Section {section} has no instructional content.")
    if slides[-1]["type"] != "exit":
        raise PlanError("Final slide must be an exit ticket.")
    expected = allocate_minutes(plan["duration_minutes"], [s["weight"] for s in slides])
    if retime:
        for slide, minutes in zip(slides, expected):
            slide["minutes"] = minutes
    actual = [s["minutes"] for s in slides]
    if sum(actual) != plan["duration_minutes"]:
        raise PlanError(
            "Slide timings do not sum to duration; use --retime to explicitly repair."
        )
    if actual != expected:
        raise PlanError(
            f"Timings do not match weighted allocation {expected}; use --retime to explicitly repair."
        )
    ids = [c["id"] for c in plan["success_criteria"]]
    if len(set(ids)) != len(ids):
        raise PlanError("Success criterion IDs must be unique.")
    for c in plan["success_criteria"]:
        if not re.match(
            r"I can (identify|describe|explain|compare|calculate|interpret|predict|evaluate|justify|construct|classify|demonstrate|analyse|analyze|apply|solve|label|distinguish|summarise|summarize|define|measure|write|select|infer|draw|use|design|estimate|sequence|order|state|name|plot|model|list|rank|test|locate|match|present|argue|compose|perform|rewrite|sort|record|quote|translate)\b",
            c["text"],
            re.I,
        ):
            raise PlanError(
                f"{c['id']} must begin with I can + measurable action verb."
            )
    for kind in ("criteria", "tiers", "hinge", "exit"):
        if not any(s["type"] == kind for s in slides):
            raise PlanError(f"Required slide type missing: {kind}.")
    if ids != [f"SC{i+1}" for i in range(len(ids))]:
        raise PlanError("Number criteria consecutively from SC1.")
    if len({c["text"].lower().strip() for c in plan["success_criteria"]}) != len(ids):
        raise PlanError("Duplicate success criteria.")
    for i, s in enumerate(slides, 1):
        kind = s["type"]

        def fail(msg):
            raise PlanError(f"Slide {i}: {msg}")

        if "image" in s:
            credit = s["image"]["credit"][7:].split(",")
            if any(
                not t.strip() or t.strip().lower() in ("unknown", "tbc", "tbd", "n/a")
                for t in credit
            ) or re.search(
                r"\b(?:ai[- ]generated|midjourney|dall-e)\b", s["image"]["credit"], re.I
            ):
                fail("Use a real photograph with author and licence or permission.")
        if kind == "chart":
            ch = s["chart"]
            if len(ch["categories"]) != len(ch["values"]) or not all(
                math.isfinite(v) for v in ch["values"]
            ):
                fail("Chart needs a finite value for every category.")
        if kind == "tiers":
            if [t["name"] for t in s["tiers"]] != ["Support", "Core", "Stretch"]:
                fail("Use Support, Core, Stretch in order.")
            names = [re.sub(r"\W", "", t["scaffold"].casefold()) for t in s["tiers"]]
            if len(set(names)) != 3 or any(
                n in ("", "easy", "medium", "hard", "support", "core", "stretch")
                for n in names
            ):
                fail("Name three distinct scaffolds.")
        if kind == "hinge":
            if len({o["text"].casefold().strip() for o in s["options"].values()}) != 4:
                fail("Four distinct answers required.")
            for k, o in s["options"].items():
                if k == s["correct"]:
                    if "misconception" in o:
                        fail("Correct option must have no misconception.")
                elif o.get("misconception") not in plan["misconceptions"]:
                    fail(f"Map {k} to a listed misconception.")
        if kind == "exit":
            covered = {c for q in s["questions"] for c in q["criteria"]}
            if not covered <= set(ids) or (i == len(slides) and covered != set(ids)):
                fail("Use only known criteria and cover them all on the final ticket.")
    return plan


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--plan", type=Path, required=True)
    ap.add_argument(
        "--profile", type=Path, default=ROOT / "profiles/default_teacher.json"
    )
    ap.add_argument("--out", type=Path, default=Path("lesson.pptx"))
    ap.add_argument("--check", action="store_true", help="Validate without writing")
    ap.add_argument("--retime", action="store_true", help="Reallocate in memory only")
    a = ap.parse_args()
    try:
        if __package__:
            from .build_pptx import build
        else:
            from build_pptx import build
        p = validate_plan(read_json(a.plan), a.retime)
        profile = read_json(a.profile)
        if (
            profile["style"] != "cambridge"
            or not profile["font"].strip()
            or not isinstance(profile["school_name"], str)
            or not all(
                re.fullmatch("#[0-9a-fA-F]{6}", profile["palette"][k])
                for k in read_json(ROOT / "profiles/default_teacher.json")["palette"]
            )
        ):
            raise PlanError("Check profile style, font, school and hex colours.")
        print(f"Validated {len(p['slides'])} slides, {p['duration_minutes']} minutes.")
        for sec in ["cover"] + p["selected_sections"]:
            print(
                sec,
                sum(s["minutes"] for s in p["slides"] if s["section"] == sec),
                "min",
            )
        for s in p["slides"]:
            if "image" in s and not (a.plan.parent / s["image"]["file"]).is_file():
                print(
                    "Missing photo, using labelled panel:",
                    s["image"]["file"],
                    file=sys.stderr,
                )
        if not a.check:
            if a.out.suffix.lower() != ".pptx":
                raise PlanError("Choose a .pptx output.")
            a.out.parent.mkdir(parents=True, exist_ok=True)
            build(p, profile, a.plan.parent).save(a.out)
            print("Saved", a.out)
    except (
        ValueError,
        OSError,
        KeyError,
        TypeError,
        AttributeError,
        OverflowError,
    ) as e:
        ap.error(str(e))


if __name__ == "__main__":
    main()
