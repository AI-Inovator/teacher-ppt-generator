# Teacher PowerPoint Generator (prototype)

A specialised AI PowerPoint generator for teachers — Trevor's idea, built as
a working prototype. A teacher enters a learning objective, year group,
lesson duration and slide count, ticks the lesson-structure components they
want, and gets a **fully editable PowerPoint** built around real pedagogy:
measurable success criteria tied to the objective, scaffolded explanations
that fade, three-tier differentiation (Support / Core / Stretch) that differs
by *scaffold* not just difficulty, misconception-based checks for
understanding, and an exit ticket that assesses the success criteria.

## Primary way to use it: your subscription chat — no API key

**No API key is needed. Normal use needs no API key, no developer account
and no code.** This is built for the AI subscriptions teachers already pay
for — **ChatGPT, Gemini, or Kimi Pro 3.1** — and runs inside those chats.

1. **Pick your subscription** and open `prompts/SUBSCRIPTION_PROMPTS.md`:
   ChatGPT → Variant A, Gemini → Variant B, Kimi Pro 3.1 → Variant C.
2. **Copy that one prompt.** Each variant is self-contained and tailored to
   its chat — ChatGPT is asked to build and return a downloadable .pptx
   file, Gemini to build the presentation via its Slides/Canvas route and
   export it as .pptx, Kimi to generate the presentation file for download
   as editable .pptx.
3. **Fill in the four blanks** — learning objective, year group, lesson
   duration (minutes), number of slides — and **paste your saved teacher
   profile** into the profile block in the prompt (your chosen lesson
   structure, school name, colours and font). Edit that profile block once,
   keep it in a note, and paste the same block into every lesson: that is
   how your saved preferences carry over in subscription use.
4. **Check the confirmation, then download the deck.** Each prompt makes
   the model confirm the slide count and the per-section timings — which
   must sum exactly to your lesson duration — before it generates. Open the
   .pptx in PowerPoint, Google Slides or LibreOffice; the slides are
   editable text and shapes, with teacher speaker notes.

The same pedagogy rules sit inside every variant: measurable "I can …"
success criteria tied to the objective, scaffolded explanations that fade
from a fully worked example, differentiation in three tiers that differ by
scaffold, a hinge question whose wrong answers expose named misconceptions,
and an exit ticket that tests each success criterion.

`prompts/MASTER_PROMPT.md` is the master prompt the variants are built
from, also designed for ChatGPT / Gemini / Kimi subscription chats, no API
key needed.

### If a subscription chat produces a poor file: JSON mode

Variant D at the bottom of `prompts/SUBSCRIPTION_PROMPTS.md` is the
fallback: the model returns only a structured lesson plan (strict JSON,
same schema as the code in this project). Save the reply as a `.json` file
and feed it to the local builder below — the builder then produces the deck
with the slide structure and timings taken exactly from the plan. Still no
API key anywhere in that flow.

## Saved teacher preferences

There are two equivalent ways to keep your preferences, one per workflow:

- **Subscription chats:** the *saved teacher profile block* in each prompt
  in `prompts/SUBSCRIPTION_PROMPTS.md` — your preferred lesson structure
  (which of the nine components, in teaching order), school name,
  primary/accent colours, font and presentation style, pasted into the chat
  each time.
- **Local builder:** `profiles/default_teacher.json` holds the same things
  as a file, and the builder applies the branding to every slide and the
  structure to every run.

The nine components: `starter`, `learning_objectives`, `success_criteria`,
`new_knowledge`, `scaffolded_explanations`, `interactive_activities`,
`differentiated_tasks`, `checks_for_understanding`, `plenary_exit_ticket`.

## Optional: local builder (no subscription needed for demo mode)

The local builder in this repo is optional. It needs no subscription and no
API key for its demo mode, and it is also what turns a JSON-mode plan
(Variant D above) into a deck.

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m src.generate --demo --out out/sample_lesson.pptx
```

Demo mode uses a built-in, fully written **Year 9 Science lesson on
photosynthesis and limiting factors** (50 minutes, 15 slides, all nine
structure components). Open `out/sample_lesson.pptx` in PowerPoint, Google
Slides or LibreOffice — every word and shape is editable, and every content
slide has teacher speaker notes. Section timings are allocated in code and
sum **exactly** to the lesson duration.

Change the shape of the demo lesson:

```bash
.venv/bin/python -m src.generate --demo --duration 37 --slides 12 --out out/shorter.pptx
```

Timings re-allocate and still sum exactly; slide counts re-distribute with
at least one slide per selected section.

To build a deck from a JSON-mode plan instead, follow the two commands in
Variant D of `prompts/SUBSCRIPTION_PROMPTS.md`.

### Optional developer extra: API / LLM mode (not required)

For developers only — **this is not the normal way to use the product, and
no teacher needs it.** If you happen to have an API key of your own, the
local CLI can fill `prompts/prompt.txt`, call a model API directly, and
build the deck in one step:

```bash
export NVIDIA_API_KEY=...        # or GEMINI_API_KEY, or OPENAI_API_KEY
.venv/bin/python -m src.generate \
  --objective "Explain how the rate of photosynthesis is affected by light intensity" \
  --year "Year 9" --duration 50 --slides 15 \
  --profile profiles/default_teacher.json --out out/lesson.pptx
```

In that mode the code parses the returned JSON, **re-allocates the timings
in code** so they sum exactly (the model is not trusted with arithmetic),
validates against the schema, and builds the deck. With no key set it stops
with a clear message pointing you back to demo mode or the subscription
prompts — it does not crash and does not produce a half deck.

## File layout

```
prompts/SUBSCRIPTION_PROMPTS.md   START HERE: ChatGPT / Gemini / Kimi Pro 3.1
                                  subscription prompts + JSON-mode fallback
prompts/MASTER_PROMPT.md   master prompt the variants are built from + JSON
                           schema + worked example
prompts/prompt.txt         same prompt as a {placeholder} template (used by
                           the optional developer API mode)
src/lesson_schema.py       LessonPlan dataclasses, validation, timing & slide allocation
src/demo_data.py           the built-in Year 9 photosynthesis lesson (real content)
src/build_pptx.py          python-pptx builder: 16:9, branding, tiers, notes, timing footers
src/generate.py            local CLI: demo mode, JSON-plan building, optional API mode
profiles/default_teacher.json   example saved profile ("Example School")
examples/sample_lesson.json     the demo lesson plan JSON, checked in
tests/test_build.py        builds a deck from the sample JSON and asserts the rules
out/                       generated decks (git-ignored)
```

## Tests

```bash
.venv/bin/python -m pytest tests/ -q
```

The tests build a real deck from `examples/sample_lesson.json` and assert:
slide count matches the request, section minutes sum exactly to the duration
(checked for 30/37/45/50/60 minutes), every selected structure component
appears as a section, speaker notes are populated, and differentiation has
three real tiers.

## Known limits (v1 — read before judging it)

- **Output is a draft a teacher checks, not a finished lesson.**
  AI-generated (and demo) content can contain errors; the pedagogy
  structure is enforced, factual accuracy is the teacher's professional
  check — the same position every serious competitor takes.
- **Diagrams are placeholders in locally built decks, not generated
  images.** Each locally built slide carries a labelled "VISUAL" box with
  a specific visual suggestion from the plan. In subscription chats the
  model may insert its own visuals — check them, especially in science,
  where a wrong AI diagram is worse than a placeholder.
- Demo mode is one lesson (photosynthesis). Other topics come from the
  subscription prompts (Variants A–C), or from JSON mode (Variant D) fed
  to the local builder.
- If you request fewer slides than sections + title, the local builder
  warns and raises the count to sections + 1 so every component still
  appears.
- No accounts, payments, web UI or school admin yet — this is the prompt
  pack, the generation engine and the file format, proven end to end.

## Where this could go

The audit behind this prototype found the standalone market crowded
(Chalkie, Teachmate, Planit and others already sell this at ~£3–£5/month,
and free platform tools exist), so the credible routes are:

1. **SciLab add-on (favoured):** generate the lesson deck from the same
   Cambridge 0893 objectives a teacher ticks for homework in SciLab, using
   the class's misconception data to seed the checks for understanding —
   distribution and curriculum grounding a generic tool cannot copy quickly.
2. **Standalone subscription at £2.99–£4.99/mo:** only if blind teacher
   testing shows the decks are measurably faster to make teachable than
   competitors' or a free-form ChatGPT/Gemini prompt — priced as a school /
   department licence (£30–£49 per teacher per year, annual billing) rather
   than a personal monthly sub, to survive summer churn and payment fees.

Either way the pieces that carry over are the ones built here: the
subscription prompt pack, the lesson schema, the exact-timing allocator,
the saved-profile/branding system, and the editable-native-PowerPoint
builder.
