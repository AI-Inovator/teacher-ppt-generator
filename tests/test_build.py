"""Run from the repository root with python -m unittest discover -s tests -v."""

import json
import subprocess
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path
from zipfile import ZipFile

from jsonschema import Draft202012Validator
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

from src.build_pptx import build
from src.generate import (
    ROOT,
    SECTIONS,
    REQUIRED,
    PlanError,
    allocate_minutes,
    read_json,
    validate_plan,
)

SAMPLE = ROOT / "samples/sample_lesson.json"
PROFILE = read_json(ROOT / "profiles/default_teacher.json")


def visible(s):
    return "\n".join(a.text for a in s.shapes if a.has_text_frame)


class Contract(unittest.TestCase):
    def setUp(self):
        self.p = read_json(SAMPLE)
        self.s = self.p["slides"]

    def reject(self):
        with self.assertRaises(PlanError):
            validate_plan(self.p)

    def test_schema_and_prompt(self):
        schema = read_json(ROOT / "schema/lesson.schema.json")
        Draft202012Validator.check_schema(schema)
        prompt = (ROOT / "prompts/INTAKE_PROMPT.md").read_text(encoding="utf8")
        self.assertEqual(
            json.loads(prompt.split("```json")[-1].split("```")[0]), schema
        )
        validate_plan(self.p)
        self.s[1]["task"]["extra"] = 1
        self.reject()

    def test_count(self):
        self.assertEqual(len(self.s), 10)
        self.p["slide_count"] = 9
        self.reject()

    def test_order(self):
        self.assertEqual(
            self.p["selected_sections"],
            [k for k in SECTIONS if k != "learning_objectives"],
        )
        self.s[4], self.s[6] = self.s[6], self.s[4]
        self.reject()

    def test_required(self):
        for sec in REQUIRED:
            bad = deepcopy(self.p)
            bad["selected_sections"].remove(sec)
            bad["slides"] = [s for s in bad["slides"] if s["section"] != sec]
            bad["slide_count"] = len(bad["slides"])
            with self.assertRaises(PlanError):
                validate_plan(bad, True)

    def test_timing(self):
        self.assertEqual(sum(s["minutes"] for s in self.s), 50)
        self.assertEqual(allocate_minutes(8, [1, 1, 1]), [3, 3, 2])
        self.assertEqual(allocate_minutes(10, [1, 2, 4]), [2, 3, 5])
        self.s[0]["minutes"] += 1
        self.reject()
        self.s[1]["minutes"] -= 1
        self.reject()
        self.p["duration_minutes"] = 47
        validate_plan(self.p, True)
        self.assertEqual(sum(s["minutes"] for s in self.s), 47)
        with self.assertRaises(PlanError):
            allocate_minutes(2, [1, 1, 1])

    def test_measurable(self):
        self.p["success_criteria"][0]["text"] = "I can understand this."
        self.reject()

    def test_tiers(self):
        tiers = self.s[7]["tiers"]
        self.assertEqual([t["name"] for t in tiers], ["Support", "Core", "Stretch"])
        tiers[1]["scaffold"] = tiers[0]["scaffold"].upper()
        self.reject()

    def test_hinge(self):
        h = self.s[8]
        h["options"]["A"]["misconception"] = "invented"
        self.reject()
        h["options"]["A"]["misconception"] = self.p["misconceptions"][0]
        h["correct"] = "A"
        self.reject()
        del h["options"]["D"]
        self.reject()

    def test_ticket(self):
        qs = self.s[-1]["questions"]
        self.assertEqual([q["marks"] for q in qs], [3, 1, 1])
        qs[1]["marks"] = 0
        self.reject()
        qs[1]["marks"] = 1
        qs[2]["criteria"] = ["SC1"]
        self.reject()

    def test_credit(self):
        photos = [s["image"] for s in self.s if "image" in s]
        self.assertEqual(len(photos), 5)
        for i in photos:
            self.assertIn("via Wikimedia Commons", i["credit"])
            self.assertIn("CC BY", i["credit"])
        photos[0]["credit"] = " "
        self.reject()

    def test_chart(self):
        self.s[5]["chart"]["values"].pop()
        self.reject()

    def test_objective(self):
        d = deepcopy(self.s[2])
        d.update(type="objective", section="learning_objectives", title="OUR OBJECTIVE")
        self.s.insert(2, d)
        self.p["selected_sections"].insert(1, "learning_objectives")
        self.p["slide_count"] += 1
        validate_plan(self.p, True)
        with tempfile.TemporaryDirectory() as tmp:
            doc = build(self.p, PROFILE, tmp)
            self.assertIn(self.p["learning_objective"], visible(doc.slides[2]))
            for s, d in zip(doc.slides, self.s):
                if "image" in d:
                    self.assertIn("PHOTO MISSING", visible(s))
                    self.assertIn(d["image"]["credit"], visible(s))
                    self.assertIn(d["image"]["caption"].lower(), visible(s).lower())

    def test_cli_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "sample.pptx"
            cmd = [
                sys.executable,
                str(ROOT / "src/generate.py"),
                "--plan",
                str(SAMPLE),
                "--profile",
                str(ROOT / "profiles/default_teacher.json"),
                "--out",
                str(out),
            ]
            subprocess.run(cmd + ["--check"], cwd=tmp, capture_output=True, check=True)
            self.assertFalse(out.exists())
            subprocess.run(cmd, cwd=tmp, capture_output=True, check=True)
            with ZipFile(out) as z:
                self.assertIsNone(z.testzip())
                self.assertTrue(any(n.endswith(".xlsx") for n in z.namelist()))
            doc = Presentation(out)
            self.assertEqual(len(doc.slides), 10)
            for i, (s, d) in enumerate(zip(doc.slides, self.s), 1):
                v = visible(s)
                notes = s.notes_slide.notes_text_frame.text
                self.assertTrue(notes.strip())
                self.assertIn(d["notes"], notes)
                self.assertIn(d["title"].upper(), v.upper())
                self.assertIn(f"{d['minutes']} MIN", v)
                self.assertIn(f"{i:02} / 10", v)
                if "image" in d:
                    self.assertTrue(
                        any(a.shape_type == MSO_SHAPE_TYPE.PICTURE for a in s.shapes)
                    )
                    self.assertIn(d["image"]["credit"], v)
                for a in s.shapes:
                    self.assertLessEqual(a.left + a.width, doc.slide_width + 2)
                    self.assertLessEqual(a.top + a.height, doc.slide_height + 2)
                if d["type"] == "hinge":
                    for val in ["Answer: B", d["guidance"], *self.p["misconceptions"]]:
                        self.assertIn(val, notes)
                        self.assertNotIn(val, v)
                    for opt in d["options"].values():
                        self.assertIn(opt["text"], v)
                if d["type"] == "exit":
                    self.assertIn("5 MARKS - 5 MIN", v)
                    for q in d["questions"]:
                        self.assertIn(q["answer"], notes)
                        self.assertNotIn(q["answer"], v)
                        self.assertIn(
                            q["criteria"][0] + "   [" + str(q["marks"]) + "]", v
                        )
                if d["type"] == "chart":
                    ch = next(a.chart for a in s.shapes if a.has_chart)
                    self.assertEqual(list(ch.series[0].values), d["chart"]["values"])
                    self.assertEqual(
                        [c.label for c in ch.plots[0].categories],
                        d["chart"]["categories"],
                    )


if __name__ == "__main__":
    unittest.main()
