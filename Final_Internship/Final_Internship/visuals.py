def generate_mi_radar(data):

    import matplotlib.pyplot as plt
    import numpy as np

    mi_types = [
        "Logical",
        "Linguistic",
        "Interpersonal",
        "Intrapersonal",
        "Naturalistic",
        "Spatial",
        "Kinesthetic",
        "Musical"
    ]

    top1 = data.get("Top 1 MI")
    top2 = data.get("Top 2 MI")
    top3 = data.get("Top 3 MI")

    mi_scores = {}

    for mi in mi_types:

        if mi == top1:
            mi_scores[mi] = 5

        elif mi == top2:
            mi_scores[mi] = 4

        elif mi == top3:
            mi_scores[mi] = 3

        else:
            mi_scores[mi] = 1


    labels = list(mi_scores.keys())
    values = list(mi_scores.values())

    values += values[:1]

    angles = np.linspace(0, 2*np.pi, len(labels), endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(4,4), subplot_kw={'polar': True})

    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)

    ax.plot(angles, values, linewidth=2, color="#2563eb")
    ax.fill(angles, values, alpha=0.25, color="#60a5fa")

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels, fontsize=8)

    ax.set_ylim(0,5)
    ax.set_yticks([0,1,2,3,4,5])

    ax.set_title("Multiple Intelligence Profile",pad=20)

    plt.tight_layout()

    return fig

def cognitive_chart(data):

    import matplotlib.pyplot as plt
    import pandas as pd
    import re

    def val(x):
        if pd.isna(x):
            return 1
        try:
            v = int(re.findall(r'\d+', str(x))[0])
            return max(1, min(v,2))
        except:
            return 1

    labels = [
        "Pattern recognition",
        "Abstract reasoning",
        "Analytical persistence",
        "Depth of questioning"
    ]

    values = [
        val(data.get("Pattern recognition")),
        val(data.get("Abstract reasoning ability")),
        val(data.get("Analytical persistence")),
        val(data.get("Depth of questioning"))
    ]

    colors = ["#ff4b4b","#ffa600","#00cc96","#636efa"]

    fig, ax = plt.subplots(figsize=(4,3))

    ax.bar(labels, values, color=colors)

    ax.set_title("Cognitive Strength Profile", fontsize=12)

    ax.set_ylabel("Observation Level")

    ax.set_ylim(0,2)

    ax.set_yticks([0,1,2])
    ax.set_yticklabels([
        "0 - Not Observed",
        "1 - Mildly Observed",
        "2 - Strongly Observed"
    ],fontsize= 7)

    ax.tick_params(axis='x', color = "black")
    ax.tick_params(axis='y', color = "black")

    plt.xticks(rotation=30, ha="right",fontsize = 8)

    plt.subplots_adjust(left=0.40, bottom=0.30)

    return fig


def future_skills_chart(data):

    import matplotlib.pyplot as plt
    import re

    def val(x):
        if x is None:
            return 1
        try:
            v = int(re.findall(r'\d+', str(x))[0])
            return max(1, min(v,3))
        except:
            return 1

    # -----------------------
    # FUTURE SKILL SIGNALS
    # -----------------------

    creativity = (
        val(data.get("Original idea generation")) +
        val(data.get("Pattern recognition")) +
        val(data.get("Thematic interpretation depth"))
    )

    collaboration = (
        val(data.get("Peer influence capacity")) +
        val(data.get("Group_Role_")) +
        val(data.get("Verbal articulation"))
    )

    analytical = (
        val(data.get("Analytical persistence")) +
        val(data.get("Mathematical reasoning strength")) +
        val(data.get("Abstract reasoning ability"))
    )

    leadership = (
        val(data.get("Persuasion ability")) +
        val(data.get("Decision-making confidence")) +
        val(data.get("Peer influence capacity"))
    )

    adaptability = (
        val(data.get("Emotional regulation")) +
        val(data.get("Emotional recovery after setbacks")) +
        val(data.get("Response_to_Correction_"))
    )

    labels = [
        "Creativity",
        "Collaboration",
        "Analytical",
        "Leadership",
        "Adaptability"
    ]

    values = [
        creativity,
        collaboration,
        analytical,
        leadership,
        adaptability
    ]

    colors = [
        "#f97316",
        "#fb923c",
        "#fdba74",
        "#facc15",
        "#fbbf24"
    ]

    fig, ax = plt.subplots(figsize=(4,3))

    wedges, texts, autotexts = ax.pie(
        values,
        labels=labels,
        colors=colors,
        autopct='%1.0f%%',
        startangle=90,
        pctdistance=0.75,
        labeldistance=1.1,
        wedgeprops=dict(width=0.45, edgecolor='white')
    )

    for autotext in autotexts:
        autotext.set_fontsize(8)

    for text in texts:
        text.set_fontsize(8)

    ax.text(
        0,0,
        "Future\nSkills",
        ha='center',
        va='center',
        fontsize=10,
        weight='bold'
    )

    ax.set_title("Future Skills Profile", fontsize=11)

    plt.tight_layout()

    return fig
def learning_energy_chart(data):

    import matplotlib.pyplot as plt
    import pandas as pd
    import re

    def val(x):
        if pd.isna(x):
            return 1
        try:
            v = int(re.findall(r'\d+', str(x))[0])
            return max(1, min(v,2))
        except:
            return 1

    labels = [
        "Persistence",
        "Task Initiation",
        "Collaboration",
        "Focus"
    ]

    values = [
        val(data.get("Academic discipline")),
        val(data.get("Study organization")),
        val(data.get("Peer influence capacity")),
        val(data.get("Independent deep focus preference"))
    ]

    colors = ["#ff6b6b","#4dabf7","#51cf66","#ffd43b"]

    fig, ax = plt.subplots(figsize=(4,3))

    ax.bar(labels, values, color=colors)

    ax.set_title("Learning Energy Profile", fontsize=12)

    ax.set_ylabel("Observation Level")

    ax.set_ylim(0,2)

    ax.set_yticks([0,1,2])
    ax.set_yticklabels([
        "0 - Not Observed",
        "1 - Mildly Observed",
        "2 - Strongly Observed"
    ],fontsize = 7)

    ax.tick_params(axis='x', labelsize=7)
    ax.tick_params(axis='y', labelsize=7)
    plt.xticks(rotation=30, ha="right")

    plt.subplots_adjust(left=0.40, bottom=0.30)

    return fig

import matplotlib.pyplot as plt
import numpy as np
import re


import matplotlib.pyplot as plt
import numpy as np
import re


# -------------------------
# CLEAN MARK FUNCTION
# -------------------------
def clean_mark(val):

    if val is None:
        return np.nan

    val = str(val)

    # remove symbols like % *
    val = val.replace("%", "").replace("*", "")

    num = re.findall(r'\d+', val)

    if num:
        return float(num[0])

    return np.nan

# -------------------------
# ACADEMIC PERFORMANCE GRAPH
# -------------------------
# def academic_report_chart(data, df, grade):

#     # subjects per grade
#     if grade in ["grade1", "grade2"]:
#         subjects = ["Computer","English","EVS","Hindi","Math"]

#     elif grade == "grade3":
#         subjects = ["Computer","English","EVS","Hindi","Math","Gujarati"]

#     elif grade == "grade4":
#         subjects = ["Computer","English","EVS","Hindi","Math","SST"]


#     student_marks = []
#     class_avg = []
#     high_score = []


#     for subject in subjects:

#         term1_col = f"Term 1 {subject}"
#         term2_col = f"Term 2 {subject}"

#         # -------------------------
#         # STUDENT MARKS
#         # -------------------------
#         term1 = clean_mark(data.get(term1_col))
#         term2 = clean_mark(data.get(term2_col))

#         # Student Marks = (Term1 + Term2) / 2
#         student_avg = (term1 + term2) / 2

#         student_marks.append(student_avg)


#         # -------------------------
#         # CLASS MARKS
#         # -------------------------
#         subject_marks = []

#         for _, row in df.iterrows():

#             t1 = clean_mark(row.get(term1_col))
#             t2 = clean_mark(row.get(term2_col))

#             avg = (t1 + t2) / 2

#             if not np.isnan(avg):
#                 subject_marks.append(avg)


#         # DEBUG PRINT (optional)
#         print(subject, subject_marks)

#         class_avg.append(np.mean(subject_marks))
#         high_score.append(np.max(subject_marks))


#     # -------------------------
#     # GRAPH
#     # -------------------------
#     x = np.arange(len(subjects))
#     width = 0.25

#     fig, ax = plt.subplots(figsize=(8,4))

#     ax.bar(x - width, student_marks, width,
#            label="Student Marks", color="#C2410C")

#     ax.bar(x, class_avg, width,
#            label="Class Average", color="#F97316")

#     ax.bar(x + width, high_score, width,
#            label="High Score", color="#FED7AA")

#     ax.set_ylabel("Marks")
#     ax.set_ylim(0,100)

#     ax.set_xticks(x)
#     ax.set_xticklabels(subjects)

#     ax.set_title("Academic Performance")

#     ax.legend()

#     plt.xticks(rotation=20)

#     return fig


# import matplotlib.pyplot as plt
# import numpy as np

# def term_comparison_chart(data, df, grade):

#     if "Gujarati" in data:
#         subjects = ["Computer","English","EVS","Hindi","Math","Gujarati"]

#     elif "SST" in data:
#         subjects = ["Computer","English","EVS","Hindi","Math","SST"]

#     else:
#         subjects = ["Computer","English","EVS","Hindi","Math"]

#     term1 = []
#     term2 = []

#     for subject in subjects:

#         print(data)
#         t1 = data.get(f"Term 1 {subject}", 0)
#         t2 = data.get(f"Term 2 {subject}", 0)

#         try:
#             t1 = float(t1)
#         except:
#             t1 = 0

#         try:
#             t2 = float(t2)
#         except:
#             t2 = 0

#         term1.append(t1)
#         term2.append(t2)

#     x = np.arange(len(subjects))
#     width = 0.35

#     fig, ax = plt.subplots(figsize=(10,5))

#     ax.bar(x - width/2, term1, width, label="Term 1")
#     ax.bar(x + width/2, term2, width, label="Term 2")

#     ax.set_ylabel("Marks")
#     ax.set_title("Term 1 vs Term 2 Academic Performance")
#     ax.set_xticks(x)
#     ax.set_xticklabels(subjects)

#     ax.legend()

#     plt.tight_layout()

#     return fig
import matplotlib.pyplot as plt
import numpy as np
import re


# -----------------------------
# Clean Marks Function
# -----------------------------
def clean_mark(value):

    if value is None:
        return np.nan

    # if already decimal like 0.56
    if isinstance(value,(int,float)):

        if value <= 1:
            return value * 100
        return value

    value = str(value)

    # extract number from strings like 56% or 37%(F)
    match = re.search(r"\d+", value)

    if match:
        return float(match.group())

    return np.nan


# -----------------------------
# Academic Report Chart
# -----------------------------
def academic_report_chart(data, df, grade):

    # subjects per grade
    if grade in ["7","8"]:
        subjects = [
            "Computer",
            "English",
            "Hindi",
            "Math",
            "Science",
            "SST",
            "Gujarati/French"
        ]

    elif grade == "9":
        subjects = [
            "English",
            "Hindi",
            "Math",
            "Science",
            "SST"
        ]


    student_marks = []
    class_avg = []
    high_score = []


    for subject in subjects:

        term1_col = f"Term 1 {subject}"
        term2_col = f"Term 2 {subject}"


        # -------------------------
        # STUDENT MARKS
        # -------------------------
        term1 = clean_mark(data.get(term1_col))
        term2 = clean_mark(data.get(term2_col))

        student_avg = np.nanmean([term1,term2])

        student_marks.append(student_avg)


        # -------------------------
        # CLASS MARKS
        # -------------------------
        subject_marks = []

        for _, row in df.iterrows():

            t1 = clean_mark(row.get(term1_col))
            t2 = clean_mark(row.get(term2_col))

            avg = np.nanmean([t1,t2])

            if not np.isnan(avg):
                subject_marks.append(avg)


        if subject_marks:
            class_avg.append(np.mean(subject_marks))
            high_score.append(np.max(subject_marks))
        else:
            class_avg.append(0)
            high_score.append(0)


    # -------------------------
    # GRAPH
    # -------------------------
    x = np.arange(len(subjects))
    width = 0.25

    fig, ax = plt.subplots(figsize=(9,4))

    ax.bar(x - width, student_marks, width,
           label="Student Marks", color="#C2410C")

    ax.bar(x, class_avg, width,
           label="Class Average", color="#F97316")

    ax.bar(x + width, high_score, width,
           label="High Score", color="#FED7AA")

    ax.set_ylabel("Percentage")
    ax.set_ylim(0,100)

    ax.set_xticks(x)
    ax.set_xticklabels(subjects)

    ax.set_title("Academic Performance")

    ax.legend()

    plt.xticks(rotation=20)

    return fig



# -----------------------------
# Term Comparison Chart
# -----------------------------
def term_comparison_chart(data, df, grade):

    if grade in ["7","8"]:
        subjects = [
            "Computer",
            "English",
            "Hindi",
            "Math",
            "Science",
            "SST",
            "Gujarati/French"
        ]

    elif grade == "9":
        subjects = [
            "English",
            "Hindi",
            "Math",
            "Science",
            "SST"
        ]


    term1 = []
    term2 = []

    for subject in subjects:

        t1 = clean_mark(data.get(f"Term 1 {subject}",0))
        t2 = clean_mark(data.get(f"Term 2 {subject}",0))

        term1.append(t1)
        term2.append(t2)


    x = np.arange(len(subjects))
    width = 0.35

    fig, ax = plt.subplots(figsize=(9,4))

    ax.bar(x - width/2, term1, width,
           label="Term 1")

    ax.bar(x + width/2, term2, width,
           label="Term 2")

    ax.set_ylabel("Percentage")
    ax.set_ylim(0,100)

    ax.set_title("Term 1 vs Term 2 Academic Performance")

    ax.set_xticks(x)
    ax.set_xticklabels(subjects)

    ax.legend()

    plt.xticks(rotation=20)

    plt.tight_layout()

    return fig
# def riasec_chart(student):

#     import matplotlib.pyplot as plt
#     import numpy as np

#     labels = ["R","I","A","S","E","C"]

#     # default baseline
#     scores = [1]*6

#     for i in range(1,4):
#         key = f"TOP {i} RIASEC"
#         val = student.get(key)

#         if val in labels:
#             idx = labels.index(val)
#             scores[idx] = 4-i   # Top1=3, Top2=2, Top3=1x

#     angles = np.linspace(0,2*np.pi,len(labels),endpoint=False)

#     scores = np.append(scores,scores[0])
#     angles = np.append(angles,angles[0])

#     fig, ax = plt.subplots(figsize=(3.5,3.5), subplot_kw=dict(polar=True))

#     ax.plot(angles,scores,color="#636efa",linewidth=2)
#     ax.fill(angles,scores,alpha=0.30,color="#a5b4fc")

#     ax.set_xticks(angles[:-1])
#     ax.set_xticklabels(labels, fontsize=8)

#     ax.set_ylim(0,3)

#     ax.set_title("RIASEC Personality Profile", fontsize=10, pad=15)

#     ax.tick_params(axis='y', labelsize=7)

#     plt.tight_layout(pad=2)

#     return fig
def riasec_chart(student):

    import matplotlib.pyplot as plt
    import numpy as np

    labels = ["R","I","A","S","E","C"]

    # 👉 FULL FORM LABELS
    full_labels = [
        "R\nRealistic",
        "I\nInvestigative",
        "A\nArtistic",
        "S\nSocial",
        "E\nEnterprising",
        "C\nConventional"
    ]

    # default baseline
    scores = [1]*6

    for i in range(1,4):
        key = f"TOP {i} RIASEC"
        val = student.get(key)

        if val in labels:
            idx = labels.index(val)
            scores[idx] = 4-i   # Top1=3, Top2=2, Top3=1

    angles = np.linspace(0,2*np.pi,len(labels),endpoint=False)

    scores = np.append(scores,scores[0])
    angles = np.append(angles,angles[0])

    fig, ax = plt.subplots(figsize=(3.5,3.5), subplot_kw=dict(polar=True))

    ax.plot(angles,scores,color="#636efa",linewidth=2)
    ax.fill(angles,scores,alpha=0.30,color="#a5b4fc")

    ax.set_xticks(angles[:-1])

    # 👉 USE FULL LABELS HERE
    ax.set_xticklabels(full_labels, fontsize=8)

    ax.set_ylim(0,3)

    ax.set_title("RIASEC Personality Profile", fontsize=10, pad=15)

    ax.tick_params(axis='y', labelsize=7)

    plt.tight_layout(pad=2)

    return fig