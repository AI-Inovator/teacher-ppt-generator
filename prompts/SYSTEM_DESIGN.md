# SciLab design system v2

Design for a projected classroom, not a corporate template. Every element is editable, including headings, labels, diagrams, chart data, and notes. Use 16:9 (13.333 × 7.5 in). Do not add decorative photos or rasterized illustrations; instructional diagrams are native shapes.

## Tokens and hierarchy
- Background #09121E, surface #101F30, single warm accent #E8A33D, secondary deep blue #1F4E79, text #F5F2EB, muted #B4C3CF. Profile overrides these tokens.
- Georgia display headings (38 pt typical; 32 pt long; title 45–56 pt), Calibri body (usually 22–25 pt, 17–19 pt in denser diagrams/cards). Keep titles short. Dark backgrounds and strong contrast. Small uppercase section label and slide number, thin amber header rule, subtle school / section / duration and elapsed time footer.
- Margins roughly 0.7 in. Keep content between the header rule and footer. Leave negative space and align peers. No gradients, busy clip art, emojis, screenshots of text, or unneeded embellishment.
- Style `scilab_compact` trims text sizes two points (minimum 12) in the local renderer; `scilab` is default. Font installation depends on the viewing computer.

## Layout vocabulary
| Type | Treatment |
|---|---|
| title | Full dark canvas, oversized serif title and subtitle, amber rule, abstract editable aperture motif |
| divider | Large serif transition and vertical amber rule; only where a genuine transition aids the lesson |
| content | Lead sentence and generously spaced numbered rows |
| criteria | Each measurable I can statement with a blue SC label |
| diagram | 2–4 connected native shape panels, amber accents, labelled steps, takeaway |
| chart | Native editable line/column chart on light chart surface, named axes/units, concise source label, prompt panel to right |
| activity | Clear instruction, ordered steps, blue deliverable strip |
| tiers | Three aligned Support/Core/Stretch cards, shared goal, distinct scaffold labels |
| hinge | Four equally styled A–D options; answer, misconception mapping and response guidance only in notes |
| exit | Distinct amber vertical rail and SC-labelled questions for independent assessment; answers only in notes |

The local renderer implements these layouts deterministically. Use the short-content constraints in the plan contract; edit text or split a crowded slide instead of shrinking beyond readability. Native charts include the underlying workbook and a source note. Prefer equally spaced categories for ordered numeric line graphs, or a column chart for discrete categories. Never imply invented data are measured results.

Notes: delivery cues, anticipated responses, marking guidance and source/verification caveats belong in native speaker notes, not on answer-bearing student slides.
