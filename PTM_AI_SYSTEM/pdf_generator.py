import os
import re
import uuid

from numpy import fix
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import KeepTogether


# =====================================================
# PAGE BORDER
# =====================================================

def add_page_border(canvas, doc):
    width, height = A4
    margin = 25
    canvas.setStrokeColor(colors.black)
    canvas.setLineWidth(1.5)
    canvas.rect(margin, margin, width - 2 * margin, height - 2 * margin)


# =====================================================
# CLEAN TEXT
# =====================================================

def clean_text(text):
    if not text:
        return ""
    text = re.sub(r'#', '', text)
    text = re.sub(r'\*\*', '', text)
    text = re.sub(r'\*', '', text)
    return text.strip()

highlight_keywords = [
        "Parent Action",
        "Teacher Action",
        "Month 1",
        "Month 2",
        "Month 3",
        "Interpretation",
        "Explanation",
        "Areas of Improvement",
        "Parent Action:",
        "Teacher Action:",
        "Month 1:",
        "Month 2:",
        "Month 3:",
        "Interpretation:",
        "Explanation:",
        "Spatial Intelligence:",
        "Linguistic Intelligence:",
        "Interpersonal Intelligence:",
        "DEFINITION OF LEARNING STYLE TERMS:"
        "Visual",
        "Auditory",
        "Kinesthetic",
        "Social",
    "SECTION: TEACHER OBSERVATION",
    "SECTION: THREE MONTH GROWTH PLAN",
    "Positive Observations:",
    "Neutral Observations:",
    "Needs Support Observations:",
    "GRAPH INTERPRETATION:",
    "Child activities:",
    "Parent support:",
    "MEANING OF ACTIVITY AREAS:",
    "EXTRA-CURRICULAR RECOMMENDATIONS:",
    "INTERPRETATION:",
"AREAS OF IMPROVEMENT:",
"PARENT ACTION:",
    ]

# =====================================================
# MAIN PDF GENERATOR
# =====================================================

def generate_pdf(summary, results, filename):

    if not os.path.exists("generated_reports"):
        os.makedirs("generated_reports")

    file_path = os.path.join("generated_reports", filename)

    doc = SimpleDocTemplate(
        file_path,
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=60,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()
    elements = []

    # =====================================================
    # STYLES
    # =====================================================

    school_style = ParagraphStyle(
        "SchoolStyle",
        parent=styles["Title"],
        fontName="Times-Bold",
        fontSize=24,
        alignment=1,
        textColor=colors.HexColor("#0A3D62"),
        spaceAfter=6
    )

    tagline_style = ParagraphStyle(
        "TaglineStyle",
        parent=styles["Normal"],
        fontName="Times-Italic",
        fontSize=11,
        alignment=1,
        textColor=colors.grey,
        spaceAfter=15
    )

    section_style = ParagraphStyle(
        "SectionStyle",
        parent=styles["Heading2"],
        fontName="Times-Bold",
        fontSize=15,
        textColor=colors.HexColor("#0A3D62"),
        spaceBefore=10,
        spaceAfter=6
    )

    subheading_style = ParagraphStyle(
        "SubHeadingStyle",
        parent=styles["Heading3"],
        fontName="Times-Bold",
        fontSize=11,
        textColor=colors.HexColor("#000000"),
        spaceBefore=6,
        spaceAfter=4
    )

    normal_style = ParagraphStyle(
        "NormalStyle",
        parent=styles["Normal"],
        fontName="Times-Roman",
        fontSize=11,
        leading=13,
        spaceAfter=3
    )

    internal_heading_style = ParagraphStyle(
    "InternalHeadingStyle",
    parent=styles["Normal"],
    fontName="Times-Bold",
    fontSize=12,
    textColor=colors.HexColor("#0A3D62"),
    spaceBefore=6,
    spaceAfter=4
    )

    # =====================================================
    # HEADER
    # =====================================================

    elements.append(Paragraph("GLOBAL DISCOVERY SCHOOL", school_style))
    elements.append(Paragraph(
        "Holistic Growth • Academic Excellence • Character Building",
        tagline_style
    ))
    elements.append(Spacer(1, 10))

    # =====================================================
    # STUDENT INFO TABLE
    # =====================================================

    student_info = [
        ["Student Name", summary.get("Name", "")],
        ["Grade", summary.get("Grade", "")]
    ]

    table = Table(student_info, colWidths=[150, 260])
    table.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('BACKGROUND', (0, 0), (-1, -1), colors.lightgrey),
        ('FONTNAME', (0, 0), (-1, -1), 'Times-Roman'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 10))

    # =====================================================
    # HELPER FUNCTION
    # =====================================================

    def add_content(fig, text):

        content_block = []

        if fig is not None:
            img_path = os.path.join(
                "generated_reports",
                f"{uuid.uuid4().hex}.png"
            )
            fig.savefig(img_path, bbox_inches="tight", dpi=200)

            img = Image(img_path, width=4.8 * inch, height=2.3 * inch)
            img.hAlign = "CENTER"

            elements.append(img)
            elements.append(Spacer(1, 6))

        cleaned = clean_text(text)

        for line in cleaned.split("\n"):
            line = line.strip()
            if not line:
                continue
            elements.append(Paragraph(line, normal_style))

        elements.append(KeepTogether(content_block))    

    # =====================================================
    # 1️⃣ PSYCHOLOGICAL PROFILE
    # =====================================================

    elements.append(Paragraph("PSYCHOLOGICAL PROFILE", section_style))

    for sec, title in [
        ("Multiple Intelligence", "Multiple Intelligence"),
        ("Learning Style", "Learning Path"),
        ("Emotional Pattern", "Emotional Pattern"),
        ("Psychological Action Plan", "Psychological Action Plan")
    ]:
        if sec in results:
            elements.append(Paragraph(title.upper(), subheading_style))
            content = results[sec]
            add_content(content.get("fig"), content.get("text"))

    # =====================================================
    # 2️⃣ ACADEMIC OVERVIEW
    # =====================================================

    elements.append(Spacer(1, 12))
    elements.append(Paragraph("ACADEMIC OVERVIEW", section_style))

    for sec, title in [
("Academic Graph", "Academic Performance"),
("Attendance Insight", "Attendance Analysis"),
("Teacher Observation", "Teacher Observation"),
("Action Plan", "Academic Action Plan")
]:
     if sec in results:
        elements.append(Paragraph(title.upper(), subheading_style))
        content = results[sec]

        if sec == "Academic Graph" and content.get("fig") is None:
            elements.append(Paragraph("Missing Data", normal_style))
        else:
            add_content(content.get("fig"), content.get("text"))  

    # =====================================================
    # 3️⃣ EXTRA CURRICULAR
    # =====================================================

    if "Extra-Curricular Recommendation" in results:
        elements.append(Spacer(1, 12))
        elements.append(Paragraph("EXTRA CURRICULAR", section_style))
        content = results["Extra-Curricular Recommendation"]
        add_content(content.get("fig"), content.get("text"))

    # =====================================================
# 4️⃣ THREE MONTH ROADMAP
# =====================================================

    if "Three Month Growth Plan" in results:
        elements.append(Spacer(1, 12))
        elements.append(Paragraph("THREE MONTH ROADMAP", section_style))

        content = results["Three Month Growth Plan"]

    if content.get("fig"):
        add_content(content.get("fig"), content.get("text"))
    else:
        elements.append(Paragraph("Missing Data", normal_style))

    # =====================================================
    # 4️⃣ FUTURE POTENTIAL
    # =====================================================

    if "Future Potential & Career Exposure" in results:
        elements.append(Spacer(1, 12))
        elements.append(Paragraph("FUTURE POTENTIAL", section_style))
        content = results["Future Potential & Career Exposure"]
        add_content(content.get("fig"), content.get("text"))

    # =====================================================
    # 5️⃣ FINAL CONCLUSION
    # =====================================================

    if "Final Conclusion" in results:
        elements.append(Spacer(1, 12))
        elements.append(Paragraph("FINAL CONCLUSION", section_style))
        content = results["Final Conclusion"]
        add_content(content.get("fig"), content.get("text"))

    # =====================================================
    # BUILD DOCUMENT
    # =====================================================

    doc.build(
        elements,
        onFirstPage=add_page_border,
        onLaterPages=add_page_border
    )

    return file_path