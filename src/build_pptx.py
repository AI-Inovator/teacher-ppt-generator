"""Build a fully editable .pptx from a LessonPlan with python-pptx.

Everything on every slide is native PowerPoint text / shapes -- no flattened
images -- so a teacher can edit any word, colour or box after generation.
Diagrams in v1 are labelled placeholder shapes carrying the plan's
visual_suggestion text, for the teacher (or a later image step) to replace.
"""
from __future__ import annotations

import json
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt, Emu

from .lesson_schema import LessonPlan, Section, Slide

EMU_W, EMU_H = Inches(13.333), Inches(7.5)


def load_profile(path: str | Path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _rgb(hex_str: str) -> RGBColor:
    return RGBColor.from_string(hex_str.strip().lstrip("#"))


def _box(slide, left, top, width, height, fill=None, line=None):
    from pptx.enum.shapes import MSO_SHAPE
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.shadow.inherit = False
    if fill:
        shape.fill.solid(); shape.fill.fore_color.rgb = _rgb(fill)
    else:
        shape.fill.background()
    if line:
        shape.line.color.rgb = _rgb(line); shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape


def _text(slide, left, top, width, height, text, size=18, bold=False,
          colour="1A1A1A", font="Calibri", align=PP_ALIGN.LEFT):
    tx = slide.shapes.add_textbox(left, top, width, height)
    tf = tx.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = text; p.alignment = align
    for run in p.runs:
        run.font.size = Pt(size); run.font.bold = bold
        run.font.color.rgb = _rgb(colour); run.font.name = font
    return tx


def _bullets(slide, left, top, width, height, items, size=16, colour="262626",
             font="Calibri", line_spacing=1.15):
    tx = slide.shapes.add_textbox(left, top, width, height)
    tf = tx.text_frame; tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"•  {item}"; p.line_spacing = line_spacing
        p.space_after = Pt(8)
        for run in p.runs:
            run.font.size = Pt(size); run.font.color.rgb = _rgb(colour); run.font.name = font
    return tx


def _notes(slide, text: str) -> None:
    if not text:
        return
    notes_slide = slide.notes_slide
    notes_slide.placeholders[1].text_frame.text = text


def _footer(slide, profile, font, section_title: str, minutes: int, elapsed: int):
    primary = profile.get("primary_colour", "1F4E79")
    _text(slide, Inches(0.5), Inches(7.08), Inches(8.5), Inches(0.3),
          f"{profile.get('school_name','')}  •  {section_title}", size=10,
          colour=primary, font=font)
    _text(slide, Inches(10.4), Inches(7.08), Inches(2.4), Inches(0.3),
          f"{minutes} min  •  at {elapsed} min", size=10, bold=True,
          colour=primary, font=font, align=PP_ALIGN.RIGHT)


def build(plan: LessonPlan, profile: dict, out_path: str | Path) -> Path:
    plan.require_valid()
    prs = Presentation()
    prs.slide_width, prs.slide_height = EMU_W, EMU_H
    blank = prs.slide_layouts[6]
    primary = profile.get("primary_colour", "1F4E79")
    accent = profile.get("accent_colour", "E8A33D")
    font = profile.get("font", "Calibri")
    school = profile.get("school_name", "")

    # ---- Title slide ---------------------------------------------------
    s = prs.slides.add_slide(blank)
    _box(s, Inches(0), Inches(0), EMU_W, EMU_H, fill=primary)
    _box(s, Inches(0), Inches(5.9), EMU_W, Inches(0.12), fill=accent)
    _text(s, Inches(0.7), Inches(1.1), Inches(11.9), Inches(1.6), plan.title,
          size=40, bold=True, colour="FFFFFF", font=font)
    _text(s, Inches(0.7), Inches(2.8), Inches(11.9), Inches(1.2),
          f"{plan.year_group}  •  {plan.subject}  •  {plan.duration_minutes} minute lesson",
          size=22, colour="FFFFFF", font=font)
    _text(s, Inches(0.7), Inches(3.9), Inches(11.9), Inches(1.4),
          f"Learning objective: {plan.objective}", size=16, colour="FFFFFF", font=font)
    _text(s, Inches(0.7), Inches(6.3), Inches(11.9), Inches(0.5), school,
          size=16, bold=True, colour="FFFFFF", font=font)
    _notes(s, f"Lesson objective: {plan.objective}\n"
              f"Success criteria:\n- " + "\n- ".join(plan.success_criteria) +
              f"\nLikely misconceptions to listen for:\n- " + "\n- ".join(plan.misconceptions))

    # ---- Section slides -------------------------------------------------
    elapsed = 0
    for section in plan.sections:
        elapsed += section.minutes
        for idx, sl in enumerate(section.slides):
            s = prs.slides.add_slide(blank)
            _box(s, Inches(0), Inches(0), EMU_W, Inches(1.05), fill=primary)
            _box(s, Inches(0), Inches(1.05), EMU_W, Inches(0.07), fill=accent)
            _text(s, Inches(0.5), Inches(0.18), Inches(12.3), Inches(0.7), sl.title,
                  size=26, bold=True, colour="FFFFFF", font=font)
            _text(s, Inches(0.5), Inches(1.3), Inches(12.3), Inches(0.35),
                  section.title, size=12, bold=True, colour=primary, font=font)
            if sl.tiers:
                _render_tiers(s, sl, profile, font)
            else:
                _bullets(s, Inches(0.5), Inches(1.8), Inches(7.6), Inches(4.6),
                         sl.bullets, font=font)
                if sl.visual_suggestion:
                    box = _box(s, Inches(8.5), Inches(1.8), Inches(4.3), Inches(4.4),
                               fill="F2F2F2", line=accent)
                    tf = box.text_frame; tf.word_wrap = True
                    p = tf.paragraphs[0]
                    p.text = "VISUAL\n" + sl.visual_suggestion
                    for run in p.runs:
                        run.font.size = Pt(12); run.font.name = font
                        run.font.color.rgb = _rgb("404040")
            _footer(s, profile, font, section.title, section.minutes, elapsed)
            notes = sl.speaker_notes
            if idx == 0:
                notes = f"[{section.title} -- {section.minutes} minutes, ends at {elapsed} min into the lesson]\n" + notes
            _notes(s, notes)

    out = Path(out_path); out.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out))
    return out


_TIER_COLOURS = {"Support": "DDEBF7", "Core": "FFF2CC", "Stretch": "E2EFDA"}


def _render_tiers(slide, sl: Slide, profile, font) -> None:
    # Intro bullets in a slim strip, then three labelled tier boxes.
    if sl.bullets:
        _bullets(slide, Inches(0.5), Inches(1.7), Inches(12.3), Inches(1.1),
                 sl.bullets, size=13, font=font)
    tiers = sl.tiers or {}
    names = [t for t in ("Support", "Core", "Stretch") if t in tiers] or list(tiers)
    width = Inches(12.3) / max(len(names), 1)
    for i, name in enumerate(names):
        left = Inches(0.5) + width * i + Inches(0.08)
        box = _box(slide, left, Inches(2.9), width - Inches(0.16), Inches(3.9),
                   fill=_TIER_COLOURS.get(name, "F2F2F2"),
                   line=profile.get("primary_colour", "1F4E79"))
        tf = box.text_frame; tf.word_wrap = True
        p = tf.paragraphs[0]; p.text = name.upper()
        for run in p.runs:
            run.font.size = Pt(14); run.font.bold = True; run.font.name = font
        for item in tiers[name]:
            p = tf.add_paragraph(); p.text = f"•  {item}"; p.space_after = Pt(6)
            for run in p.runs:
                run.font.size = Pt(11.5); run.font.name = font
