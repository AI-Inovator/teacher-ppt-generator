"""Editable 16:9 classroom layouts. All positions are inches, font sizes points."""

from pathlib import Path
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.util import Inches as I, Pt

W = 40 / 3


class Deck:
    def __init__(self, plan, profile, folder):
        self.p = plan
        self.folder = Path(folder)
        self.font = profile["font"]
        self.col = {
            k: RGBColor.from_string(v[1:]) for k, v in profile["palette"].items()
        }
        self.doc = Presentation()
        self.doc.slide_width, self.doc.slide_height = I(W), I(7.5)
        self.school = profile["school_name"]
        self.doc.core_properties.author = self.school
        self.doc.core_properties.title = plan["slides"][0]["title"]

    def box(self, x, y, w, h, fill="white", edge=None):
        shape = self.s.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(x), I(y), I(w), I(h))
        # Omit the theme effect reference so Impress also draws flat rectangles.
        style = shape._element.find("{*}style")
        if style is not None:
            shape._element.remove(style)
        shape.fill.solid()
        shape.fill.fore_color.rgb = self.col[fill]
        if edge:
            shape.line.color.rgb = self.col[edge]
            shape.line.width = Pt(1.55)
        else:
            shape.line.fill.background()
        return shape

    def text(
        self,
        x,
        y,
        w,
        h,
        value,
        size=14,
        color="ink",
        bold=False,
        align="left",
        middle=False,
    ):
        shape = self.s.shapes.add_textbox(I(x), I(y), I(w), I(h))
        tf = shape.text_frame
        tf.word_wrap = True
        tf.auto_size = MSO_AUTO_SIZE.TEXT_TO_FIT_SHAPE
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE if middle else MSO_ANCHOR.TOP
        for i, line in enumerate(value.split("\n")):
            para = tf.add_paragraph() if i else tf.paragraphs[0]
            para.alignment = {
                "left": PP_ALIGN.LEFT,
                "center": PP_ALIGN.CENTER,
                "right": PP_ALIGN.RIGHT,
            }[align]
            para.space_before = para.space_after = Pt(0)
            para.line_spacing = 1.04
            para.text = line
            self.style(para.runs[0].font if para.runs else para.font, size, color, bold)
        return shape

    def style(self, f, size, color="ink", bold=False):
        f.name = self.font
        f.size = Pt(size)
        f.color.rgb = self.col[color]
        f.bold = bold

    def photo(self, img, x, y, w, h, cover=False):
        path = self.folder / img["file"]
        if path.is_file():
            pic = self.s.shapes.add_picture(str(path), I(x), I(y), I(w), I(h))
            a, b = pic.image.size
            ratio = (a / b) / (w / h)
            if ratio > 1:
                pic.crop_left = pic.crop_right = (1 - 1 / ratio) / 2
            else:
                pic.crop_top = pic.crop_bottom = (1 - ratio) / 2
            pic._element.nvPicPr.cNvPr.set("descr", img["caption"])
        else:
            self.box(x, y, w, h, "strip")
            self.text(
                x + 0.16,
                y + h / 2 - 0.5,
                w - 0.32,
                1,
                "PHOTO MISSING\n"
                + img["file"]
                + ("\n" + img["caption"] if cover else ""),
                13,
                "muted",
                True,
                "center",
                True,
            )
        if cover:
            self.box(x, y + h - 0.48, w, 0.48, "page")
            self.text(
                x + 0.13,
                y + h - 0.46,
                w - 0.26,
                0.43,
                img["credit"],
                9,
                "teal",
                False,
                "left",
                True,
            )
            return
        self.box(x, y, w, 0.47, "ink")
        prefix, sep, rest = img["caption"].partition(" - ")
        self.text(
            x + 0.16,
            y + 0.015,
            w - 0.32,
            0.44,
            prefix.upper() + sep + rest,
            11.5,
            "white",
            True,
            "left",
            True,
        )
        if img.get("label"):
            self.box(x + 0.2, y + 0.67, 2.42, 0.43, "lime")
            self.text(
                x + 0.29,
                y + 0.69,
                2.24,
                0.38,
                img["label"].upper(),
                12,
                "ink",
                True,
                "center",
                True,
            )
        self.text(x, y + h + 0.07, w, 0.4, img["credit"], 9, "teal")

    def cover(self, d):
        p = self.p
        self.box(0, 0, W, 0.22, "lime")
        self.box(8.78, 0.22, 0.25, 7.28, "ink")
        self.photo(d["image"], 9.03, 0.22, W - 9.03, 7.28, True)
        self.text(0.53, 0.47, 7.92, 0.31, p["kicker"].upper(), 12, "green", True)
        self.text(
            0.53,
            0.83,
            7.94,
            0.76,
            d["title"].upper(),
            36 if len(d["title"]) > 16 else 38,
            "ink",
            True,
        )
        self.text(
            0.53,
            1.65,
            7.92,
            0.32,
            p["objective_code"] + "   |   Date: ____________",
            12,
            "purple",
            True,
        )
        self.text(0.53, 2.12, 7.92, 0.3, "LEARNING OBJECTIVE", 14, "green", True)
        self.text(0.53, 2.47, 7.92, 0.95, p["learning_objective"], 15)
        self.box(0.53, 3.51, 7.92, 0.035, "lime")
        self.text(0.53, 3.65, 7.92, 0.27, "KEY DEFINITIONS", 12.5, "green", True)
        for i, item in enumerate(p["definitions"]):
            a = self.text(
                0.53, 3.94 + i * 0.32, 7.96, 0.31, item["term"], 11.5, "ink", True
            )
            r = a.text_frame.paragraphs[0].add_run()
            r.text = " — " + item["meaning"]
            self.style(r.font, 11.5)
        self.box(0.53, 5.33, 7.92, 1.56, "page", "purple")
        self.text(
            0.72,
            5.44,
            7.56,
            0.28,
            "SUCCESS CRITERIA — by the end, I can…",
            13,
            "green",
            True,
        )
        for i, c in enumerate(p["success_criteria"]):
            self.text(0.72, 5.75 + 0.266 * i, 7.56, 0.264, "✓  " + c["text"][6:], 11.5)
        if self.school and self.school != "Example School":
            self.text(0.54, 7.03, 4.9, 0.26, self.school, 10, "muted")
        self.text(
            7.2, 7.03, 1.25, 0.28, f"{d['minutes']} MIN", 11, "green", True, "right"
        )

    def header(self, d):
        exit_slide = d["type"] == "exit"
        h = 1.15 if exit_slide else 1
        self.box(0, 0, W, h, "ink")
        self.box(0, 0, 0.28, h, "lime")
        label = f"{d['minutes']} MIN"
        if exit_slide:
            label = f"{sum(q['marks'] for q in d['questions'])} MARKS - " + label
        w = 2.9 if exit_slide else 1.35
        self.text(
            0.56,
            0.06,
            12.1 - w,
            h - 0.12,
            d["title"],
            (29 if exit_slide else 27) if len(d["title"]) < 40 else 23,
            "white",
            True,
            "left",
            True,
        )
        self.text(12.9 - w, 0.05, w, h - 0.1, label, 15, "lime", True, "right", True)

    def strip(self, value, exit_slide=False):
        y, h = (5.76, 1.01) if exit_slide else (6.38, 0.6)
        self.box(0.56, y, 12.22, h, "strip")
        self.text(
            0.76,
            y + 0.03,
            11.82,
            h - 0.06,
            value if exit_slide else value.upper(),
            14 if len(value) < 82 else 12,
            "teal",
            True,
            "center",
            True,
        )

    def task(self, t, x, y, w, h, intro=None):
        self.box(x, y, w, h, "white", "purple")
        self.text(x + 0.22, y + 0.16, w - 0.44, 0.39, t["heading"], 14, "green", True)
        if intro:
            self.text(x + 0.22, y + 0.65, w - 0.44, 1.36, intro, 13)
            y += 1.56
            h -= 1.56
        body = self.text(
            x + 0.22,
            y + 0.64,
            w - 0.44,
            h - 0.78,
            "\n".join(f"{i}.  {step}" for i, step in enumerate(t["steps"], 1)),
            13,
        )
        for p in body.text_frame.paragraphs[:-1]:
            p.space_after = Pt(9)

    def evidence(self, d):
        if d["section"] == "starter":
            self.photo(d["image"], 0.56, 1.33, 6.46, 4.42)
            self.task(d["task"], 7.43, 1.33, 5.35, 4.79, d["explanation"])
            return
        right = d["section"] == "new_knowledge" and self.n_teach % 2 == 0
        x, w = (0.56, 6.48) if right else (7.08, 5.7)
        if d["type"] == "chart":
            self.chart(d["chart"])
        else:
            self.photo(
                d["image"], 7.49 if right else 0.56, 1.33, 5.29 if right else 6.04, 4.31
            )
        self.text(x, 1.34, w, 1.81, d["explanation"], 14)
        self.task(d["task"], x, 3.29, w, 2.8)

    def chart(self, c):
        data = CategoryChartData()
        data.categories = c["categories"]
        data.add_series(c["y"], c["values"])
        self.text(0.56, 1.33, 6.06, 0.4, c["title"], 16, "green", True)
        ch = self.s.shapes.add_chart(
            XL_CHART_TYPE.COLUMN_CLUSTERED, I(0.54), I(1.83), I(6.1), I(3.75), data
        ).chart
        ch.has_legend = False
        ch.has_title = False
        self.style(ch.font, 12)
        ch.series[0].format.fill.solid()
        ch.series[0].format.fill.fore_color.rgb = self.col["teal"]
        for axis, key in [(ch.category_axis, "x"), (ch.value_axis, "y")]:
            axis.has_title = True
            tf = axis.axis_title.text_frame
            tf.text = c[key]
            self.style(tf.paragraphs[0].runs[0].font, 12, "green", True)
            self.style(axis.tick_labels.font, 11.5)
        ch.plots[0].has_data_labels = True
        self.style(ch.plots[0].data_labels.font, 11.5, "ink", True)
        self.text(0.56, 5.72, 6.05, 0.43, c["source"], 11.5, "teal")

    def outcomes(self, d):
        criteria = d["type"] == "criteria"
        self.text(
            0.56,
            1.37,
            6.2,
            0.48,
            "BY THE END, I CAN…" if criteria else "LEARNING OBJECTIVE",
            17,
            "green",
            True,
        )
        if criteria:
            for i, c in enumerate(self.p["success_criteria"]):
                y = 2.05 + i * (3.95 / len(self.p["success_criteria"]))
                self.text(0.56, y, 0.81, 0.45, c["id"], 15, "purple", True)
                self.text(1.43, y, 5.34, 0.95, c["text"], 14)
        else:
            self.text(0.56, 2.03, 6.18, 3.8, self.p["learning_objective"], 19)
        self.task(d["task"], 7.13, 1.33, 5.65, 4.72)

    def tiers(self, d):
        self.text(0.56, 1.27, 12.2, 0.78, d["goal"], 17, "ink", True)
        for i, t in enumerate(d["tiers"]):
            x = 0.56 + i * 4.15
            self.box(x, 2.23, 3.92, 3.82, "white", "purple")
            self.text(x + 0.19, 2.42, 3.55, 0.37, t["name"].upper(), 16, "green", True)
            self.text(x + 0.19, 2.94, 3.55, 0.59, t["scaffold"], 14, "purple", True)
            self.text(x + 0.19, 3.57, 3.55, 1.26, t["help"], 12.5)
            self.text(x + 0.19, 4.95, 3.55, 0.97, t["instruction"], 12.5, "ink", True)

    def hinge(self, d):
        self.text(0.56, 1.33, 12.22, 1.03, d["question"], 17, "ink", True)
        for i, k in enumerate("ABCD"):
            x, y = 0.56 + (i % 2) * 6.27, 2.56 + (i // 2) * 1.86
            self.box(x, y, 5.95, 1.62, "white", "purple")
            self.text(
                x + 0.18, y + 0.15, 0.52, 1.3, k, 24, "purple", True, "center", True
            )
            self.text(
                x + 0.88,
                y + 0.14,
                4.83,
                1.33,
                d["options"][k]["text"],
                14,
                "ink",
                False,
                "left",
                True,
            )
        key = d["correct"]
        return (
            "\n\nAnswer: "
            + key
            + " — "
            + d["options"][key]["text"]
            + "\n"
            + d["guidance"]
            + "\n"
            + "\n".join(
                k + " — " + v["misconception"]
                for k, v in d["options"].items()
                if k != key
            )
        )

    def ticket(self, d):
        self.text(
            0.56,
            1.36,
            12.22,
            0.38,
            "INDEPENDENT • Close your notes and answer each question.",
            13,
            "purple",
            True,
        )
        qs = d["questions"]
        positions = {
            1: [(0.56, 1.9, 12.22, 3.5)],
            2: [(0.56, 1.9, 5.95, 3.5), (6.83, 1.9, 5.95, 3.5)],
            3: [
                (0.56, 1.9, 7.43, 3.5),
                (8.4, 1.9, 4.38, 1.62),
                (8.4, 3.78, 4.38, 1.62),
            ],
        }
        notes = "\n\nMark scheme"
        for i, (q, (x, y, w, h)) in enumerate(zip(qs, positions[len(qs)]), 1):
            self.box(x, y, w, h, "white", "purple")
            label = f"{i}.  " + ", ".join(q["criteria"]) + f"   [{q['marks']}]"
            self.text(x + 0.18, y + 0.09, w - 0.36, 0.28, label, 12, "purple", True)
            space = min(h * 0.51, 0.39 * q["lines"])
            self.text(
                x + 0.18,
                y + 0.41,
                w - 0.36,
                h - space - 0.46,
                q["text"],
                13 if h > 2 else 11.5,
            )
            for j in range(q["lines"]):
                self.box(
                    x + 0.2,
                    y + h - 0.16 - j * space / q["lines"],
                    w - 0.4,
                    0.008,
                    "muted",
                )
            notes += f"\n{label} {q['answer']}"
        self.strip(d["self_check"], True)
        return notes

    def render(self):
        self.n_teach = 0
        for i, d in enumerate(self.p["slides"], 1):
            self.s = self.doc.slides.add_slide(self.doc.slide_layouts[6])
            bg = self.s.background.fill
            bg.solid()
            bg.fore_color.rgb = self.col["page"]
            k = d["type"]
            notes = d["notes"]
            if k == "title":
                self.cover(d)
            else:
                self.header(d)
                if d["section"] == "new_knowledge":
                    self.n_teach += 1
                if k in ("photo", "chart"):
                    self.evidence(d)
                elif k in ("objective", "criteria"):
                    self.outcomes(d)
                elif k == "tiers":
                    self.tiers(d)
                elif k == "hinge":
                    notes += self.hinge(d)
                elif k == "exit":
                    notes += self.ticket(d)
                if k != "exit":
                    self.strip(d["takeaway"])
            self.text(
                12.01 if i > 1 else 5.94,
                7.08 if i > 1 else 7.03,
                0.8,
                0.25,
                f"{i:02} / {len(self.p['slides']):02}",
                11,
                "muted",
                False,
                "right",
            )
            self.s.notes_slide.notes_text_frame.text = notes
        return self.doc


def build(plan, profile, folder):
    return Deck(plan, profile, folder).render()
