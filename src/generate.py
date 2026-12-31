"""CLI for the teacher PowerPoint generator.

Demo mode (no API key):
    python -m src.generate --demo --out out/sample_lesson.pptx

LLM mode (needs NVIDIA_API_KEY, GEMINI_API_KEY or OPENAI_API_KEY):
    python -m src.generate --objective "..." --year "Year 9" --duration 50 \
        --slides 15 --profile profiles/default_teacher.json --out out/lesson.pptx

LLM mode builds the filled prompt from prompts/prompt.txt, asks the model for
strict JSON, validates it against lesson_schema, re-allocates timings so they
sum exactly, and builds the deck. With no key it fails with a clear message.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.build_pptx import build, load_profile          # noqa: E402
from src.demo_data import build_demo_plan               # noqa: E402
from src.lesson_schema import LessonPlan, allocate_timings  # noqa: E402

PROVIDERS = {
    # env var -> (base_url, default model)
    "NVIDIA_API_KEY": ("https://integrate.api.nvidia.com/v1", "nvidia/nemotron-3.5-lightning-30b-a3b"),
    "OPENAI_API_KEY": ("https://api.openai.com/v1", "gpt-4o-mini"),
    "GEMINI_API_KEY": ("https://generativelanguage.googleapis.com/v1beta/openai", "gemini-2.0-flash"),
}


def fill_prompt(objective, year, duration, slides, section_types, profile) -> str:
    template = (ROOT / "prompts" / "prompt.txt").read_text(encoding="utf-8")
    return (template
            .replace("{objective}", objective)
            .replace("{year_group}", year)
            .replace("{duration}", str(duration))
            .replace("{slide_count}", str(slides))
            .replace("{sections}", ", ".join(section_types))
            .replace("{school_name}", profile.get("school_name", ""))
            .replace("{primary_colour}", profile.get("primary_colour", ""))
            .replace("{accent_colour}", profile.get("accent_colour", ""))
            .replace("{font}", profile.get("font", "")))


def call_llm(prompt: str) -> str:
    """One small OpenAI-compatible chat call; first available key wins."""
    for env, (base, model) in PROVIDERS.items():
        key = os.environ.get(env)
        if not key:
            continue
        body = json.dumps({
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            # Reasoning models burn tokens thinking; budget generously.
            "max_tokens": 8000, "temperature": 0.4,
        }).encode()
        req = urllib.request.Request(base + "/chat/completions", data=body, headers={
            "Authorization": f"Bearer {key}", "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=180) as resp:
            data = json.loads(resp.read())
        return data["choices"][0]["message"]["content"]
    raise SystemExit(
        "ERROR: LLM mode needs an API key, and none was found.\n"
        "Set one of: NVIDIA_API_KEY, GEMINI_API_KEY, OPENAI_API_KEY -- "
        "or run with --demo for the built-in offline lesson.")


def plan_from_llm(args, profile, section_types) -> LessonPlan:
    prompt = fill_prompt(args.objective, args.year, args.duration, args.slides,
                         section_types, profile)
    raw = call_llm(prompt).strip()
    if raw.startswith("```"):
        raw = raw.strip("`")
        raw = raw[raw.find("{"):]
    try:
        data = json.loads(raw[raw.find("{"): raw.rfind("}") + 1])
    except (ValueError, IndexError) as exc:
        raise SystemExit(f"ERROR: the model did not return valid JSON: {exc}")
    plan = LessonPlan.from_dict(data)
    # Trust the code, not the model, for the timing rule: re-allocate so the
    # section minutes sum EXACTLY to the requested duration.
    minutes = allocate_timings([s.type for s in plan.sections], args.duration)
    for s in plan.sections:
        s.minutes = minutes[s.type]
    plan.duration_minutes = args.duration
    plan.requested_slides = args.slides
    plan.require_valid()
    return plan


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Generate a teacher lesson PowerPoint")
    ap.add_argument("--objective", default=None)
    ap.add_argument("--year", default="Year 9")
    ap.add_argument("--duration", type=int, default=50)
    ap.add_argument("--slides", type=int, default=15)
    ap.add_argument("--profile", default=str(ROOT / "profiles" / "default_teacher.json"))
    ap.add_argument("--out", default=str(ROOT / "out" / "lesson.pptx"))
    ap.add_argument("--plan-out", default=None, help="also write the lesson plan JSON here")
    ap.add_argument("--demo", action="store_true", help="offline built-in Year 9 Science lesson")
    args = ap.parse_args(argv)

    profile = load_profile(args.profile)
    section_types = profile.get("preferred_structure") or []
    if args.slides < len(section_types) + 1:
        print(f"WARNING: {args.slides} slides is fewer than sections+title "
              f"({len(section_types)}+1); raising slide count to {len(section_types) + 1}.",
              file=sys.stderr)
        args.slides = len(section_types) + 1

    if args.demo:
        plan = build_demo_plan(objective=args.objective, year_group=args.year,
                               duration=args.duration, total_slides=args.slides,
                               section_types=section_types or None)
    else:
        if not args.objective:
            raise SystemExit("ERROR: --objective is required in LLM mode (or use --demo).")
        plan = plan_from_llm(args, profile, section_types)

    plan.require_valid()
    out = build(plan, profile, args.out)
    plan_path = args.plan_out or str(ROOT / "examples" / "sample_lesson.json") if args.demo else args.plan_out
    if plan_path:
        plan.save(plan_path)
    print(f"Built {out} -- {plan.total_slides} slides, "
          f"{plan.total_minutes} minutes across {len(plan.sections)} sections.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
