"""Built-in demo lesson: Year 9 Science -- Photosynthesis.

Real, written lesson content (not placeholder text) so the prototype can be
run and judged with no API key at all. Timings and slide counts are allocated
by lesson_schema, so the same content adapts to other durations / counts.
"""
from __future__ import annotations

from .lesson_schema import LessonPlan, Section, Slide, allocate_timings, distribute_slides

OBJECTIVE = ("Explain how the rate of photosynthesis is affected by light intensity, "
             "and interpret data from a pondweed investigation")
SUCCESS_CRITERIA = [
    "I can state the word equation for photosynthesis",
    "I can describe how light intensity affects the rate of photosynthesis and explain why, using limiting factors",
    "I can interpret pondweed bubble-count data, spot the pattern, and calculate a rate per minute",
]
MISCONCEPTIONS = [
    "Plants get most of their mass / 'food' from the soil through their roots (most biomass comes from CO2 in the air)",
    "Photosynthesis is plants 'breathing' / is the opposite that only happens in daylight while respiration stops (respiration happens all the time)",
    "More light always means proportionally more photosynthesis (the rate levels off when another factor becomes limiting)",
    "Oxygen bubbles from pondweed are 'air' the plant was storing, not a product of photosynthesis",
]

_POOLS: dict[str, list[Slide]] = {
    "starter": [
        Slide("Think back: where does a tree's mass come from?",
              ["An oak gains about 70 kg in 10 years. The soil in its pot would lose less than 1 kg.",
               "Write down: where did the other ~69 kg come from?",
               "Talk to your partner for 1 minute -- be ready to justify your answer."],
              "Diagnostic, no hands up at first: cold-call after pair talk. You are fishing for the 'food from the soil' misconception -- do not correct it yet, park answers on the board to revisit in the plenary.",
              "Photo of a large oak next to a small pot of soil, mass labels shown", "discussion"),
        Slide("Quick check: what do you remember from Year 8?",
              ["Plants make glucose in their leaves -- true or false?",
               "Name one thing a plant needs from the air.",
               "What is the green pigment in leaves called?"],
              "Three fast questions, mini-whiteboards. Note who cannot name chlorophyll or carbon dioxide -- they need the Support scaffold in the differentiated task.",
              "Three question cards on screen, one at a time", "quiz"),
    ],
    "learning_objectives": [
        Slide("Today's learning objective",
              [OBJECTIVE,
               "By the end of the lesson you will have tested the idea yourself with data -- not just copied notes."],
              "Read the objective aloud. Stress the two halves: (1) explain the effect of light intensity, (2) interpret real investigation data. Both halves are assessed in the exit ticket.",
              "Objective in large text; a lamp-and-pondweed diagram on the right", "direct_teaching"),
    ],
    "success_criteria": [
        Slide("Success criteria -- you will be able to...",
              SUCCESS_CRITERIA,
              "These are the exact things the exit ticket checks. Point out that 'describe' is not enough for criterion 2 -- it asks for an explanation using the words 'limiting factor'.",
              "Numbered criteria, tick boxes appear as each is met during the lesson", "direct_teaching"),
    ],
    "new_knowledge": [
        Slide("Photosynthesis: the word equation",
              ["carbon dioxide + water  --(light)-->  glucose + oxygen",
               "Chlorophyll, in chloroplasts, absorbs the light energy for this reaction.",
               "Glucose is used for respiration, stored as starch, or built into cellulose and proteins -- this is where new plant mass comes from."],
              "Link back to the starter: the oak's mass came mainly from carbon dioxide in the air, fixed by this reaction. Say the equation, class repeats it, then hide it and ask a volunteer to reconstruct it.",
              "Labelled leaf cross-section diagram showing chloroplasts; equation in a large box", "direct_teaching"),
        Slide("Light intensity and rate: the pattern",
              ["As light intensity increases, the rate of photosynthesis increases -- at first.",
               "Then the curve levels off: something else (CO2 concentration or temperature) has become the limiting factor.",
               "A limiting factor is the resource in shortest supply, which caps the rate."],
              "Draw the curve live as you talk: rising line, then plateau. Ask 'the lamp gets brighter but the rate stops rising -- why?' before revealing the limiting-factor explanation.",
              "Graph: rate of photosynthesis (y) against light intensity (x), curve rising then plateauing, plateau labelled 'another factor is limiting'", "worked_example"),
        Slide("Measuring the rate with pondweed",
              ["Pondweed (Cabomba/Elodea) releases oxygen bubbles as it photosynthesises.",
               "Count bubbles in one minute = a measure of the rate.",
               "Move the lamp closer and the light intensity increases (intensity falls with the square of distance)."],
              "If you have the apparatus, demo it now; if not, use the data on the next slides. Emphasise fair testing: same pondweed, same water, only the lamp distance changes.",
              "Bench photo/diagram: beaker, pondweed under a funnel, lamp at a measured distance with a ruler", "demonstration"),
    ],
    "scaffolded_explanations": [
        Slide("Worked example: reading the data like a scientist",
              ["At 30 cm the pondweed gave 18 bubbles in 3 minutes. Rate = 18 / 3 = 6 bubbles per minute.",
               "At 10 cm it gave 54 bubbles in 3 minutes. Rate = 54 / 3 = 18 bubbles per minute.",
               "Sentence frame: 'As the lamp moved closer, the rate increased from ___ to ___ bubbles per minute because ___.'"],
              "Think aloud through the first calculation, including the units. Then cover the second answer and have the class do it on whiteboards before you reveal it -- this is the scaffold fading.",
              "Data table (distance vs bubbles in 3 min) beside the worked calculation, steps appearing one at a time", "worked_example"),
        Slide("Why does the rate level off? A scaffolded explanation",
              ["Step 1: Light provides the energy for photosynthesis.",
               "Step 2: More light = more energy = faster reaction -- while light is the limiting factor.",
               "Step 3: Eventually the plant cannot use light any faster; CO2 or temperature is now limiting.",
               "Step 4: So the rate stays level even though light keeps increasing."],
              "Each step appears separately. After step 2, ask the class to predict steps 3-4 in pairs before revealing them. Support tier keeps these steps visible during the task; Stretch tier has them removed.",
              "Four-step staircase graphic, steps revealed one at a time", "worked_example"),
    ],
    "interactive_activities": [
        Slide("Your turn: predict, then test with the data",
              ["In pairs: predict what happens to the bubble rate when the lamp moves from 40 cm to 20 cm.",
               "Use the class data table to check your prediction and calculate both rates.",
               "Write one sentence: was your prediction right, and what evidence tells you?"],
              "Pairs, 6 minutes. Circulate and listen for the 'more light = always more bubbles, in proportion' misconception -- groups who predict a simple doubling at every step need the plateau data pointed out.",
              "Class results table: lamp distance 40/30/20/10 cm with bubble counts; prediction box at the top", "task"),
        Slide("Discussion: the farmer's problem",
              ["A tomato grower can pay for brighter lamps, extra CO2, or heaters for the glasshouse.",
               "Using today's graph, argue in your group: which ONE should she buy first, and why?",
               "Your argument must use the words 'limiting factor'."],
              "Groups of 3-4. This forces application, not recall. Finish with two groups presenting opposite choices and the class voting on which argument used the evidence better.",
              "Photo of a commercial glasshouse; the rate/light graph small in the corner as a prompt", "discussion"),
    ],
    "differentiated_tasks": [
        Slide("Differentiated task: choose your level, aim high",
              ["Complete the task sheet for your tier. If you finish, move UP a tier -- do not stop.",
               "Support tier: use the sentence frames and the word bank.",
               "Stretch tier: no frames -- you must evaluate the investigation as well."],
              "Let students choose but steer: anyone who missed chlorophyll/CO2 in the starter starts on Support; anyone who explained the plateau confidently goes straight to Stretch. All tiers assess the same success criteria.",
              "Three colour-coded tier cards matching the slide's three boxes", "task",
              tiers={
                  "Support": [
                      "Complete the word equation using the word bank (carbon dioxide, water, glucose, oxygen, light, chlorophyll).",
                      "Use the sentence frame to describe the pondweed results: 'As the lamp moved closer, the bubbles per minute went ___ because the light intensity ___.'",
                      "Scaffold: step-by-step help sheet and sentence frames stay in front of you.",
                  ],
                  "Core": [
                      "Calculate the rate (bubbles per minute) for all four lamp distances and plot them on the axes provided.",
                      "Describe the pattern and explain it using the term 'limiting factor'.",
                      "Scaffold: graph axes and one worked example are provided; explanation frames are not.",
                  ],
                  "Stretch": [
                      "Plot the data, then explain the plateau by identifying which factor is limiting at low light and which at high light.",
                      "Evaluate the investigation: name two sources of error in counting bubbles and say how each affects the results.",
                      "No scaffold: plan how you would test whether CO2, not temperature, is the limiting factor at high light.",
                  ],
              }),
        Slide("Self-check against the success criteria",
              ["Swap sheets with a partner and mark against the criteria on slide 5 -- tick each criterion you can evidence.",
               "Write one sentence: the criterion you are least sure of, and why.",
               "That sentence is what you revise first tonight -- or ask about at the start of next lesson."],
              "Peer marking, 3 minutes. Insist the 'least sure' sentence is specific ('I can calculate a rate but I muddle why the rate levels off') -- vague answers get sent back. Collect these in with the sheets if time allows.",
              "Success criteria list repeated small, with empty tick boxes beside each", "task"),
    ],
    "checks_for_understanding": [
        Slide("Check for understanding: hinge question",
              ["The lamp is moved even closer, but the bubble rate stays exactly the same. The best explanation is:",
               "A -- The pondweed has stopped respiring",
               "B -- Something else, like CO2, is now the limiting factor",
               "C -- The pondweed has run out of chlorophyll",
               "D -- The oxygen bubbles are dissolving before they can be counted"],
              "Hinge question: everyone answers A/B/C/D on whiteboards at once. Correct is B. If under ~80% are correct, re-teach the plateau using the staircase slide before moving on -- do not proceed on a shaky hinge. A reveals the respiration misconception; C reveals equation confusion.",
              "Four answer options in a 2x2 grid, revealed together", "quiz"),
    ],
    "plenary_exit_ticket": [
        Slide("Exit ticket: show the success criteria are met",
              ["1. Write the word equation for photosynthesis. (Criteria 1)",
               "2. A student says 'doubling the light will always double the rate.' Explain why they are wrong. (Criteria 2)",
               "3. Pondweed at 20 cm gave 36 bubbles in 3 minutes. Calculate the rate per minute. (Criteria 3)",
               "Tickets in before you leave -- this decides how we start next lesson."],
              "Silent, individual, last 4 minutes. Answers: (1) CO2 + water -> glucose + oxygen (light/chlorophyll). (2) Rate levels off when another factor (CO2/temperature) becomes limiting. (3) 12 bubbles per minute. Sort tickets into three piles tonight: secure / partial / misconception -- reteach group gets the staircase scaffold first next lesson.",
              "Numbered ticket graphic; a post-box / tray photo for collection", "quiz"),
        Slide("Back to the oak tree",
              ["So -- where did the oak's 70 kg come from?",
               "Mostly from the air: carbon dioxide, fixed by photosynthesis into glucose and then into wood.",
               "If you said 'the soil' at the start and 'the air' now, that change IS today's learning."],
              "Close the loop on the starter diagnostic. Cold-call one student who changed their answer and ask them to explain what changed their mind -- peer explanation lands better than yours here.",
              "Same oak photo as the starter, now with the photosynthesis equation beneath it", "discussion"),
    ],
}


def build_demo_plan(objective: str | None = None, year_group: str = "Year 9",
                    duration: int = 50, total_slides: int = 15,
                    section_types: list[str] | None = None) -> LessonPlan:
    types = section_types or list(_POOLS.keys())
    minutes = allocate_timings(types, duration)
    counts = distribute_slides(types, total_slides, minutes)
    sections: list[Section] = []
    for t in types:
        pool = _POOLS[t]
        n = counts.get(t, 0)
        # If a section needs more slides than the pool holds, reuse the pool
        # cyclically -- content repeats in the prototype demo only; LLM mode
        # generates the full count. (Pools hold 1-3 slides by design.)
        slides = [pool[i % len(pool)] for i in range(n)] if n else [pool[0]]
        if n == 0:
            slides = []
        sections.append(Section(type=t,
                                title={"starter": "Starter / Diagnostic Activity"}.get(t, _title(t)),
                                minutes=minutes[t], slides=slides))
    return LessonPlan(
        title="Photosynthesis and Limiting Factors",
        objective=objective or OBJECTIVE,
        year_group=year_group,
        subject="Science",
        duration_minutes=duration,
        requested_slides=total_slides,
        success_criteria=SUCCESS_CRITERIA,
        misconceptions=MISCONCEPTIONS,
        sections=sections,
    )


def _title(section_type: str) -> str:
    from .lesson_schema import SECTION_TYPES
    return SECTION_TYPES[section_type][0]
