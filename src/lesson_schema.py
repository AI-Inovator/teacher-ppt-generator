"""Lesson plan schema, validation, timing allocation and slide distribution.

The nine structure components come straight from Trevor's spec. A teacher
selects any subset (in the order they want them taught); the code then
allocates minutes and slides so both totals match the request exactly.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Any

# canonical type -> (display title, timing weight)
# Weights are relative: starter and plenary are short, new knowledge,
# scaffolded explanation and student activity carry the lesson.
SECTION_TYPES: dict[str, tuple[str, float]] = {
    "starter": ("Starter / Diagnostic Activity", 0.08),
    "learning_objectives": ("Learning Objectives", 0.04),
    "success_criteria": ("Success Criteria", 0.05),
    "new_knowledge": ("Introduction of New Knowledge", 0.22),
    "scaffolded_explanations": ("Scaffolded Explanations", 0.20),
    "interactive_activities": ("Interactive Student-Centred Activities", 0.18),
    "differentiated_tasks": ("Differentiated Tasks", 0.12),
    "checks_for_understanding": ("Checks for Understanding", 0.06),
    "plenary_exit_ticket": ("Plenary / Exit Ticket", 0.05),
}


@dataclass
class Slide:
    title: str
    bullets: list[str] = field(default_factory=list)
    speaker_notes: str = ""
    visual_suggestion: str = ""
    activity_type: str = ""  # e.g. "discussion", "worked_example", "task", "quiz"
    tiers: dict[str, list[str]] | None = None  # Support/Core/Stretch, differentiated only

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Slide":
        return cls(
            title=str(d.get("title", "Untitled slide")),
            bullets=[str(b) for b in d.get("bullets", [])],
            speaker_notes=str(d.get("speaker_notes", "")),
            visual_suggestion=str(d.get("visual_suggestion", "")),
            activity_type=str(d.get("activity_type", "")),
            tiers=d.get("tiers"),
        )


@dataclass
class Section:
    type: str
    title: str
    minutes: int
    slides: list[Slide] = field(default_factory=list)

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Section":
        return cls(
            type=str(d["type"]),
            title=str(d.get("title", SECTION_TYPES.get(d["type"], (d["type"], 0))[0])),
            minutes=int(d.get("minutes", 0)),
            slides=[Slide.from_dict(s) for s in d.get("slides", [])],
        )


@dataclass
class LessonPlan:
    title: str
    objective: str
    year_group: str
    subject: str
    duration_minutes: int
    requested_slides: int
    success_criteria: list[str] = field(default_factory=list)
    misconceptions: list[str] = field(default_factory=list)
    sections: list[Section] = field(default_factory=list)

    # -- totals ---------------------------------------------------------
    @property
    def total_minutes(self) -> int:
        return sum(s.minutes for s in self.sections)

    @property
    def total_slides(self) -> int:
        """Content slides + 1 title slide."""
        return 1 + sum(len(s.slides) for s in self.sections)

    # -- validation -----------------------------------------------------
    def validate(self) -> list[str]:
        errors: list[str] = []
        if not self.objective.strip():
            errors.append("objective is empty")
        if self.duration_minutes <= 0:
            errors.append("duration_minutes must be > 0")
        if not self.sections:
            errors.append("no sections selected")
        for s in self.sections:
            if s.type not in SECTION_TYPES:
                errors.append(f"unknown section type: {s.type}")
            if s.minutes < 0:
                errors.append(f"section {s.type} has negative minutes")
            if not s.slides:
                errors.append(f"section {s.type} has no slides")
        if self.sections and self.total_minutes != self.duration_minutes:
            errors.append(
                f"section minutes sum to {self.total_minutes}, "
                f"not the requested {self.duration_minutes}"
            )
        return errors

    def require_valid(self) -> None:
        errors = self.validate()
        if errors:
            raise ValueError("Invalid lesson plan: " + "; ".join(errors))

    # -- serialisation --------------------------------------------------
    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "LessonPlan":
        return cls(
            title=str(d.get("title", "Untitled lesson")),
            objective=str(d.get("objective", "")),
            year_group=str(d.get("year_group", "")),
            subject=str(d.get("subject", "")),
            duration_minutes=int(d.get("duration_minutes", 0)),
            requested_slides=int(d.get("requested_slides", 0)),
            success_criteria=[str(x) for x in d.get("success_criteria", [])],
            misconceptions=[str(x) for x in d.get("misconceptions", [])],
            sections=[Section.from_dict(s) for s in d.get("sections", [])],
        )

    @classmethod
    def load(cls, path: str | Path) -> "LessonPlan":
        return cls.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))

    def save(self, path: str | Path) -> None:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_text(json.dumps(self.to_dict(), indent=2), encoding="utf-8")


def allocate_timings(section_types: list[str], duration: int) -> dict[str, int]:
    """Allocate integer minutes proportionally to section weights.

    Every selected section gets at least 1 minute (2 if the duration allows),
    then the largest-remainder method distributes the rest, and a final
    correction pass forces the sum to equal ``duration`` EXACTLY.
    """
    if not section_types:
        return {}
    if duration < len(section_types):
        raise ValueError(
            f"duration {duration} min is too short for {len(section_types)} sections"
        )
    weights = {t: SECTION_TYPES[t][1] for t in section_types}
    total_w = sum(weights.values())
    raw = {t: duration * w / total_w for t, w in weights.items()}
    minutes = {t: max(1, int(raw[t])) for t in section_types}
    # Largest-remainder top-up / trim until the sum is exact.
    while sum(minutes.values()) < duration:
        t = max(section_types, key=lambda x: raw[x] - int(raw[x]) if minutes[x] == int(raw[x]) else -1)
        # If the fractional trick stalls, simply grow the heaviest section.
        if sum(minutes.values()) < duration and minutes[t] > int(raw[t]):
            t = max(section_types, key=lambda x: weights[x])
        minutes[t] += 1
        raw[t] = int(raw[t])  # mark as served so the loop progresses
    while sum(minutes.values()) > duration:
        t = max((x for x in section_types if minutes[x] > 1), key=lambda x: weights[x], default=None)
        if t is None:
            break
        minutes[t] -= 1
    assert sum(minutes.values()) == duration, "timing allocation failed to sum exactly"
    return minutes


def distribute_slides(section_types: list[str], total_slides: int,
                      minutes: dict[str, int]) -> dict[str, int]:
    """Distribute content slides across sections.

    The title slide counts as 1, so content slides = total_slides - 1.
    Every selected section gets at least 1 slide; remaining slides go to the
    longest sections first. If total_slides < sections + 1 there are not
    enough slides for one per section -- in that case sections at the end of
    the teacher's order get 0 slides in the plan and the builder merges them
    onto the previous section's last slide as extra bullets (see build_pptx).
    In practice generate.py warns and raises the count to sections + 1.
    """
    content = max(0, total_slides - 1)
    counts = {t: 0 for t in section_types}
    if content == 0:
        return counts
    for t in section_types[:content]:
        counts[t] = 1
    remaining = content - sum(counts.values())
    if remaining > 0:
        order = sorted(section_types, key=lambda t: minutes.get(t, 0), reverse=True)
        i = 0
        while remaining > 0:
            counts[order[i % len(order)]] += 1
            remaining -= 1
            i += 1
    return counts
