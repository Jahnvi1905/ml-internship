import pandas as pd


# =====================================================
# FETCH STUDENT
# =====================================================

def fetch_student(file_path, sr):

    df = pd.read_excel(file_path)

    student = df[df["Sr No"] == sr]

    if student.empty:
        return None

    return student.iloc[0].to_dict()


# =====================================================
# CLEAN PERCENTAGES
# =====================================================

def clean_percentage(value):

    if value is None:
        return 0.0

    if isinstance(value, str):
        value = value.replace("%", "").replace("*", "").strip()

    try:
        return float(value)
    except:
        return 0.0


# =====================================================
# CONVERT FEEDBACK → NUMERIC SCORE
# =====================================================

def convert_feedback_to_score(text):

    if not text:
        return 5

    text = str(text).lower()

    if any(w in text for w in ["excellent", "outstanding"]):
        return 10
    elif "very good" in text:
        return 9
    elif "good" in text:
        return 7
    elif any(w in text for w in ["average", "satisfactory"]):
        return 5
    elif any(w in text for w in ["needs improvement", "weak"]):
        return 3
    else:
        return 5


# =====================================================
# BUILD OBSERVATION BREAKDOWN
# =====================================================

def build_observation_breakdown(feedback_dict):

    pos, neu, sup = [], [], []

    for subject, text in feedback_dict.items():

        score = convert_feedback_to_score(text)

        if score >= 7:
            pos.append(subject)
        elif score >= 5:
            neu.append(subject)
        else:
            sup.append(subject)

    return {
        "Positive": pos,
        "Neutral": neu,
        "Needs Support": sup
    }


# =====================================================
# PREPARE HOLISTIC SUMMARY
# =====================================================

def prepare_clean_summary(student):
    # -------------------------------------------------
    # SUBJECT SCORES (DYNAMIC FOR ALL GRADES)
    # -------------------------------------------------
    subjects = {}
    for col in student.keys():
        if col.startswith("Term 1"):
            subject_name = col.replace("Term 1 ", "").strip()
            subjects[subject_name] = clean_percentage(student[col])

    # -------------------------------------------------
    # ATTENDANCE
    # -------------------------------------------------
    attendance = clean_percentage(
        student.get("Attendance") or
        student.get("Attandace") or
        student.get("Attendence") or
        0
    )

    # -------------------------------------------------
    # CURRENT PERCENTAGE
    # -------------------------------------------------
    current_percentage = (
        sum(subjects.values()) / len(subjects)
        if subjects else 0
    )

    # -------------------------------------------------
    # STUDENT PROFILE
    # -------------------------------------------------
    profile = {
        "Student_Name": student.get("Student Name") or student.get("Name"),
        "Gender": student.get("Gender"),

        "Father_Name": student.get("Father's name"),
        "Father_Education": student.get("Father's Educational Qualification"),
        "Father_Occupation":
            student.get("Father Occupation") or
            student.get("Father's Occupation") or
            "Not Provided",

        "Mother_Name": student.get("Mother's Name"),
        "Mother_Education": student.get("Mother's Educational Qualification"),
        "Mother_Occupation":
            student.get("Mother Occupation") or
            student.get("Mother's Occupation") or
            "Not Provided"
    }

    # -------------------------------------------------
    # SUBJECT FEEDBACK (DYNAMIC LIST)
    # -------------------------------------------------
    subject_feedback = {}
    # any column ending with "Teacher Feedback" (case insensitive) is a subject
    for col, val in student.items():
        if isinstance(col, str) and col.lower().endswith("teacher feedback"):
            subj = col[: -len("Teacher Feedback")].strip()
            # skip blank subject names
            if subj:
                subject_feedback[subj] = val

    # compute scores per the new scoring logic
    def score_feedback(text):
        if not text or str(text).strip() == "":
            return 0
        t = str(text).lower()
        if any(k in t for k in ["excellent", "very good", "strong"]):
            return 4
        if any(k in t for k in ["good", "satisfactory", "average"]):
            return 3
        if any(k in t for k in ["needs improvement", "attention", "weak"]):
            return 2
        return 0

    teacher_scores = {subj: score_feedback(txt) for subj, txt in subject_feedback.items()}

    # previously returned observation_breakdown; no longer needed, but keep for
    # compatibility with older code if referenced elsewhere
    observation_breakdown = build_observation_breakdown(subject_feedback)

    general_feedback = {
        "Class_Teacher": student.get("Class Teachers Feedback"),
        "Sports_Teacher": student.get("Sports Teacher Feedback"),
        "3L_Teacher": student.get("3LTeacher Feedback")
    }

    # -------------------------------------------------
    # MULTIPLE INTELLIGENCE
    # -------------------------------------------------
    top_mi = [
        student.get("Top 1 MI"),
        student.get("Top 2 MI"),
        student.get("Top 3 MI")
    ]
    top_mi = [mi for mi in top_mi if mi]

    # -------------------------------------------------
    # EXTRACURRICULAR
    # -------------------------------------------------
    extracurricular = student.get("Extracurricular")

    problem_statement = student.get("Problem Statement")
    recommendation = student.get("Recommendation")

    # =================================================
    # ⭐ DYNAMIC LEARNING STYLE CALCULATION
    # =================================================
    eng = subjects.get("English", 0)
    evs = subjects.get("EVS", 0)
    hindi = subjects.get("Hindi", 0)
    math = subjects.get("Math", 0)
    comp = subjects.get("Computer", 0)

    visual = (eng + evs + comp) / 3
    auditory = hindi * 0.8 + eng * 0.2
    kinesthetic = attendance * 0.6 + math * 0.4
    social = attendance * 0.7 + (current_percentage * 0.3)

    learning_style = {
        "Visual": round(visual, 1),
        "Auditory": round(auditory, 1),
        "Kinesthetic": round(kinesthetic, 1),
        "Social": round(social, 1)
    }

    # -------------------------------------------------
    # THREE-MONTH PROJECTION
    # -------------------------------------------------
    m1 = min(current_percentage + 5, 100)
    m2 = min(current_percentage + 10, 100)
    m3 = min(current_percentage + 15, 100)

    # -------------------------------------------------
    # FINAL SUMMARY
    # -------------------------------------------------
    return {
        "Profile": profile,
        "Attendance": attendance,
        "Subjects": subjects,
        "Current": current_percentage,
        "Month1": m1,
        "Month2": m2,
        "Month3": m3,
        "Subject_Feedback": subject_feedback,
        "General_Feedback": general_feedback,
        "Observation_Breakdown": observation_breakdown,
        "Teacher_Scores": teacher_scores,
        "Top_MI": top_mi,
        "Extracurricular": extracurricular,
        "Problem_Statement": problem_statement,
        "Recommendation": recommendation,
        "Learning_Style": learning_style,
        "convert_feedback_to_score": convert_feedback_to_score
    }