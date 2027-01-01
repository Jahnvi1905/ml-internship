import matplotlib.pyplot as plt
# =====================================================
# 1) MULTIPLE INTELLIGENCE — WEIGHTED PIE (WITH LEGEND)
# =====================================================
def mi_chart(mi_list):

    if not mi_list:
        mi_list = ["Not Available"]

    weights = [3, 2, 1][:len(mi_list)]

    fig, ax = plt.subplots(figsize=(4, 4))

    wedges, _, _ = ax.pie(
        weights,
        autopct="%1.1f%%",
        startangle=90
    )

    ax.legend(
        wedges,
        mi_list,
        title="Intelligences",
        loc="center left",
        bbox_to_anchor=(1, 0.5)
    )

    ax.set_title("Multiple Intelligence Profile")

    return fig


# =====================================================
# 2) LEARNING STYLE — DONUT WITH LEGEND
# =====================================================
import matplotlib.pyplot as plt
import numpy as np

def learning_style_chart(style_data):

    if not style_data or sum(style_data.values()) == 0:
        style_data = {"Not Available": 1}

    labels = list(style_data.keys())
    values = list(style_data.values())

    fig, ax = plt.subplots(figsize=(6, 6))

    wedges, texts, autotexts = ax.pie(
        values,
        autopct="%1.1f%%",
        startangle=90,
        pctdistance=1.05
    )

    # -------- STRONGER SIDE SPACING -------- #

    positions = []

    for wedge, autotext in zip(wedges, autotexts):
        angle = (wedge.theta2 + wedge.theta1) / 2
        positions.append((angle, autotext))

    positions.sort(key=lambda x: x[0])

    base_radius = 1.20     # 🔥 Increased outward distance
    angle_gap = 10         # 🔥 More sideways shift
    min_angle_diff = 8     # 🔥 More strict closeness check

    previous_angle = None

    for angle, autotext in positions:

        if previous_angle is not None and abs(angle - previous_angle) < min_angle_diff:
            angle += angle_gap

        x = base_radius * np.cos(np.deg2rad(angle))
        y = base_radius * np.sin(np.deg2rad(angle))

        autotext.set_position((x, y))
        autotext.set_fontsize(9)

        previous_angle = angle

    ax.legend(
        wedges,
        labels,
        title="Learning Styles",
        loc="center left",
        bbox_to_anchor=(1, 0.5)
    )

    centre_circle = plt.Circle((0, 0), 0.65, fc="white")
    fig.gca().add_artist(centre_circle)

    ax.set_title("Learning Style Distribution", pad=25)

    return fig
# =====================================================
# ⭐ 3) EMOTIONAL PATTERN — TRUE DYNAMIC BAR GRAPH
# =====================================================
def emotional_pattern_chart(feedback_data, convert_feedback_to_score):

    scores = []
    categories = []

    attendance = feedback_data.get("Attendance", 75)

    for subject, text in feedback_data.items():

        base_score = convert_feedback_to_score(text)

        attendance_impact = (attendance - 50) / 10

        score = base_score + attendance_impact
        score = max(3, min(10, round(score, 1)))

        scores.append(score)
        categories.append(subject)

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.bar(categories, scores)

    ax.set_ylim(0, 10)
    ax.set_ylabel("Behavioral Score ")
    ax.set_title("Emotional & Behavioral Pattern Across Subjects")

    plt.xticks(rotation=30)
    plt.tight_layout()

    return fig


# =====================================================
# 4) CONFIDENCE & MOTIVATION — NO GRAPH
# =====================================================


# =====================================================
# 5) ATTENDANCE — NO GRAPH REQUIRED
# =====================================================
def attendance_chart(attendance):
    return None


# =====================================================
# 6) TEACHER OBSERVATION — BAR SUMMARY
# =====================================================
def teacher_observation_chart(breakdown):

    pos = len(breakdown.get("Positive", []))
    neu = len(breakdown.get("Neutral", []))
    sup = len(breakdown.get("Needs Support", []))

    labels = ["Positive", "Neutral", "Needs Support"]
    values = [pos, neu, sup]

    fig, ax = plt.subplots(figsize=(5, 3))

    bars = ax.bar(labels, values)

    ax.set_title("Teacher Observation Summary")
    ax.set_ylabel("Number of Subjects")

    ax.bar_label(bars)
    ax.grid(axis="y", alpha=0.3)

    plt.tight_layout()

    return fig


# =====================================================
# 7) ACTION PLAN — NO GRAPH
# =====================================================


# =====================================================
# 8) THREE-MONTH PROJECTION — LINE GRAPH
# =====================================================
def three_month_projection_chart(current, m1, m2, m3):

    labels = ["Current", "Month 1", "Month 2", "Month 3"]
    values = [current, m1, m2, m3]

    fig, ax = plt.subplots(figsize=(5, 3))

    ax.plot(labels, values, marker="o")

    ax.set_ylabel("Percentage (%)")
    ax.set_title("3-Month Academic Growth Projection")

    for i, v in enumerate(values):
        ax.text(i, v + 1, f"{round(v, 1)}%", ha="center")

    ax.set_ylim(0, max(values) + 10)

    return fig


# =====================================================
# 9) EXTRA-CURRICULAR — CLEAN PIE WITH LEGEND
# =====================================================
def extracurricular_pie_chart(summary):

    subjects = summary.get("Subjects") or {}

    if len(subjects) == 0:
        avg_score = 50
    else:
        avg_score = sum(subjects.values()) / len(subjects)

    attendance = summary.get("Attendance") or 75
    mi_count = len(summary.get("Top_MI") or [])

    activity_scores = {
        "Sports": attendance,
        "Creativity": avg_score,
        "Leadership": mi_count * 20,
        "Teamwork": (attendance + avg_score) / 2,
        "Discipline": attendance * 0.85,
        "Communication": avg_score * 0.85
    }
    labels = list(activity_scores.keys())
    values = list(activity_scores.values())

    fig, ax = plt.subplots(figsize=(4, 4))

    wedges, _, _ = ax.pie(
        values,
        autopct="%1.1f%%",
        startangle=90
    )

    ax.legend(
        wedges,
        labels,
        title="Activity Areas",
        loc="center left",
        bbox_to_anchor=(1, 0.5)
    )

    ax.set_title("Extra-Curricular Strength Profile")

    return fig


# =====================================================
# 10) FINAL CONCLUSION — NO GRAPH
# =====================================================

def academic_graph_chart(data):

    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(4, 2.5))   # smaller size

    subjects = list(data.keys())
    scores = list(data.values())

    ax.bar(subjects, scores)
    ax.set_ylabel("Marks")
    ax.set_title("Academic Performance")

    plt.xticks(rotation=45)

    return fig