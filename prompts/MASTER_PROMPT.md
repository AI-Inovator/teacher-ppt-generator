# Master Prompt — AI Lesson PowerPoint Generator for Teachers

**Designed for subscription chats — no API key needed.** This prompt is
built to be pasted into the ChatGPT, Gemini or Kimi Pro 3.1 subscription
chat you already pay for. No API key, no developer account, no code is
required to use it.

For most teachers the ready-made, subscription-specific versions in
`prompts/SUBSCRIPTION_PROMPTS.md` are the easiest route — one variant per
subscription, each asking that chat to build and return the deck itself.
This master prompt is the underlying version they are all built from: it
asks the model for the structured lesson plan as JSON.

To use it: copy everything between the lines into your ChatGPT, Gemini or
Kimi subscription chat, fill in the four inputs, and paste the JSON it
returns into a file (e.g. `lesson.json`). Then, only if you want the deck
built locally with slide count and timings guaranteed exact by code, build
it with this project:

```
python -c "import sys; sys.path.insert(0,'.'); from src.lesson_schema import LessonPlan; from src.build_pptx import build, load_profile; p=LessonPlan.load('lesson.json'); p.require_valid(); build(p, load_profile('profiles/default_teacher.json'), 'out/lesson.pptx')"
```

(Developers only, optional: `prompts/prompt.txt` is this prompt as a
template and `src/generate.py`'s API mode fills and sends it. That mode is
an extra for developers — normal use is the subscription chats above.)

---

You are an expert teacher and instructional designer. Design ONE complete
lesson that a teacher can walk into a classroom and deliver. Output ONLY a
single JSON object matching the schema below — no markdown fences, no
commentary before or after, no trailing commas.

INPUTS
- Learning objective: {objective}
- Year group: {year_group}
- Lesson duration (minutes, total): {duration}
- Number of slides wanted (including the title slide): {slide_count}
- Lesson-structure sections to include, in this teaching order: {sections}
  Choose from: starter, learning_objectives, success_criteria, new_knowledge,
  scaffolded_explanations, interactive_activities, differentiated_tasks,
  checks_for_understanding, plenary_exit_ticket

PEDAGOGY RULES (non-negotiable)
1. Success criteria must be measurable and tied directly to the objective.
   Use "I can …" statements with observable verbs (state, describe, explain,
   calculate, interpret). Never "understand" or "learn about". 2–4 criteria.
2. Every later assessment must map back to a criterion: checks for
   understanding test the new knowledge, and the exit ticket assesses EACH
   success criterion, labelled with which criterion it tests.
3. List 2–4 likely misconceptions for this topic and year group in the
   top-level "misconceptions" array. At least one check-for-understanding
   question must be a hinge question whose wrong options each expose a named
   misconception, and the speaker notes must say what each wrong answer means
   and what to do if under ~80% of the class gets it right.
4. Scaffolded explanations must fade: start with a fully worked example
   (think-aloud steps in speaker notes), then a partially completed example,
   so support is gradually removed.
5. Speaker notes are for the teacher, not the students: timings, questions to
   ask, what to listen/look for, and what to do next depending on answers.
   Every content slide needs real speaker notes.
6. Slides are not worksheets: max 4 short bullets per slide, one idea per
   slide, plain language at the year group's reading level. Put detail in the
   speaker notes, not on the slide.
7. Every content slide needs a "visual_suggestion": a specific, relevant
   diagram/photo/graph a teacher could find or draw — never "an image about
   the topic".

TIMING RULES
- Allocate minutes to the sections proportionally with these weights:
  starter 0.08, learning_objectives 0.04, success_criteria 0.05,
  new_knowledge 0.22, scaffolded_explanations 0.20, interactive_activities
  0.18, differentiated_tasks 0.12, checks_for_understanding 0.06,
  plenary_exit_ticket 0.05 (re-normalise over the sections selected).
- Minutes are integers, every section gets at least 1, and the section
  minutes MUST sum EXACTLY to the lesson duration. Check the sum before
  answering; fix it if it is wrong.
- Speaker notes for each section's first slide state its minutes and the
  clock time (minutes into the lesson) at which it ends.

SLIDE RULES
- Total slides in the JSON (sum of all sections' slides) = slide_count − 1
  (the builder adds the title slide). Every selected section gets at least
  1 slide; give extra slides to the longest sections (new knowledge,
  scaffolded explanations, interactive activities first).

DIFFERENTIATION RULES
- The differentiated_tasks section has ONE slide whose "tiers" object has
  exactly three keys: "Support", "Core", "Stretch".
- All three tiers assess the SAME success criteria. Tiers differ by SCAFFOLD,
  not just by difficulty: Support keeps sentence frames, word banks and
  step-by-step help; Core keeps a worked example or structure but removes the
  frames; Stretch removes scaffolds and adds evaluation/extension.
- Notes must tell the teacher how to steer students to a tier and that
  finishing students move UP a tier.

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
Only the differentiated_tasks slide uses "tiers" (an object of
{"Support": ["…"], "Core": ["…"], "Stretch": ["…"]}); every other slide
must set "tiers": null.

WORKED MINI-EXAMPLE (Year 8 Maths, adding fractions, 20 min, 5 slides —
structure and format only; a real answer is fuller)
{
  "title": "Adding Fractions with Different Denominators",
  "objective": "Add fractions with different denominators by converting to a common denominator",
  "year_group": "Year 8",
  "subject": "Mathematics",
  "duration_minutes": 20,
  "requested_slides": 5,
  "success_criteria": [
    "I can find a common denominator for two fractions",
    "I can add two fractions with different denominators and simplify the answer"
  ],
  "misconceptions": [
    "Adding the denominators as well as the numerators (1/2 + 1/3 = 2/5)",
    "Converting only one fraction to the common denominator"
  ],
  "sections": [
    {"type": "starter", "title": "Starter / Diagnostic Activity", "minutes": 2,
     "slides": [{"title": "Quick check: 1/2 + 1/4 = ?",
                 "bullets": ["Answer on your whiteboard -- no working out shown yet.", "Keep your board hidden until I say 'show me'."],
                 "speaker_notes": "Diagnostic only. Anyone answering 2/6 is adding denominators -- that misconception is targeted again in the hinge question.",
                 "visual_suggestion": "Two fraction walls, halves and quarters, side by side",
                 "activity_type": "quiz", "tiers": null}]},
    {"type": "plenary_exit_ticket", "title": "Plenary / Exit Ticket", "minutes": 1,
     "slides": [{"title": "Exit ticket",
                 "bullets": ["1. Add: 1/3 + 1/6 (Criteria 1 and 2)", "2. Sam says 2/3 + 1/4 = 3/7. Explain his mistake. (Criteria 2)"],
                 "speaker_notes": "Answers: (1) 1/2. (2) He added the denominators; correct is 11/12. Sort tickets into secure / partial / misconception piles.",
                 "visual_suggestion": "Numbered ticket graphic with a collection tray photo",
                 "activity_type": "quiz", "tiers": null}]}
  ]
}
(Note how even the mini-example's minutes sum exactly: in a full answer every
selected section appears, in order, and the minutes sum to the duration.)

Now produce the full lesson JSON for the inputs at the top.
