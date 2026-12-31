"""Build a deck from the checked-in sample plan and assert the core rules."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from pptx import Presentation  # noqa: E402

from src.build_pptx import build, load_profile  # noqa: E402
from src.lesson_schema import SECTION_TYPES, LessonPlan  # noqa: E402


def test_sample_plan_builds_and_obeys_rules(tmp_path):
    plan = LessonPlan.load(ROOT / "examples" / "sample_lesson.json")
    plan.require_valid()
    profile = load_profile(ROOT / "profiles" / "default_teacher.json")

    out = build(plan, profile, tmp_path / "test_lesson.pptx")
    assert out.exists()

    prs = Presentation(str(out))
    assert len(prs.slides) > 0
    assert len(prs.slides) == plan.total_slides == plan.requested_slides

    # Timings sum EXACTLY to the requested lesson duration.
    assert plan.total_minutes == plan.duration_minutes

    # Every selected structure component appears as a section, in order.
    built_types = [s.type for s in plan.sections]
    assert built_types == profile["preferred_structure"]
    for t in built_types:
        assert t in SECTION_TYPES

    # Section titles actually appear in the deck text, and content slides
    # carry speaker notes.
    all_text = []
    notes_count = 0
    for slide in prs.slides:
        for shape in slide.shapes:
            if shape.has_text_frame:
                all_text.append(shape.text_frame.text)
        if slide.has_notes_slide and slide.notes_slide.placeholders[1].text_frame.text.strip():
            notes_count += 1
    joined = "\n".join(all_text)
    for section in plan.sections:
        assert section.title in joined
    assert notes_count >= len(prs.slides) - 1  # title slide + content slides

    # Differentiation is three real tiers, not one task relabelled.
    diff = next(s for s in plan.sections if s.type == "differentiated_tasks")
    tiers = diff.slides[0].tiers
    assert set(tiers) == {"Support", "Core", "Stretch"}
    assert all(len(v) >= 2 for v in tiers.values())


def test_timing_allocation_sums_exactly():
    from src.lesson_schema import allocate_timings
    all_types = list(SECTION_TYPES)
    for duration in (30, 45, 50, 60, 37):
        minutes = allocate_timings(all_types, duration)
        assert sum(minutes.values()) == duration
        assert all(v >= 1 for v in minutes.values())
