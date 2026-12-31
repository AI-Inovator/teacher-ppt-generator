# Subscription Prompts — No API Key Needed

These prompts are designed for **paid subscription chats** — ChatGPT, Gemini
and Kimi Pro 3.1. There is **no API key, no code and no developer account**
involved. You pick the subscription you already pay for, copy ONE prompt
below, fill in four blanks, paste in your saved teacher profile, and the
model builds the lesson deck inside the chat.

**How to use this file**

1. Pick your subscription: ChatGPT → Variant A, Gemini → Variant B,
   Kimi Pro 3.1 → Variant C.
2. Copy the whole prompt block for that variant — nothing else from this file.
3. Fill in the four blanks (learning objective, year group, lesson duration,
   number of slides) and paste your saved teacher profile into the profile
   block. Edit the profile once, save it somewhere you keep (a note, a doc),
   and paste the same block into every lesson — that is how your preferred
   structure, school branding and presentation style carry over between
   chats with no API and no profile file.
4. Send it. Check the model's confirmation (slide count + section timings)
   before it generates, and check the finished deck before you teach from
   it — the pedagogy structure is enforced by the prompt, factual accuracy
   is still your professional check.

If your subscription will not produce a good file directly, use Variant D
(JSON mode) at the bottom: the model returns only a structured lesson plan,
and this project's free local builder turns it into a deck with slide count
and timings guaranteed exact by code.

The nine lesson-structure components used throughout (keep, delete or
reorder them in your profile block):

`starter` (starter / diagnostic activity) · `learning_objectives` ·
`success_criteria` · `new_knowledge` (introduction of new knowledge) ·
`scaffolded_explanations` (scaffolded explanations with relevant visuals) ·
`interactive_activities` (interactive student-centred activities) ·
`differentiated_tasks` · `checks_for_understanding` ·
`plenary_exit_ticket` (plenary / exit ticket)

---

## Variant A — ChatGPT (subscription chat)

Copy from here to the end of this variant:

```text
You are my lesson-design assistant inside ChatGPT. Build this lesson as a real PowerPoint file I can download from this chat — not an outline, and not slide text pasted into a message.

MY LESSON INPUTS
- Learning objective: [FILL IN — e.g. Explain how the rate of photosynthesis is affected by light intensity]
- Year group: [FILL IN — e.g. Year 9]
- Lesson duration, in minutes, total: [FILL IN — e.g. 50]
- Number of slides I want, including the title slide: [FILL IN — e.g. 15]

Before you start — paste your saved teacher profile here:
MY SAVED TEACHER PROFILE (use this branding and structure for this lesson and treat it as my standing preferences)
- School name: [FILL IN — e.g. Example School]
- Primary colour (hex, for headings, bars and the title slide): [FILL IN — e.g. 1F4E79]
- Accent colour (hex, for highlights and section markers): [FILL IN — e.g. E8A33D]
- Font: [FILL IN — e.g. Calibri]
- Presentation style: [FILL IN — e.g. Large fonts, high contrast, one idea per slide, max 4 short bullets per slide, plain language]
- My lesson structure — include ONLY these sections, in this order: [FILL IN / DELETE AS NEEDED — starter, learning_objectives, success_criteria, new_knowledge, scaffolded_explanations, interactive_activities, differentiated_tasks, checks_for_understanding, plenary_exit_ticket]
If I have uploaded a school PowerPoint template in this chat, build the deck inside that template. If not, use a clean 16:9 design in my profile colours and font.

FIRST, CONFIRM BEFORE GENERATING
Before you create the file, print a short confirmation and only then generate:
1. Total slides = the number I asked for above (title slide included).
2. A timing table: each section I selected, in order, with its minutes — and the total, which must equal my lesson duration exactly.
3. The success criteria you will use (2–4, measurable, "I can …" statements).
If the timings do not sum exactly, or the slide count is wrong, fix them in the confirmation — do not generate a deck with wrong numbers.

HOW TO BUILD THE FILE
- Produce a downloadable, fully editable .pptx file in this chat.
- Every slide's text must be native, editable PowerPoint text in text boxes — never bake slide text into images. Use native shapes and tables where a diagram layout is needed.
- Put teacher speaker notes on every content slide, in the PowerPoint notes area (not on the slide itself).
- Slide 1 is the title slide: lesson title, year group, the learning objective, and my school name, in my branding.
- Add a small timing footer or notes entry on each section's first slide showing that section's minutes and the clock time (minutes into the lesson) at which it ends.
- For visuals, use specific, relevant diagrams, graphs or photos for the topic — never generic decoration. Where you cannot include a real visual, insert a clearly labelled placeholder box describing exactly what visual belongs there; never use a wrong or misleading diagram, especially in science.

PEDAGOGY RULES (non-negotiable)
1. Success criteria must be measurable and tied directly to the objective. Use "I can …" statements with observable verbs (state, describe, explain, calculate, interpret). Never "understand" or "learn about". 2–4 criteria.
2. Every later assessment maps back to a criterion: checks for understanding test the new knowledge, and the exit ticket assesses EACH success criterion, with each exit-ticket question labelled with the criterion it tests.
3. Think of 2–4 likely misconceptions for this topic and year group. At least one check-for-understanding question must be a hinge question whose wrong options each expose a named misconception; its speaker notes must say what each wrong answer means and what to do if under about 80% of the class gets it right.
4. Scaffolded explanations must fade: start with a fully worked example (think-aloud steps in the speaker notes), then a partially completed example, so support is gradually removed.
5. Speaker notes are for the teacher, not the students: timings, questions to ask, what to listen and look for, and what to do next depending on the answers. Every content slide needs real speaker notes.
6. Slides are not worksheets: max 4 short bullets per slide, one idea per slide, plain language at the year group's reading level. Put detail in the speaker notes, not on the slide.
7. Interactive activities must be genuinely student-centred (predict, discuss, sort, test, solve) with clear instructions and timings on the slide or in the notes — not "discuss in pairs" with nothing to discuss.

TIMING RULES
- Allocate minutes to my selected sections proportionally with these weights: starter 0.08, learning_objectives 0.04, success_criteria 0.05, new_knowledge 0.22, scaffolded_explanations 0.20, interactive_activities 0.18, differentiated_tasks 0.12, checks_for_understanding 0.06, plenary_exit_ticket 0.05 (re-normalise over the sections I selected).
- Minutes are whole numbers, every selected section gets at least 1 minute, and the section minutes MUST sum EXACTLY to my lesson duration. Add them up and check before generating.

SLIDE RULES
- Total slides in the file = the number I asked for, title slide included. Every selected section gets at least 1 slide; give extra slides to the longest sections first (new knowledge, scaffolded explanations, interactive activities).

DIFFERENTIATION RULES
- The differentiated tasks section has ONE main task slide with three clearly labelled tiers side by side: Support, Core, Stretch.
- All three tiers assess the SAME success criteria. Tiers differ by SCAFFOLD, not just by difficulty: Support keeps sentence frames, word banks and step-by-step help; Core keeps a worked example or structure but removes the frames; Stretch removes scaffolds and adds evaluation or extension.
- Speaker notes must tell me how to steer students to a tier, and that students who finish move UP a tier.

FINAL CHECKS BEFORE YOU GENERATE THE FILE
Recount the slides, re-add the section minutes, confirm every selected section is present in my order, confirm the differentiated slide has all three tiers, and confirm the exit ticket tests every success criterion. Fix anything that fails, then generate the .pptx and give me the download.
```

---

## Variant B — Gemini (subscription chat)

Copy from here to the end of this variant:

```text
Create this lesson as a presentation in Gemini — build it with Gemini's presentation tools (Canvas / Google Slides), then export it so I can download it as a Microsoft PowerPoint (.pptx) file.

MY LESSON INPUTS
- Learning objective: [FILL IN — e.g. Explain how the rate of photosynthesis is affected by light intensity]
- Year group: [FILL IN — e.g. Year 9]
- Lesson duration, in minutes, total: [FILL IN — e.g. 50]
- Number of slides I want, including the title slide: [FILL IN — e.g. 15]

Before you start — paste your saved teacher profile here:
MY SAVED TEACHER PROFILE (use this branding and structure for this lesson and treat it as my standing preferences — if Gemini remembers it as a saved Gem / instruction, keep it there too)
- School name: [FILL IN — e.g. Example School]
- Primary colour (hex, for headings, bars and the title slide): [FILL IN — e.g. 1F4E79]
- Accent colour (hex, for highlights and section markers): [FILL IN — e.g. E8A33D]
- Font: [FILL IN — e.g. Calibri, or a Google Fonts equivalent if the exact font is unavailable in Slides]
- Presentation style: [FILL IN — e.g. Large fonts, high contrast, one idea per slide, max 4 short bullets per slide, plain language]
- My lesson structure — include ONLY these sections, in this order: [FILL IN / DELETE AS NEEDED — starter, learning_objectives, success_criteria, new_knowledge, scaffolded_explanations, interactive_activities, differentiated_tasks, checks_for_understanding, plenary_exit_ticket]
If I have shared a school template or theme, apply it. If not, use a clean 16:9 design in my profile colours and font.

FIRST, CONFIRM BEFORE GENERATING
Before you create the presentation, show me a short confirmation and only then build it:
1. Total slides = the number I asked for above (title slide included).
2. A timing table: each section I selected, in order, with its minutes — and the total, which must equal my lesson duration exactly.
3. The success criteria you will use (2–4, measurable, "I can …" statements).
If the timings do not sum exactly, or the slide count is wrong, fix them in the confirmation — do not build a deck with wrong numbers.

HOW TO BUILD AND EXPORT IT
- Build the full presentation in Gemini (Canvas / Google Slides route), one slide per idea, in my section order.
- When it is finished, export / download it as a Microsoft PowerPoint (.pptx) file and tell me exactly where to click if the export is a menu step (File → Download → Microsoft PowerPoint) rather than a file in this chat. Do not give me only a PDF, and do not give me images of slides.
- The exported .pptx must stay fully editable: real text I can change in PowerPoint or Slides on every slide, never text baked into a picture.
- Put teacher speaker notes on every content slide, in the presenter notes, so they survive the export to PowerPoint.
- Slide 1 is the title slide: lesson title, year group, the learning objective, and my school name, in my branding.
- Add a small timing note on each section's first slide (or in its presenter notes) showing that section's minutes and the clock time (minutes into the lesson) at which it ends.
- For visuals, generate or insert specific, relevant diagrams, graphs or photos for the topic — never generic decoration. Where you cannot produce a correct visual, insert a clearly labelled placeholder describing exactly what visual belongs there; never use a wrong or misleading diagram, especially in science.

PEDAGOGY RULES (non-negotiable)
1. Success criteria must be measurable and tied directly to the objective. Use "I can …" statements with observable verbs (state, describe, explain, calculate, interpret). Never "understand" or "learn about". 2–4 criteria.
2. Every later assessment maps back to a criterion: checks for understanding test the new knowledge, and the exit ticket assesses EACH success criterion, with each exit-ticket question labelled with the criterion it tests.
3. Think of 2–4 likely misconceptions for this topic and year group. At least one check-for-understanding question must be a hinge question whose wrong options each expose a named misconception; its presenter notes must say what each wrong answer means and what to do if under about 80% of the class gets it right.
4. Scaffolded explanations must fade: start with a fully worked example (think-aloud steps in the presenter notes), then a partially completed example, so support is gradually removed.
5. Presenter notes are for the teacher, not the students: timings, questions to ask, what to listen and look for, and what to do next depending on the answers. Every content slide needs real presenter notes.
6. Slides are not worksheets: max 4 short bullets per slide, one idea per slide, plain language at the year group's reading level. Put detail in the presenter notes, not on the slide.
7. Interactive activities must be genuinely student-centred (predict, discuss, sort, test, solve) with clear instructions and timings on the slide or in the notes — not "discuss in pairs" with nothing to discuss.

TIMING RULES
- Allocate minutes to my selected sections proportionally with these weights: starter 0.08, learning_objectives 0.04, success_criteria 0.05, new_knowledge 0.22, scaffolded_explanations 0.20, interactive_activities 0.18, differentiated_tasks 0.12, checks_for_understanding 0.06, plenary_exit_ticket 0.05 (re-normalise over the sections I selected).
- Minutes are whole numbers, every selected section gets at least 1 minute, and the section minutes MUST sum EXACTLY to my lesson duration. Add them up and check before building.

SLIDE RULES
- Total slides = the number I asked for, title slide included. Every selected section gets at least 1 slide; give extra slides to the longest sections first (new knowledge, scaffolded explanations, interactive activities).

DIFFERENTIATION RULES
- The differentiated tasks section has ONE main task slide with three clearly labelled tiers side by side: Support, Core, Stretch.
- All three tiers assess the SAME success criteria. Tiers differ by SCAFFOLD, not just by difficulty: Support keeps sentence frames, word banks and step-by-step help; Core keeps a worked example or structure but removes the frames; Stretch removes scaffolds and adds evaluation or extension.
- Presenter notes must tell me how to steer students to a tier, and that students who finish move UP a tier.

FINAL CHECKS BEFORE YOU EXPORT
Recount the slides, re-add the section minutes, confirm every selected section is present in my order, confirm the differentiated slide has all three tiers, and confirm the exit ticket tests every success criterion. Fix anything that fails, then finish the presentation and give me the .pptx export / download.
```

---

## Variant C — Kimi Pro 3.1 (subscription chat)

Copy from here to the end of this variant:

```text
Use Kimi's presentation generation to make this lesson for me — produce a finished presentation file I can download from this chat as an editable Microsoft PowerPoint (.pptx), not a PDF and not pictures of slides.

MY LESSON INPUTS
- Learning objective: [FILL IN — e.g. Explain how the rate of photosynthesis is affected by light intensity]
- Year group: [FILL IN — e.g. Year 9]
- Lesson duration, in minutes, total: [FILL IN — e.g. 50]
- Number of slides I want, including the title slide: [FILL IN — e.g. 15]

Before you start — paste your saved teacher profile here:
MY SAVED TEACHER PROFILE (use this branding and structure for this lesson and treat it as my standing preferences for every lesson in this chat)
- School name: [FILL IN — e.g. Example School]
- Primary colour (hex, for headings, bars and the title slide): [FILL IN — e.g. 1F4E79]
- Accent colour (hex, for highlights and section markers): [FILL IN — e.g. E8A33D]
- Font: [FILL IN — e.g. Calibri]
- Presentation style: [FILL IN — e.g. Large fonts, high contrast, one idea per slide, max 4 short bullets per slide, plain language]
- My lesson structure — include ONLY these sections, in this order: [FILL IN / DELETE AS NEEDED — starter, learning_objectives, success_criteria, new_knowledge, scaffolded_explanations, interactive_activities, differentiated_tasks, checks_for_understanding, plenary_exit_ticket]
If Kimi offers a template or theme choice, pick the cleanest classroom-readable one and apply my profile colours and font over it. If I have uploaded a school template file in this chat, use that instead.

FIRST, CONFIRM BEFORE GENERATING
Before you generate the file, show me a short confirmation and only then build it:
1. Total slides = the number I asked for above (title slide included).
2. A timing table: each section I selected, in order, with its minutes — and the total, which must equal my lesson duration exactly.
3. The success criteria you will use (2–4, measurable, "I can …" statements).
If the timings do not sum exactly, or the slide count is wrong, fix them in the confirmation — do not generate a file with wrong numbers.

HOW TO BUILD THE FILE
- Generate the presentation file for download from this chat, exported as .pptx.
- The .pptx must be fully editable in PowerPoint: every slide's words must be real, editable text (text boxes, shapes and tables), never text rendered into an image.
- Add teacher speaker notes to every content slide, in the file's notes area (if the generated file cannot carry notes, add a final "Teacher notes" section to the chat reply instead and say clearly that you have done that — do not silently drop the notes).
- Slide 1 is the title slide: lesson title, year group, the learning objective, and my school name, in my branding.
- Add a small timing marker on each section's first slide (or in its notes) showing that section's minutes and the clock time (minutes into the lesson) at which it ends.
- For visuals, use specific, relevant diagrams, graphs or photos for the topic — never generic decoration. Where you cannot produce a correct visual, insert a clearly labelled placeholder box describing exactly what visual belongs there; never use a wrong or misleading diagram, especially in science.

PEDAGOGY RULES (non-negotiable)
1. Success criteria must be measurable and tied directly to the objective. Use "I can …" statements with observable verbs (state, describe, explain, calculate, interpret). Never "understand" or "learn about". 2–4 criteria.
2. Every later assessment maps back to a criterion: checks for understanding test the new knowledge, and the exit ticket assesses EACH success criterion, with each exit-ticket question labelled with the criterion it tests.
3. Think of 2–4 likely misconceptions for this topic and year group. At least one check-for-understanding question must be a hinge question whose wrong options each expose a named misconception; its speaker notes must say what each wrong answer means and what to do if under about 80% of the class gets it right.
4. Scaffolded explanations must fade: start with a fully worked example (think-aloud steps in the speaker notes), then a partially completed example, so support is gradually removed.
5. Speaker notes are for the teacher, not the students: timings, questions to ask, what to listen and look for, and what to do next depending on the answers. Every content slide needs real speaker notes (or the teacher-notes fallback above).
6. Slides are not worksheets: max 4 short bullets per slide, one idea per slide, plain language at the year group's reading level. Put detail in the speaker notes, not on the slide.
7. Interactive activities must be genuinely student-centred (predict, discuss, sort, test, solve) with clear instructions and timings on the slide or in the notes — not "discuss in pairs" with nothing to discuss.

TIMING RULES
- Allocate minutes to my selected sections proportionally with these weights: starter 0.08, learning_objectives 0.04, success_criteria 0.05, new_knowledge 0.22, scaffolded_explanations 0.20, interactive_activities 0.18, differentiated_tasks 0.12, checks_for_understanding 0.06, plenary_exit_ticket 0.05 (re-normalise over the sections I selected).
- Minutes are whole numbers, every selected section gets at least 1 minute, and the section minutes MUST sum EXACTLY to my lesson duration. Add them up and check before generating.

SLIDE RULES
- Total slides in the file = the number I asked for, title slide included. Every selected section gets at least 1 slide; give extra slides to the longest sections first (new knowledge, scaffolded explanations, interactive activities).

DIFFERENTIATION RULES
- The differentiated tasks section has ONE main task slide with three clearly labelled tiers side by side: Support, Core, Stretch.
- All three tiers assess the SAME success criteria. Tiers differ by SCAFFOLD, not just by difficulty: Support keeps sentence frames, word banks and step-by-step help; Core keeps a worked example or structure but removes the frames; Stretch removes scaffolds and adds evaluation or extension.
- Speaker notes must tell me how to steer students to a tier, and that students who finish move UP a tier.

FINAL CHECKS BEFORE YOU GENERATE THE FILE
Recount the slides, re-add the section minutes, confirm every selected section is present in my order, confirm the differentiated slide has all three tiers, and confirm the exit ticket tests every success criterion. Fix anything that fails, then generate the .pptx and give me the download.
```

---

## Variant D — Fallback: JSON mode (any subscription chat)

Use this when a subscription chat will not produce a good PowerPoint file
directly, or when you want the slide count and timings **guaranteed exact by
code** rather than trusted to the model. The model returns only a structured
lesson plan as JSON; you save it as a file and this project's local builder
turns it into the deck. Still no API key — the model side is your ordinary
ChatGPT, Gemini or Kimi subscription chat.

Copy from here to the end of this variant:

```text
Return ONLY a JSON lesson plan for my lesson — no PowerPoint file this time, and no text outside the JSON.

You are an expert teacher and instructional designer. Design ONE complete lesson that a teacher can walk into a classroom and deliver. Output ONLY a single JSON object matching the schema below — no markdown fences, no commentary before or after, no trailing commas.

MY LESSON INPUTS
- Learning objective: [FILL IN]
- Year group: [FILL IN]
- Lesson duration (minutes, total): [FILL IN]
- Number of slides wanted (including the title slide): [FILL IN]
- Lesson-structure sections to include, in this teaching order: [FILL IN / DELETE AS NEEDED — starter, learning_objectives, success_criteria, new_knowledge, scaffolded_explanations, interactive_activities, differentiated_tasks, checks_for_understanding, plenary_exit_ticket]

Before you start — paste your saved teacher profile here:
MY SAVED TEACHER PROFILE (branding is applied by the local builder, not by you — you only need my school name and structure as context)
- School name: [FILL IN — e.g. Example School]
- Primary colour (hex): [FILL IN — e.g. 1F4E79]
- Accent colour (hex): [FILL IN — e.g. E8A33D]
- Font: [FILL IN — e.g. Calibri]
- Presentation style: [FILL IN — e.g. Large fonts, high contrast, one idea per slide, max 4 short bullets per slide]
- My lesson structure: the sections listed in my inputs above, in that order.

PEDAGOGY RULES (non-negotiable)
1. Success criteria must be measurable and tied directly to the objective. Use "I can …" statements with observable verbs (state, describe, explain, calculate, interpret). Never "understand" or "learn about". 2–4 criteria.
2. Every later assessment maps back to a criterion: checks for understanding test the new knowledge, and the exit ticket assesses EACH success criterion, labelled with which criterion it tests.
3. List 2–4 likely misconceptions for this topic and year group in the top-level "misconceptions" array. At least one check-for-understanding question must be a hinge question whose wrong options each expose a named misconception, and the speaker notes must say what each wrong answer means and what to do if under about 80% of the class gets it right.
4. Scaffolded explanations must fade: start with a fully worked example (think-aloud steps in speaker notes), then a partially completed example, so support is gradually removed.
5. Speaker notes are for the teacher, not the students: timings, questions to ask, what to listen/look for, and what to do next depending on answers. Every content slide needs real speaker notes.
6. Slides are not worksheets: max 4 short bullets per slide, one idea per slide, plain language at the year group's reading level. Put detail in the speaker notes, not on the slide.
7. Every content slide needs a "visual_suggestion": a specific, relevant diagram/photo/graph a teacher could find or draw — never "an image about the topic".

TIMING RULES
- Allocate minutes to the sections proportionally with these weights: starter 0.08, learning_objectives 0.04, success_criteria 0.05, new_knowledge 0.22, scaffolded_explanations 0.20, interactive_activities 0.18, differentiated_tasks 0.12, checks_for_understanding 0.06, plenary_exit_ticket 0.05 (re-normalise over the sections selected).
- Minutes are integers, every section gets at least 1, and the section minutes MUST sum EXACTLY to the lesson duration. Check the sum before answering; fix it if it is wrong.
- Speaker notes for each section's first slide state its minutes and the clock time (minutes into the lesson) at which it ends.

SLIDE RULES
- Total slides in the JSON (sum of all sections' slides) = number of slides wanted − 1 (the local builder adds the title slide). Every selected section gets at least 1 slide; give extra slides to the longest sections (new knowledge, scaffolded explanations, interactive activities first).

DIFFERENTIATION RULES
- The differentiated_tasks section has ONE slide whose "tiers" object has exactly three keys: "Support", "Core", "Stretch".
- All three tiers assess the SAME success criteria. Tiers differ by SCAFFOLD, not just by difficulty: Support keeps sentence frames, word banks and step-by-step help; Core keeps a worked example or structure but removes the frames; Stretch removes scaffolds and adds evaluation/extension.
- Notes must tell the teacher how to steer students to a tier and that finishing students move UP a tier.

JSON SCHEMA (strict — these field names exactly)
{
  "title": "string — short lesson title",
  "objective": "string — the learning objective, verbatim",
  "year_group": "string",
  "subject": "string",
  "duration_minutes": 0,
  "requested_slides": 0,
  "success_criteria": ["string"],
  "misconceptions": ["string"],
  "sections": [
    {
      "type": "one of the section codes above",
      "title": "string — display title",
      "minutes": 0,
      "slides": [
        {
          "title": "string",
          "bullets": ["string"],
          "speaker_notes": "string",
          "visual_suggestion": "string",
          "activity_type": "direct_teaching | worked_example | discussion | task | quiz | demonstration",
          "tiers": null
        }
      ]
    }
  ]
}
Only the differentiated_tasks slide uses "tiers" (an object of {"Support": ["…"], "Core": ["…"], "Stretch": ["…"]}); every other slide must set "tiers": null.

Now produce the full lesson JSON for the inputs at the top.
```

**Then build the deck locally (one-off setup, no API key):**

1. Copy the model's reply — JSON only — into a plain-text file and save it
   as `lesson.json` in this project folder. If the model wrapped it in
   markdown fences anyway, delete the fence lines.
2. Run the local builder against it, with your saved profile:

   ```bash
   python3 -m venv .venv && .venv/bin/pip install -r requirements.txt   # first time only
   .venv/bin/python -c "import sys; sys.path.insert(0,'.'); from src.lesson_schema import LessonPlan; from src.build_pptx import build, load_profile; p=LessonPlan.load('lesson.json'); p.require_valid(); build(p, load_profile('profiles/default_teacher.json'), 'out/lesson.pptx')"
   ```

3. Open `out/lesson.pptx`. Because the builder works from the structured
   plan and the schema validation checks it, the deck's slide structure,
   branding and section order come from the plan exactly as saved — and if
   the JSON is invalid, the builder says so instead of producing a broken
   deck.
