import os
from dotenv import load_dotenv
from openai import OpenAI

from prompts import build_prompt, MASTER_SYSTEM_PROMPT
import visuals

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# =====================================================
# HARD-CODED DEFINITIONS
# =====================================================

LEARNING_STYLE_DEFINITIONS = """
DEFINITION OF LEARNING STYLE TERMS:

Visual — Learns best through pictures, diagrams, charts, reading and written instructions.
Auditory — Learns best through listening, discussion, verbal explanation and storytelling.
Kinesthetic — Learns best through physical activity, hands-on tasks, experiments and movement.
Social — Learns best through group work, interaction and collaborative learning.
"""


# =====================================================
# VISUAL MAP (ATTENDANCE REMOVED)
# =====================================================

VISUAL_MAP = {
    "Multiple Intelligence": visuals.mi_chart,
    "Learning Style": visuals.learning_style_chart,
    "Emotional Pattern": visuals.emotional_pattern_chart,
    "Teacher Observation": visuals.teacher_observation_chart,
    "Three Month Growth Plan": visuals.three_month_projection_chart,
    "Extra-Curricular Recommendation": visuals.extracurricular_pie_chart,
}


# =====================================================
# MAIN GENERATOR FUNCTION
# =====================================================

def generate_section(section_name, summary_data):

    # -------- Build Prompt --------
    user_prompt = build_prompt(section_name, summary_data)

    if not user_prompt:
        return "", None

    # -------- Generate AI Text --------
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": MASTER_SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.3,
        max_tokens=400,
    )

    interpretation = response.choices[0].message.content.strip()

    # -------- Insert Learning Style Definitions --------
    if section_name == "Learning Style":
        interpretation = LEARNING_STYLE_DEFINITIONS + "\n\n" + interpretation

    # -------- Generate Chart --------
    fig = None

    if section_name in VISUAL_MAP:

        chart_func = VISUAL_MAP[section_name]

        if section_name == "Multiple Intelligence":
            fig = chart_func(summary_data.get("Top_MI", []))

        elif section_name == "Learning Style":
            fig = chart_func(summary_data.get("Learning_Style", {}))

        elif section_name == "Emotional Pattern":
            fig = chart_func(
                summary_data.get("Subject_Feedback", {}),
                summary_data.get("convert_feedback_to_score")
            )

        elif section_name == "Teacher Observation":
            fig = chart_func(summary_data.get("Observation_Breakdown", {}))

        elif section_name == "Three Month Growth Plan":
            fig = chart_func(
                summary_data.get("Current", 0),
                summary_data.get("Month1", 0),
                summary_data.get("Month2", 0),
                summary_data.get("Month3", 0),
            )

        elif section_name == "Extra-Curricular Recommendation":
            fig = chart_func(summary_data)

    # =====================================================
    # ✅ ACADEMIC GRAPH (Handled Separately)
    # =====================================================

    if section_name == "Academic Graph":

        academic_scores = summary_data.get("Subjects")

        if not academic_scores:
            return "Missing Data", None

        fig = visuals.academic_graph_chart(academic_scores)

        interpretation = "Academic performance based on available subject scores."

    return interpretation, fig