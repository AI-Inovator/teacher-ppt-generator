"""Offline command-line entry point and cross-field plan validation."""
import argparse
import json
import math
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = ("starter", "learning_objectives", "success_criteria", "new_knowledge",
            "scaffolding", "activity", "differentiation", "check_understanding", "plenary")
REQUIRED = {"success_criteria", "differentiation", "check_understanding", "plenary"}


class PlanError(ValueError):
    pass


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f, parse_constant=lambda value: (_ for _ in ()).throw(
            PlanError(f"Invalid JSON number: {value}")))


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
    for i in order[:duration - sum(result)]:
        result[i] += 1
    return result


def validate_plan(plan, retime=False):
    schema = read_json(ROOT / "schema/lesson.schema.json")
    errors = list(Draft202012Validator(schema).iter_errors(plan))
    if errors:
        # oneOf branches are verbose; show closest matching slide branch when possible
        from jsonschema.exceptions import best_match
        error = best_match(errors)
        raise PlanError(f"Schema error at {'/'.join(map(str,error.absolute_path)) or 'root'}: {error.message}")
    slides = plan["slides"]
    sections = plan["selected_sections"]
    if plan["slide_count"] != len(slides):
        raise PlanError("slide_count must equal number of slides.")
    if slides[0]["type"] != "title" or any(s["type"] == "title" for s in slides[1:]):
        raise PlanError("Exactly one title slide is required, first.")
    if not REQUIRED.issubset(sections):
        raise PlanError("Success criteria, differentiation, check understanding and plenary are mandatory.")
    if sections != [s for s in SECTIONS if s in sections]:
        raise PlanError("Sections must follow canonical teaching order.")
    observed = list(dict.fromkeys(s["section"] for s in slides[1:]))
    if observed != sections or any(sections.index(a["section"]) > sections.index(b["section"])
                                   for a,b in zip(slides[1:],slides[2:])):
        raise PlanError("Slides must cover every selected section, in order, without returning to earlier sections.")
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
        raise PlanError("Slide timings do not sum to duration; use --retime to explicitly repair.")
    if actual != expected:
        raise PlanError(f"Timings do not match weighted allocation {expected}; use --retime to explicitly repair.")
    ids = [c["id"] for c in plan["success_criteria"]]
    if len(set(ids)) != len(ids):
        raise PlanError("Success criterion IDs must be unique.")
    for c in plan["success_criteria"]:
        if not re.match(r"I can (identify|describe|explain|compare|calculate|interpret|predict|evaluate|justify|construct|classify|demonstrate|analyse|analyze|apply|solve|label|distinguish|summarise|summarize|define|measure|write|select|infer|draw|use|design|estimate)\b", c["text"], re.I):
            raise PlanError(f"{c['id']} must begin with I can + measurable action verb.")
    for kind in ("criteria", "tiers", "hinge", "exit"):
        if not any(s["type"] == kind for s in slides):
            raise PlanError(f"Required slide type missing: {kind}.")
    coverage = set()
    for i, s in enumerate(slides, 1):
        kind = s["type"]
        if kind == "tiers":
            tiers = s["tiers"]
            if [t["name"] for t in tiers] != ["Support", "Core", "Stretch"]:
                raise PlanError(f"Slide {i}: tiers must be Support, Core, Stretch in order.")
            if len({t["scaffold"].strip().casefold() for t in tiers}) != 3:
                raise PlanError(f"Slide {i}: scaffolds must differ.")
        if kind == "hinge":
            if [o["id"] for o in s["options"]] != list("ABCD"):
                raise PlanError(f"Slide {i}: options must be A–D in order.")
            if len({o["text"].strip().casefold() for o in s["options"]}) != 4:
                raise PlanError(f"Slide {i}: options must be distinct.")
            for o in s["options"]:
                if o["id"] == s["correct"]:
                    if o["misconception"] is not None:
                        raise PlanError(f"Slide {i}: correct answer must have null misconception.")
                elif o["misconception"] not in plan["misconceptions"]:
                    raise PlanError(f"Slide {i}: each wrong answer must map to a named plan misconception.")
        if kind == "exit":
            for q in s["questions"]:
                if not set(q["criterion_ids"]).issubset(ids):
                    raise PlanError(f"Slide {i}: unknown success criterion in exit ticket.")
                coverage.update(q["criterion_ids"])
    # Final ticket alone must cover every criterion, even if earlier tickets exist.
    final_coverage = {c for q in slides[-1]["questions"] for c in q["criterion_ids"]}
    if final_coverage != set(ids):
        raise PlanError("Final exit ticket must cover every success criterion.")
    for i, s in enumerate(slides, 1):
        if s["type"] == "chart":
            chart = s["chart"]
            for series in chart["series"]:
                if len(series["values"]) != len(chart["categories"]) or not all(math.isfinite(v) for v in series["values"]):
                    raise PlanError(f"Slide {i}: chart values must be finite and match categories.")
    return plan


def validate_profile(profile):
    try:
        if not isinstance(profile, dict) or set(profile) != {"school_name","preferred_sections","colors","fonts","presentation_style"}:
            raise ValueError("unexpected or missing profile keys")
        if not isinstance(profile["school_name"], str) or not 1 <= len(profile["school_name"].strip()) <= 70:
            raise ValueError("school name must be 1–70 characters")
        sections = profile["preferred_sections"]
        if not isinstance(sections,list) or sections != [s for s in SECTIONS if s in sections] or not REQUIRED.issubset(sections):
            raise ValueError("preferred sections must be canonical, including the four mandatory sections")
        if set(profile["colors"]) != {"background","surface","accent","secondary","text","muted"}:
            raise ValueError("six palette keys required")
        if any(not isinstance(c,str) or not re.fullmatch(r"#[0-9a-fA-F]{6}",c) for c in profile["colors"].values()):
            raise ValueError("colors must be #RRGGBB")
        if set(profile["fonts"]) != {"display","body"} or any(not isinstance(f,str) or not f.strip() for f in profile["fonts"].values()):
            raise ValueError("display and body fonts required")
        if profile["presentation_style"] not in ("scilab", "scilab_compact"):
            raise ValueError("style must be scilab or scilab_compact")
    except (TypeError, KeyError, ValueError) as e:
        raise PlanError(f"Profile error: {e}") from e
    return profile


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", required=True, type=Path)
    parser.add_argument("--profile", type=Path, default=ROOT / "profiles/default_teacher.json")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--check", action="store_true", help="Validate without building.")
    parser.add_argument("--retime", action="store_true", help="Recalculate timings in memory using weights.")
    args = parser.parse_args(argv)
    if not args.check and args.out is None:
        parser.error("--out is required unless --check is used")
    if args.out and args.out.suffix.lower() != ".pptx":
        parser.error("--out must end in .pptx")
    try:
        plan = validate_plan(read_json(args.plan), args.retime)
        profile = validate_profile(read_json(args.profile))
        if plan["selected_sections"] != profile["preferred_sections"]:
            print("Note: confirmed lesson sections override profile preferences.")
        print(f"Validated {len(plan['slides'])} slides, {plan['duration_minutes']} minutes.")
        for section in ["cover", *plan["selected_sections"]]:
            print(f"  {section}: {sum(s['minutes'] for s in plan['slides'] if s['section']==section)} min")
        if not args.check:
            from .build_pptx import build
            build(plan, profile, args.out)
            print(f"Saved {args.out}")
        return 0
    except (OSError, ValueError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
