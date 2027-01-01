import streamlit as st
import pandas as pd

from utils import load_student_data
from ai_engine import generate_section
from pdf_generator import generate_pdf
import visuals


# ==============================
# PAGE TITLE
# ==============================

st.set_page_config(layout="wide")


# ==============================
# SELECT GRADE
# ==============================

grade = st.selectbox(
    "Select Grade",
    ["grade1", "grade2", "grade3","grade4"]
)


# ==============================
# LOAD STUDENT LIST
# ==============================

df = pd.read_excel(f"grades/{grade}.xlsx")

student = st.selectbox(
    "Select Student",
    df["Student Name"]
)


# ==============================
# LOAD STUDENT DATA
# ==============================

data = load_student_data(grade, student)

student_name = data.get("Student Name")

from ai_engine import generate_insights

insights = generate_insights(data)
st.markdown(
    f"<h1 style='text-align:center;'>Discovering {student_name}: A <i>Life Main Marks</i> Journey</h1>",
    unsafe_allow_html=True
)

st.divider()

# insights = generate_insights(data)

# ==============================
#ORAGE FOR PDF
# ==============================

sections = {}
figures = {}


# ==============================
# SECTION 1
# ==============================

st.header("1. Developmental Portrait")

text = generate_section("Developmental Portrait", data , insights)

sections["Developmental Portrait"] = text
st.markdown(text.replace("\n", "  \n"))

fig = visuals.generate_mi_radar(data)

figures["Developmental Portrait"] = fig

col1, col2 = st.columns([2,1])

with col1:
    st.pyplot(fig)

with col2:
    st.markdown("### Top Intelligence Strengths")

    st.markdown(f"""
    🥇 **Top 1:** {data.get("Top 1 MI")}

    🥈 **Top 2:** {data.get("Top 2 MI")}

    🥉 **Top 3:** {data.get("Top 3 MI")}
    """)

# ==============================
# SECTION 2
# ==============================

st.header("2. Thinking & Cognitive Profile")

text = generate_section("Thinking Profile", data,insights)

sections["Thinking Profile"] = text

st.markdown(text.replace("\n", "  \n"))

fig = visuals.cognitive_chart(data)

figures["Thinking Profile"] = fig

st.pyplot(fig)



# ==============================
# SECTION 3
# ==============================

st.header("3. Learning Motivation & Engagement")

text = generate_section("Motivation & Engagement", data, insights)

sections["Motivation & Engagement"] = text

st.markdown(text.replace("\n", "  \n"))

fig = visuals.learning_energy_chart(data)

figures["Motivation & Engagement"] = fig

st.pyplot(fig)


# ==============================
# SECTION 4
# ==============================

st.header("4. Developmental Growth Edges")

text = generate_section("Growth Areas", data, insights)

sections["Growth Areas"] = text

st.markdown(text.replace("\n", "  \n"))



# ==============================
# SECTION 5
# ==============================

st.header("5. Future Skills Outlook")

text = generate_section("Future Skills", data, insights)

sections["Future Skills"] = text

st.markdown(text.replace("\n", "  \n"))

fig = visuals.future_skills_chart(data)

figures["Future Skills"] = fig

st.pyplot(fig)



# ==============================
# SECTION 6
# ==============================

st.header("6. Learning DNA Archetype")

text = generate_section("Learning DNA", data, insights)

sections["Learning DNA"] = text

st.markdown(text.replace("\n", "  \n"))

# ==============================
# SECTION 10
# ==============================

st.header("7. Academic Performance")

# ADD THIS LINE FOR PDF
sections["Academic Performance"] = " "

# -------------------------
# Graph 1
# -------------------------

st.subheader("Term 1 vs Term 2 Comparison")

fig1 = visuals.term_comparison_chart(data, df, grade)
st.pyplot(fig1)

figures["Term Comparison Interpretation"] = fig1

term_text = generate_section(
    "Term Comparison Interpretation",
    data,
    insights
)

st.markdown(term_text.replace("\n","  \n"))

sections["Term Comparison Interpretation"] = term_text


# -------------------------
# Graph 2
# -------------------------

st.subheader("Student vs Class Performance")

fig2 = visuals.academic_report_chart(data, df, grade)
st.pyplot(fig2)

figures["Class Comparison Interpretation"] = fig2

class_text = generate_section(
    "Class Comparison Interpretation",
    data,
    insights
)

st.markdown(class_text.replace("\n","  \n"))

sections["Class Comparison Interpretation"] = class_text

# ==============================
# SECTION 7
# ==============================

st.header("8. Development Guidance")

text = generate_section("Development Guidance", data,insights)

sections["Development Guidance"] = text

st.markdown(text.replace("\n", "  \n"))



# ==============================
# SECTION 8
# ==============================

st.header("9. Message to the Child")

text = generate_section("Message to Child", data,insights)

sections["Message to Child"] = text
st.markdown(text.replace("\n", "  \n"))


# ==============================
# SECTION 9
# ==============================

st.header("10. Methodology & Due Diligence")

text = generate_section("Project Rainbow Disclaimer", data, insights)

sections["Methodology & Due Diligence"] = text

st.markdown(text.replace("\n", "  \n"))

# ==============================
# INITIATIVE CREDIT
# ==============================

st.markdown("""
*A LIFE MAIN MARKS initiative Project Rainbow — Led by Performance Coach: Tsuiltrim Nyima,  
with contributions from GDS educators and a dedicated team:  
Parth, Jahnvi, Pratham, and Ruchi.*
""")
# ==============================
# PDF GENERATION BUTTON
# ==============================

st.divider()

import io

pdf_file = generate_pdf(
    student,
    sections,
    figures,
    grade
)

with open(pdf_file, "rb") as f:
    pdf_bytes = f.read()

st.download_button(
    label="Generate & Download PDF",
    data=pdf_bytes,
    file_name=f"{student}_report.pdf",
    mime="application/pdf"
)