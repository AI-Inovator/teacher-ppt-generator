"""Run with python -m unittest discover -s tests -v (no test-only dependency)."""
import copy
import json
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

from src.generate import ROOT, PlanError, allocate_minutes, read_json, validate_plan, validate_profile, main
from src.build_pptx import build, LABELS


class Tests(unittest.TestCase):
    def setUp(self):
        self.plan = read_json(ROOT / "samples/sample_lesson.json")
        self.profile = read_json(ROOT / "profiles/default_teacher.json")

    def test_valid_plan_and_sections(self):
        validate_plan(self.plan)
        slides = self.plan["slides"]
        self.assertEqual(sum(s["minutes"] for s in slides), 50)
        self.assertEqual(len(slides), 15)
        self.assertEqual(list(dict.fromkeys(s["section"] for s in slides[1:])), self.plan["selected_sections"])
        self.assertEqual(len(self.plan["selected_sections"]), 9)
        self.assertEqual([t["name"] for t in next(s for s in slides if s["type"]=="tiers")["tiers"]], ["Support","Core","Stretch"])
        self.assertEqual({c for q in slides[-1]["questions"] for c in q["criterion_ids"]}, {c["id"] for c in self.plan["success_criteria"]})

    def test_invalid_timing_and_repair(self):
        self.plan["slides"][0]["minutes"] += 1
        with self.assertRaises(PlanError): validate_plan(self.plan)
        validate_plan(self.plan, retime=True)
        self.assertEqual(sum(s["minutes"] for s in self.plan["slides"]),50)
        self.assertEqual(allocate_minutes(5,[1,1,1]),[2,2,1])
        with self.assertRaises(PlanError):allocate_minutes(2,[1,1,1])

    def test_invalid_pedagogy(self):
        mutations = [
            lambda p:p["slides"].pop(),
            lambda p:p["slides"].__setitem__(slice(1,3), list(reversed(p["slides"][1:3]))),
            lambda p:p["slides"][-1]["questions"].pop(),
            lambda p:next(s for s in p["slides"] if s["type"]=="tiers")["tiers"].pop(),
            lambda p:next(s for s in p["slides"] if s["type"]=="hinge")["options"][0].update(misconception="unlisted"),
            lambda p:p["slides"][0].update(notes=" "),
            lambda p:p["success_criteria"][0].update(text="I can understand photosynthesis"),
            lambda p:next(s for s in p["slides"] if s["type"]=="chart")["chart"]["series"][0]["values"].pop(),
        ]
        for mutate in mutations:
            with self.subTest(mutation=mutate):
                bad=copy.deepcopy(self.plan);mutate(bad)
                with self.assertRaises(PlanError):validate_plan(bad)

    def test_build_and_reopen(self):
        validate_profile(self.profile)
        with tempfile.TemporaryDirectory() as temp:
            out=Path(temp)/"lesson.pptx"
            build(self.plan,self.profile,out)
            prs=Presentation(out)
            self.assertEqual(len(prs.slides),self.plan["slide_count"])
            for slide, spec in zip(prs.slides,self.plan["slides"]):
                self.assertTrue(slide.notes_slide.notes_text_frame.text.strip())
                text="\n".join(s.text for s in slide.shapes if s.has_text_frame)
                self.assertIn(spec["title"],text)
                self.assertIn(self.profile["school_name"],text)
                self.assertIn(f"{spec['minutes']} min",text)
                self.assertIn(LABELS[spec["section"]],text)
                self.assertFalse(any(s.shape_type==MSO_SHAPE_TYPE.PICTURE for s in slide.shapes))
                for shape in slide.shapes:
                    self.assertGreaterEqual(shape.left,0);self.assertGreaterEqual(shape.top,0)
                    self.assertLessEqual(shape.left+shape.width,prs.slide_width+2)
                    self.assertLessEqual(shape.top+shape.height,prs.slide_height+2)
                if spec["type"]=="chart":
                    chart=next(s.chart for s in slide.shapes if s.has_chart)
                    self.assertEqual(list(chart.series[0].values),spec["chart"]["series"][0]["values"])
                if spec["type"]=="hinge":
                    self.assertIn("ANSWER: "+spec["correct"],slide.notes_slide.notes_text_frame.text)
                    self.assertNotIn("ANSWER:",text)
            with ZipFile(out) as z:
                self.assertIsNone(z.testzip())
                self.assertTrue(any(n.startswith("ppt/embeddings/") and n.endswith(".xlsx") for n in z.namelist()))

    def test_check_mode(self):
        self.assertEqual(main(["--plan",str(ROOT/"samples/sample_lesson.json"),"--check"]),0)

    def test_profile(self):
        p=copy.deepcopy(self.profile);p["colors"]["accent"]="not hex"
        with self.assertRaises(PlanError):validate_profile(p)


if __name__ == "__main__":
    unittest.main()
