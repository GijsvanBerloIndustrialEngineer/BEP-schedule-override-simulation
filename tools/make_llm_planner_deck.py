"""Build docs/LLM_planner_learning_model.pptx: the presentation on the LLM planner's learning model
(test 1 and test 2). Numbers come from docs/test_llm_planner and docs/test_llm_planner_v2.

    python tools/make_llm_planner_deck.py
"""
from pathlib import Path

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

OUT = Path(__file__).resolve().parents[1] / "docs" / "LLM_planner_learning_model.pptx"
FONT = "Calibri"
INK, SOFT, WHITE = RGBColor(0x16, 0x23, 0x2B), RGBColor(0x4A, 0x55, 0x60), RGBColor(0xFF, 0xFF, 0xFF)
ALT, CARD_ALT = RGBColor(0xF1, 0xF3, 0xF4), RGBColor(0xFF, 0xFF, 0xFF)
TEAL, ORANGE, RED, GREY = (RGBColor(0x1F, 0x7A, 0x80), RGBColor(0xB8, 0x6E, 0x0A),
                           RGBColor(0xB2, 0x3A, 0x30), RGBColor(0x8C, 0x97, 0x9E))
DARK_TXT, DARK_SOFT, DARK_EYE = RGBColor(0xE9, 0xEE, 0xF0), RGBColor(0xBF, 0xD3, 0xD6), RGBColor(0x7C, 0xC4, 0xC9)
W, H, M = 13.333, 7.5, 0.6

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(W), Inches(H)
BLANK = prs.slide_layouts[6]


def bg(slide, color):
    f = slide.background.fill
    f.solid()
    f.fore_color.rgb = color


def text(slide, x, y, w, h, runs, size=16, color=INK, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
         name=None, spacing=None):
    """runs: str, or list of paragraphs; a paragraph is str or list of (text, bold, color)."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, side, 0)
    paras = runs if isinstance(runs, list) else [runs]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        if spacing:
            para.space_after = Pt(spacing)
        for t, b, c in ([(p, bold, color)] if isinstance(p, str) else p):
            r = para.add_run()
            r.text = t
            r.font.name, r.font.size, r.font.bold = FONT, Pt(size), b
            r.font.color.rgb = c
    return tb


def box(slide, x, y, w, h, fill, name=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    s.line.fill.background()
    s.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = 0.06
    if name:
        s.name = name
    return s


def header(slide, eyebrow, title, dark=False):
    text(slide, M, 0.45, W - 2 * M, 0.35, eyebrow.upper(), 13, DARK_EYE if dark else TEAL, True, name="Eyebrow")
    text(slide, M, 0.85, W - 2 * M, 1.2, title, 32, WHITE if dark else INK, True, name="Title")


def footer(slide, note, dark=False):
    text(slide, M, H - 0.85, W - 2 * M, 0.5, note, 12, DARK_SOFT if dark else SOFT, name="Footnote")


def page(slide, n, dark=False):
    text(slide, W - M - 0.6, H - 0.45, 0.6, 0.3, str(n), 11, DARK_SOFT if dark else GREY, align=PP_ALIGN.RIGHT,
         name="Page number")


def cards(slide, items, y=2.35, h=3.6, fill=WHITE):
    """items: (big, big_color, head, body) or (tag, None, head, body)."""
    gap = 0.35
    w = (W - 2 * M - gap * (len(items) - 1)) / len(items)
    for i, (big, col, head, body) in enumerate(items):
        x = M + i * (w + gap)
        box(slide, x, y, w, h, fill, name=f"Card {i + 1}")
        yy = y + 0.35
        if col is not None:
            text(slide, x + 0.35, yy, w - 0.7, 0.95, big, 44, col, True)
            yy += 1.05
        else:
            text(slide, x + 0.35, yy, w - 0.7, 0.35, big, 13, TEAL, True)
            yy += 0.45
        text(slide, x + 0.35, yy, w - 0.7, 0.8, head, 20, INK, True)
        text(slide, x + 0.35, yy + 0.8, w - 0.7, h - (yy - y) - 1.0, body, 15, SOFT)


def table(slide, rows, x, y, w, col_w, size=15, row_h=0.55):
    shp = slide.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(row_h * len(rows)))
    tbl = shp.table
    for j, cw in enumerate(col_w):
        tbl.columns[j].width = Inches(cw)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = tbl.cell(i, j)
            c.fill.solid()
            c.fill.fore_color.rgb = INK if i == 0 else (WHITE if i % 2 else ALT)
            c.margin_left = c.margin_right = Inches(0.15)
            tf = c.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            r = p.add_run()
            r.text = val
            r.font.name, r.font.size, r.font.bold = FONT, Pt(size), i == 0
            r.font.color.rgb = WHITE if i == 0 else INK
    return shp


def new(dark=False, alt=False):
    s = prs.slides.add_slide(BLANK)
    bg(s, INK if dark else (ALT if alt else WHITE))
    return s


# 1 cover
s = new(dark=True)
text(s, M, 1.7, 11, 0.4, "BEP · PLAN VS. EXECUTION SIMULATION", 14, DARK_EYE, True)
text(s, M, 2.25, 11.5, 2.2, "Does the LLM planner learn from the executed calendar?", 48, WHITE, True, name="Title")
text(s, M, 4.45, 10.5, 0.9, "A test of the learning model: an LLM that plans health tasks and gets feedback on "
                           "what was actually carried out.", 20, DARK_SOFT)
text(s, M, 5.75, 10, 0.4, "Gijs van Berlo · TU Eindhoven · December 2026", 14, DARK_SOFT)
s.notes_slide.notes_text_frame.text = ("Question of this talk: the LLM planner gets feedback from the executed calendar. "
                                       "Does that make its plans better over the weeks? Short answer: a little, once, "
                                       "but there is no learning curve.")

# 2 loop
s = new()
header(s, "Set-up", "Every week the planner plans, the simulation executes, and the result feeds back")
steps = [("1 · PLAN", "LLM places the week’s health tasks",
          "Sees free windows, observed context and the task list. One fresh Claude instance per week."),
         ("2 · EXECUTE", "Simulation v2 runs the calendar",
          "Context, persona (Big Five) and replanning decide: done, postponed, replaced or skipped."),
         ("3 · FEEDBACK", "Outcomes go into next week’s prompt",
          "Per task what happened, completion rates per factor, and the planner’s own lessons.")]
cw, gap = 3.55, 0.75
for i, (tag, head, body) in enumerate(steps):
    x = M + i * (cw + gap)
    box(s, x, 2.4, cw, 3.1, ALT, name=f"Step {i + 1}")
    text(s, x + 0.3, 2.7, cw - 0.6, 0.35, tag, 13, TEAL, True)
    text(s, x + 0.3, 3.1, cw - 0.6, 0.85, head, 20, INK, True)
    text(s, x + 0.3, 3.95, cw - 0.6, 1.4, body, 15, SOFT)
    if i < 2:
        a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + cw + 0.17), Inches(3.75), Inches(0.42), Inches(0.4))
        a.fill.solid(); a.fill.fore_color.rgb = GREY; a.line.fill.background(); a.name = f"Arrow {i + 1}"
footer(s, "3 persons (one per persona) · 8 weeks · same tasks as the human coach in CalendarBench · "
          "evaluated over 20 seeds with common random numbers")
page(s, 2)
s.notes_slide.notes_text_frame.text = ("The loop. The LLM places the tasks, simulation version 2 executes them, and the "
                                       "outcome goes back into next week's prompt. Only the feedback variants get step 3.")

# 3 variants
s = new(alt=True)
header(s, "Set-up", "Test 1 compares three planners on the same tasks")
table(s, [["Planner", "Prompt", "Role in the test"],
          ["Human coach", "– (CalendarBench schedule)", "Reference"],
          ["LLM, no feedback", "Profile, free windows, observed context, tasks", "Baseline for learning"],
          ["LLM, with feedback", "The same, plus last week’s outcomes, a memory of completion rates and its own lessons",
           "Should improve over the weeks"]], M, 2.3, W - 2 * M, [3.0, 5.8, 3.33], 16, 0.7)
footer(s, "Week 1 is the same plan for both LLM variants. Feedback in test 1 comes from one simulated execution (seed 42).")
page(s, 3)
s.notes_slide.notes_text_frame.text = ("Three planners. The two LLM variants have the same prompt; the learning variant "
                                       "has a feedback block from week 2 on, from a single simulation run.")

# 4 results test 1
s = new()
header(s, "Test 1 · Results", "The LLM beats the coach; feedback adds little on top")
cards(s, [("+4.4 pp", TEAL, "LLM vs. human coach",
           "Health completion, no feedback. 95% CI +3.4 to +5.4; better in 20 of 20 replications."),
          ("+1.2 pp", ORANGE, "Feedback vs. no feedback",
           "All weeks, mean of 3 persons. 95% CI +0.0 to +2.3. Weeks 2–8 only: +1.1 pp, CI −0.1 to +2.3."),
          ("−2.1 pp", GREY, "Own activities",
           "LLM plans push the person’s own calendar completion down (CI −2.6 to −1.6).")], fill=ALT)
footer(s, "Completion = share of health tasks fully carried out, incl. after postponement. 20 replications, seeds 42–61.")
page(s, 4)
s.notes_slide.notes_text_frame.text = ("The LLM planner clearly beats the human coach. The learning variant adds about "
                                       "one point; for weeks 2 to 8 the interval includes zero.")

# 5 learning curve test 1 (native chart)
s = new(alt=True)
header(s, "Test 1 · Learning curve", "The gain does not grow over the weeks")
cd = CategoryChartData()
cd.categories = [f"Week {w}" for w in range(1, 9)]
vals = [2.2, -2.2, 2.2, 2.7, 1.4, -0.6, 1.6, 2.1]
cd.add_series("With feedback minus without (pp)", vals)
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(M), Inches(2.2), Inches(7.6), Inches(4.3), cd)
gf.name = "Weekly gain chart"
ch = gf.chart
ch.has_legend = False
ch.has_title = True
ch.chart_title.text_frame.text = "Feedback minus no feedback, mean of 3 persons (pp)"
tr = ch.chart_title.text_frame.paragraphs[0].runs[0]
tr.font.size, tr.font.name, tr.font.bold, tr.font.color.rgb = Pt(13), FONT, False, SOFT
plot = ch.plots[0]
plot.gap_width = 60
plot.has_data_labels = True
dl = plot.data_labels
dl.number_format, dl.number_format_is_linked = '+0.0;−0.0;0.0', False
dl.position = XL_LABEL_POSITION.OUTSIDE_END
dl.font.size, dl.font.name, dl.font.color.rgb = Pt(12), FONT, INK
ser = plot.series[0]
ser.invert_if_negative = False
for i, v in enumerate(vals):
    pt = ser.points[i]
    pt.format.fill.solid()
    pt.format.fill.fore_color.rgb = GREY if i == 0 else (ORANGE if v < 0 else TEAL)
    # label as text, so it reads "+2.2" whatever the viewer's decimal separator
    lbl = pt.data_label
    lbl.position = XL_LABEL_POSITION.OUTSIDE_END
    lbl.text_frame.text = f"{v:+.1f}".replace("-", "−")
    r = lbl.text_frame.paragraphs[0].runs[0]
    r.font.size, r.font.name, r.font.color.rgb = Pt(12), FONT, INK
# PowerPoint inverts a negative bar's fill unless each data point says invertIfNegative="0"
from lxml import etree  # noqa: E402
CNS = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
for dpt in ch._chartSpace.iter(CNS + "dPt"):
    if dpt.find(CNS + "invertIfNegative") is None:
        inv = etree.Element(CNS + "invertIfNegative")
        inv.set("val", "0")
        dpt.find(CNS + "idx").addnext(inv)
va = ch.value_axis
va.maximum_scale, va.minimum_scale = 4, -4
va.has_major_gridlines = True
va.major_gridlines.format.line.color.rgb = RGBColor(0xD9, 0xDE, 0xE1)
va.tick_labels.font.size, va.tick_labels.font.name, va.tick_labels.font.color.rgb = Pt(11), FONT, SOFT
va.format.line.fill.background()
ca = ch.category_axis
ca.tick_labels.font.size, ca.tick_labels.font.name, ca.tick_labels.font.color.rgb = Pt(11), FONT, SOFT
ca.format.line.color.rgb = GREY
from pptx.enum.chart import XL_TICK_LABEL_POSITION  # noqa: E402
ca.tick_label_position = XL_TICK_LABEL_POSITION.LOW
text(s, 8.75, 2.5, 4.0, 0.9, "+0.2", 44, ORANGE, True)
text(s, 8.75, 3.4, 4.0, 1.1, "pp per week: slope over weeks 2–8. 95% CI −0.2 to +0.7, so no learning curve.", 15, SOFT)
text(s, 8.75, 4.55, 4.0, 0.9, "+2.2", 44, GREY, True)
text(s, 8.75, 5.45, 4.0, 1.1, [[("pp in week 1, where both variants use the ", False, SOFT), ("same plan", True, INK),
                                (". That is the size of the noise.", False, SOFT)]], 15)
page(s, 5)
s.notes_slide.notes_text_frame.text = ("If the planner learned, the bars would grow from left to right. They don't. "
                                       "Week 1 already differs by 2.2 points with identical plans: that is the noise.")

# 6 why
s = new()
header(s, "Test 1 · Diagnosis", "Three reasons the planner had little to learn from")
cards(s, [("NOISY FEEDBACK", None, "One execution per week",
           "Feedback came from a single simulated run. With ~85% completion only 2–3 tasks fail a week, so the "
           "planner mostly saw chance, and over-reacted to it in week 2."),
          ("WEAK SIGNAL", None, "Slots barely differ",
           "Over 20 executions a task is done 16–20 times wherever it sits; per time of day 84–95%. "
           "A better slot gains little."),
          ("UNMEASURED SPREAD", None, "One LLM plan per week",
           "A second LLM run gives another plan. That spread is not in the confidence intervals, so they are too narrow.")],
      fill=ALT)
page(s, 6)
s.notes_slide.notes_text_frame.text = ("Noisy feedback from one run, a simulation that hardly separates good and bad "
                                       "slots, and no measure of the spread between LLM plans.")

# 7 test 2 design
s = new(alt=True)
header(s, "Test 2 · Design", "Test 2 fixes each weakness")
cards(s, [("20×", TEAL, "Feedback over 20 executions",
           "Each plan is simulated 20 times (seeds 500–519, apart from the evaluation seeds). "
           "The planner sees “done in 17 of 20”."),
          ("0", TEAL, "Placebo control",
           "Same feedback block, outcomes shuffled over the tasks. Same prompt length, no information about what works."),
          ("3×", TEAL, "Three LLM runs per week",
           "Independent runs for every variant. Intervals from a bootstrap over runs and seeds, plus a slope test "
           "on the weekly gain.")])
footer(s, "3 persons × 7 weeks × 3 variants × 3 runs = 189 plans (168 new). Folder names are blinded, so the LLM "
          "cannot see which variant it is.")
page(s, 7)
s.notes_slide.notes_text_frame.text = ("Feedback over 20 executions, a placebo with shuffled outcomes, and three "
                                       "independent LLM runs per week.")

# 8 readout
s = new()
header(s, "Test 2 · How to read the outcome", "Any outcome gives a clear answer")
table(s, [["If we see…", "…then"],
          ["Feedback beats placebo, and the gain grows per week", "The planner learns from the executed calendar"],
          ["Feedback ≈ placebo, both above no feedback", "The gain comes from the longer prompt, not from learning"],
          ["No variant beats no feedback", "In this simulation there is too little to learn: slots differ too little"]],
      M, 2.3, W - 2 * M, [5.6, 6.53], 16, 0.7)
footer(s, "Key tests: feedback − placebo, and the slope of feedback − no feedback over weeks 2–8, both with 95% CI "
          "over runs and seeds.")
page(s, 8)
s.notes_slide.notes_text_frame.text = "The key comparison is feedback against placebo, and the slope of the weekly gain."

# 9 results test 2
s = new(alt=True)
header(s, "Test 2 · Results", "Feedback helps a little, once; the planner does not keep improving")
cards(s, [("−0.3 pp", GREY, "Placebo vs. no feedback",
           "A longer prompt alone does nothing. 95% CI −1.3 to +0.6; held-out seeds 0.0."),
          ("+1.2 pp", TEAL, "Feedback vs. placebo",
           "The feedback carries some real information. CI +0.4 to +2.0; held-out +0.7 (CI touches 0)."),
          ("+0.1", ORANGE, "pp per week: slope",
           "No learning curve: the gain appears in week 3 and stays level. CI −0.3 to +0.5.")])
footer(s, "Gain comes from one person: diligent +2.7 pp (held-out +1.7); student −0.3, caregiver +0.2. Completion "
          "weeks 2–8, mean of 3 persons, 3 LLM runs per variant, CI over runs and seeds.")
page(s, 9)
s.notes_slide.notes_text_frame.text = ("Placebo equals no feedback. Real feedback beats placebo by 1.2 points, mainly "
                                       "for the diligent person, as a one-off step around week 3, not a curve.")

# 10 takeaways
s = new(dark=True)
header(s, "Takeaways", "What this means for the report", dark=True)
pts = ["An LLM planner already plans health tasks better than the human-coach schedule (+4.8 pp in test 2), at a "
       "small cost to the person’s own activities.",
       "Test 1 does not show learning: no learning curve, and the gain is the size of the noise.",
       "Test 2: the planner uses feedback a little (+1 pp over placebo, mainly one persona), but does not learn over "
       "the weeks. Better timing has little room in this simulation.",
       "Limitation in all cases: the planner learns the simulator, not a real person."]
text(s, M, 2.3, 11.6, 4.5, [[(f"{i + 1}.  ", True, DARK_EYE), (p, False, DARK_TXT)] for i, p in enumerate(pts)],
     19, spacing=14)
page(s, 10, dark=True)
s.notes_slide.notes_text_frame.text = ("The first point is solid. Test 1 does not show learning. Test 2: some use of "
                                       "feedback, no learning curve. And the planner learns the simulator, not a person.")

prs.core_properties.title = "Does the LLM planner learn from the executed calendar?"
prs.core_properties.author = "Gijs van Berlo"
prs.save(OUT)
print(OUT)
