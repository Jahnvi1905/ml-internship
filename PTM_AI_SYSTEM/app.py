import streamlit as st
import os

from utils import fetch_student, prepare_clean_summary
from ai_engine import generate_section
from pdf_generator import generate_pdf

st.set_page_config(layout="wide")
st.title("STUDENT HOLISTIC REPORT")

grade = st.selectbox("Select Grade", ["grade1", "grade2", "grade3","grade4"])
serial_number = st.number_input("Enter Sr No", min_value=1)


# =====================================================
# GENERATE REPORT
# =====================================================

if st.button("Generate Report"):

    file_path = f"grades/{grade}.xlsx"

    if not os.path.exists(file_path):
        st.error("Grade file not found")
        st.stop()

    student = fetch_student(file_path, serial_number)

    if not student:
        st.error("Student not found")
        st.stop()

    summary = prepare_clean_summary(student)

    summary["Grade"] = grade.replace("grade", "Grade ")
    summary["Name"] = student.get("Name") or student.get("Student Name")

    st.session_state["student_summary"] = summary

    # =====================================================
    # SECTION ORDER — MUST MATCH prompts.py
    # =====================================================
    sections = [
    "Multiple Intelligence",
    "Learning Style",
    "Emotional Pattern",
    "Psychological Action Plan",

    "Academic Graph",
    "Attendance Insight",
    "Teacher Observation",
    "Action Plan",
    "Three Month Growth Plan",

    "Extra-Curricular Recommendation",
    "Future Potential & Career Exposure",
    "Final Conclusion"
   ]

    results = {}

    for section in sections:

        # 🔥 Special filtered data for Extra-Curricular
        if section == "Extra-Curricular Recommendation":
            section_data = {
                "Extracurricular": summary.get("Extracurricular"),
                "Top_MI": summary.get("Top_MI"),
                "General_Feedback": summary.get("General_Feedback"),
                "Subjects": summary.get("Subjects"),
                "Attendance": summary.get("Attendance")
            }
        else:
            section_data = summary

        text, fig = generate_section(section, section_data)

        results[section] = {
            "text": text,
            "fig": fig
        }

    st.session_state["report_results"] = results


# =====================================================
# DISPLAY REPORT
# =====================================================

if "report_results" in st.session_state:

    results = st.session_state["report_results"]

    # =========================================================
    # 1️⃣ PSYCHOLOGICAL PROFILE
    # =========================================================
    st.header("PSYCHOLOGICAL PROFILE")

    # -------- MI --------
    mi = results.get("Multiple Intelligence")
    if mi:
        st.subheader("Multiple Intelligence")
        if mi["fig"]:
            st.pyplot(mi["fig"])
        st.write(mi["text"])
        st.divider()

    # -------- Learning Path --------
    ls = results.get("Learning Style")
    if ls:
        st.subheader("Learning Path")
        if ls["fig"]:
            st.pyplot(ls["fig"])
        st.write(ls["text"])
        st.divider()

    # -------- Emotional --------
    emo = results.get("Emotional Pattern")
    if emo:
        st.subheader("Emotional Pattern")
        if emo["fig"]:
            st.pyplot(emo["fig"])
        st.write(emo["text"])
        st.divider()

    # -------- Psychological Action --------
    psy_action = results.get("Psychological Action Plan")
    if psy_action:
        st.subheader("Psychological Action Plan")
        st.write(psy_action["text"])
        st.divider()

    # =========================================================
    # 2️⃣ ACADEMIC OVERVIEW
    # =========================================================
    st.header("ACADEMIC OVERVIEW")

    # -------- Academic Graph --------
    academic = results.get("Academic Graph")
    if academic:
     st.subheader("Academic Performance")
    if academic["fig"] is not None:
        st.pyplot(academic["fig"])
    else:
        st.write("Missing Data")

    st.write(academic["text"])
    st.divider()
    # -------- Attendance --------
    att = results.get("Attendance Insight")
    if att:
        st.subheader("Attendance Analysis")
        st.write(att["text"])
        st.divider()

    # -------- Teacher Observation --------
    teacher = results.get("Teacher Observation")
    if teacher:
        st.subheader("Teacher Observation")
        if teacher["fig"]:
            st.pyplot(teacher["fig"])
        st.write(teacher["text"])
        st.divider()

    # -------- Academic Action Plan --------
    action = results.get("Action Plan")
    if action:
        st.subheader("Academic Action Plan")
        st.write(action["text"])
        st.divider()

    # =========================================================
    # 3️⃣ EXTRA CURRICULAR
    # =========================================================
    extra = results.get("Extra-Curricular Recommendation")
    if extra:
        st.header("EXTRA CURRICULAR")
        if extra["fig"]:
            st.pyplot(extra["fig"])
        st.write(extra["text"])
        st.divider()

    #==========================
    # 4 ️⃣ THREE MONTH ROADMAP
    #==========================
      # -------- Roadmap --------
    roadmap = results.get("Three Month Growth Plan")
    if roadmap:
        st.header("Three Month Roadmap")
        if roadmap["fig"]:
            st.pyplot(roadmap["fig"])
        st.write(roadmap["text"])
        st.divider()    

    # =========================================================
    # 5 FUTURE POTENTIAL
    # =========================================================
    future = results.get("Future Potential & Career Exposure")
    if future:
        st.header("FUTURE POTENTIAL")
        st.write(future["text"])
        st.divider()

    # =========================================================
    # 6 FINAL CONCLUSION
    # =========================================================
    final = results.get("Final Conclusion")
    if final:
        st.header("FINAL CONCLUSION")
        st.write(final["text"])

# =====================================================
# PDF GENERATION
# =====================================================

if "report_results" in st.session_state:

    if st.button("Generate PDF"):

        summary = st.session_state["student_summary"]
        results = st.session_state["report_results"]

        pdf_path = generate_pdf(
            summary,
            results,
            f"student_{serial_number}.pdf"
        )

        with open(pdf_path, "rb") as f:
            st.download_button(
                label="Download PDF",
                data=f,
                file_name=f"student_{serial_number}.pdf",
                mime="application/pdf"
            )