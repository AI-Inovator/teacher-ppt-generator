# Teacher PowerPoint Generator v2

## For teachers — start here (5 minutes, no coding experience needed)

**What this is:** you paste one prompt into your normal ChatGPT, Kimi, Gemini or Claude chat. It asks you questions about your lesson, then gives you a file. A small free program on your computer turns that file into a finished, editable PowerPoint in the SciLab design — dark, amber, properly structured, with timings that add up.

**Install it (once):**
1. On this page, click the green **Code** button, then **Download ZIP**. Unzip it anywhere.
2. Install **Python 3.10 or newer** from python.org if you don't already have it (tick "Add Python to PATH" on Windows).
3. Open a terminal/command prompt inside the unzipped folder and run these three lines, one at a time:
   - `python -m venv .venv`
   - Windows: `.venv\Scripts\activate` — Mac/Linux: `source .venv/bin/activate`
   - `python -m pip install -r requirements.txt`
4. See it work straight away — this builds the finished sample lesson:
   - `python -m src.generate --plan samples/sample_lesson.json --profile profiles/default_teacher.json --out out/lesson.pptx`
   - Open `out/lesson.pptx` in PowerPoint. A ready-made copy of that sample deck is also in the `samples` folder — open `samples/sample_lesson.pptx` to see the finished result without running anything.

**Make your own lesson (every time after that):**
1. Paste the whole of `prompts/INTAKE_PROMPT.md` into your ChatGPT / Kimi / Gemini / Claude chat, then paste your teacher profile (edit `profiles/default_teacher.json` once with your school name, colours and preferred structure).
2. Answer the questions it asks you. Check its summary and timing table, then it gives you one block of JSON — save it as a text file, e.g. `samples/my_lesson.json`.
3. Run: `python -m src.generate --plan samples/my_lesson.json --profile profiles/default_teacher.json --out out/my_lesson.pptx` — done. Fully editable in PowerPoint, speaker notes included.

No API keys, no subscriptions beyond the chat you already pay for, and nothing leaves your computer — the builder runs entirely offline.

---

A model-agnostic, offline-first PowerPoint rendering toolkit for classroom teachers. Use an ordinary subscription chat to design the lesson, then render the approved JSON locally using **python-pptx**. ChatGPT, Kimi Pro 3.1, Gemini, Claude and other capable LLM chats can use the same plain-text prompt. No API keys, provider SDKs, account tokens, or paid API calls. The local renderer never contacts a network service.

The design is inspired by the SciLab laboratory aesthetic: deep navy, amber, elegant Georgia display type, Calibri body text, native diagrams and a consistent classroom pacing footer. This is a reusable repository, not a hosted service or an autonomous AI client.

## Quick start

Install Python 3.10 or newer. Extract the ZIP, open a terminal in the extracted `teacher-ppt-generator-v2` folder, and run:

```sh
python -m venv .venv
```

Activate the environment (macOS/Linux: `source .venv/bin/activate`; Windows PowerShell: `.venv\Scripts\Activate.ps1`; Windows Command Prompt: `.venv\Scripts\activate.bat`). If your machine uses the `python3` command, use that in place of `python` to create the environment. Install dependencies once (internet may be required for package installation):

```sh
python -m pip install -r requirements.txt
python -m src.generate --plan samples/sample_lesson.json --profile profiles/default_teacher.json --out out/lesson.pptx
```

Open `out/lesson.pptx` in PowerPoint. The generated sample is also included at `samples/sample_lesson.pptx` for immediate inspection. This builder is deterministic in layout, timing and content, not byte-for-byte file metadata.

Validate without building:
```sh
python -m src.generate --plan samples/sample_lesson.json --profile profiles/default_teacher.json --check
```

Run automated tests (standard-library unittest):
```sh
python -m unittest discover -s tests -v
```

## Your own lesson: the subscription-chat workflow

1. Open your normal ChatGPT, Kimi, Gemini, Claude or other LLM chat. Copy the **entire** text of `prompts/INTAKE_PROMPT.md` and paste it into the chat. It includes the strict schema; no integrations required.
2. Paste your saved teacher profile JSON in the same conversation (edit `profiles/default_teacher.json` or copy it under a different name). Answer the questions the model asks. Do not proceed until the model has confirmed the inputs, timing table and exact slide count.
3. Approve the proposal or ask it to revise. After approval, the model must output one JSON object only. Copy it to a UTF-8 file such as `samples/my_lesson.json` using a text editor (not Word); do not copy Markdown fences. Do not include private pupil data.
4. Save any approved branding changes in your local profile JSON. Explicit lesson choices may override the profile's preferred section list; the builder reports the override, and applies the saved palette/font/school/style regardless. The local tool does not silently amend profile files.
5. Run the check and repair any reported issues in the JSON or ask the chat to regenerate the complete corrected JSON with the error message:
```sh
python -m src.generate --plan samples/my_lesson.json --profile profiles/default_teacher.json --check
python -m src.generate --plan samples/my_lesson.json --profile profiles/default_teacher.json --out out/my_lesson.pptx
```
6. Open the editable PowerPoint, review the content, notes, data and presentation fit, then save any adjustments in PowerPoint. To reuse the lesson plan, retain the JSON.

For a chat that supports actual file creation, paste `prompts/DIRECT_DECK_PROMPT.md` instead. Follow the same intake and confirmation procedure and ask the model for a real downloadable PPTX. This path is independent of the local renderer and its tests: it depends on the chat's file-generation capabilities and may not match the local design precisely. If the chat cannot make a file, use the standard JSON path.

### Intake questions

The prompt asks for: exact learning objective; subject and topic; year group; whole-minute duration; total slide count (including cover); preferred lesson sections; prior knowledge; named misconceptions; saved school branding, palette, fonts and style; resources/accessibility constraints and available data. It waits, asks for missing answers, then confirms the lesson summary and weighted timing table before outputting JSON.

The nine sections are starter, learning objectives, success criteria, new knowledge, scaffolding, student activity, differentiation, checks for understanding and plenary. You select the sequence from these in canonical order. To preserve the requested non-negotiable pedagogy, success criteria, differentiation, check understanding (hinge) and plenary (exit ticket) are mandatory; the other five can be omitted explicitly. The cover is additional but counts within total slides and minutes. Minimum count is five; the chosen sections need at least one content slide apiece plus cover. If the teacher wants fewer slides, the model must ask about changing optional sections or the slide count. Dividers are optional, not substitutes for instruction.

## Timing and curriculum contract

The schema rejects unknown keys, incorrect types, invalid section/layout combinations and missing fields. Cross-field validation checks exact slide count, canonical contiguous sections, one cover first, final exit ticket, required slide types, timings, chart lengths, unique criteria, criterion coverage, all named hinge distractors, distinct tier scaffolds and nonblank notes. The measurable-verb check uses an explicit list of common verbs (see `src/generate.py`); revise unrecognised verbs to one of the accepted verbs.

The timing algorithm reserves one whole minute per slide, distributes the remaining duration proportionally to positive integer weights, floors the shares, and allocates remaining minutes to largest remainders (earliest slide wins ties). It cannot drift: the total is exact. `--check` rejects incorrect timings or allocations. For an explicitly approved repair, add `--retime` to the build command: it recalculates minutes **in memory**, prints corrected section totals, and renders them in footers; it does not overwrite the plan JSON. Review its revised pacing before delivering. `--check --retime` previews the repaired totals without building. Prefer fixing the original JSON using the confirmed timing before sharing it.

## Sample: Year 9 Science, photosynthesis and light intensity

**Objective:** explain how the rate of photosynthesis is affected by light intensity and interpret data on this relationship. All nine sections are included. The teacher has 50 minutes, 15 slides including cover. The graph uses an explicitly illustrative dataset, not experimental measurements.

| Slide | Section | Minutes | What the generated slide looks like |
|---:|---|---:|---|
| 1 | Cover | 2 | Large Georgia title on full navy, amber rule, subtitle and abstract geometry |
| 2 | Starter | 4 | Three retrieval prompts and a blue answer-deliverable strip |
| 3 | Learning objective | 2 | Objective as a serif lead and two concise rows |
| 4 | Success criteria | 2 | SC1–SC3 blue labels beside measurable I can statements |
| 5 | New knowledge | 2 | High-impact section divider with a vertical amber rule |
| 6 | New knowledge | 4 | Native shape flow: inputs, energy, products, plus explanation of light energy |
| 7 | New knowledge | 3 | Numbered measurement and fair-test prompts |
| 8 | Scaffolding | 4 | Native line chart (0–100 relative light units, 0–10 mL/min), question panel and illustrative source label |
| 9 | Scaffolding | 4 | Three linked native panels showing low light, more light and plateau |
| 10 | Student activity | 4 | Pairs plan a fair investigation with numbered steps and a submission strip |
| 11 | Student activity | 4 | Individual graph calculations and evidence-based partner discussion |
| 12 | Differentiation | 5 | Parallel Support/Core/Stretch cards with a shared goal and distinct scaffolds |
| 13 | Check understanding | 4 | Four equally styled A–D hinge choices, answer and misconception response guidance only in notes |
| 14 | Check understanding | 3 | Feedback model addressing the plateau using numeric evidence |
| 15 | Plenary | 3 | Amber-rail exit ticket, one labelled question per criterion, marking guidance in notes |
| | **Total** | **50** | |

## Design and editing

`prompts/SYSTEM_DESIGN.md` documents the design language. The builder uses a widescreen native canvas, text boxes, simple shapes, tables of aligned cards (not flattened images), arrow shapes and actual PowerPoint charts with embedded workbook data. In PowerPoint use **Edit Data** for charts and **Notes** for delivery/answer guidance. The chart has a deliberately light plot surface for readable axes; the rest of the slide is dark.

Edit the school, color hex values, fonts, preferred section list and style in the profile. Default style is `scilab`; `scilab_compact` uses slightly smaller type in the same layouts. Branding choices should preserve contrast. Profile changes are local and reusable. Georgia and Calibri are requested by default; fonts must be available on the viewing computer, and substitutes can change wrapping. This renderer does not embed font files.

## Limits and teacher review

- This produces a **draft for professional review**, not guaranteed curriculum compliance or an automatic teaching decision. Validation proves structural properties, not that a criterion is pedagogically well aligned or that a distractor/classroom response is scientifically valid.
- Model-generated facts, examples and chart data must be verified. Interpret illustrative datasets as examples only; check units, categories and values before teaching. Line charts assume equally spaced numeric categories; use columns for discrete categories. This version supports one native data series per chart.
- The fixed layout system intentionally limits title and body lengths and chart categories. Different fonts, unusually long words, or dense content can cause wrapping. Inspect projected slides, edit or ask the model to shorten/split copy while retaining timing and section requirements. `--check` is not a visual-fit or contrast checker.
- The repository does not automate chatting with external models, log in on your behalf, host a website, or generate photo illustrations. It builds the locally saved approved JSON. Model subscription features vary; manual copy/paste and a terminal are required for the JSON path.
- The included sample deck has been built, reopened and rendered with LibreOffice; native editing behavior in Microsoft PowerPoint and the live chat behavior of every named model have not been separately tested.

## Repository layout

```text
teacher-ppt-generator-v2/
  README.md
  requirements.txt
  .gitignore
  prompts/
    INTAKE_PROMPT.md
    DIRECT_DECK_PROMPT.md
    SYSTEM_DESIGN.md
  schema/lesson.schema.json
  src/
    __init__.py
    generate.py
    build_pptx.py
  profiles/default_teacher.json
  samples/
    sample_lesson.json
    sample_lesson.pptx
  tests/
    __init__.py
    test_build.py
```
