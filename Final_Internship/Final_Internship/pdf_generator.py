
from altair import Mark
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.lib import colors
import re
import os
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ==============================
# FONT SETUP
# ==============================

font_path = os.path.join("fonts", "NotoSansDevanagari-Regular.ttf")
font_path1 = os.path.join("fonts", "NotoSansDevanagari-Bold.ttf")

pdfmetrics.registerFont(TTFont('HindiFontBold', font_path1))
pdfmetrics.registerFont(TTFont('HindiFont', font_path))

# ==============================
# CLEAN TEXT FUNCTION
# ==============================

def clean_text(text):
    text = text.replace("**", "")
    text = re.sub(r"\n\s*-\s*", "<br/>• ", text)
    text = text.replace("•", "<br/>• ")
    text = text.replace("\n", "<br/>")
    return text

# ==============================
# PAGE BORDER (FIXED)
# ==============================

def draw_page_border(canvas, doc):
    width, height = A4

    canvas.setStrokeColor(colors.HexColor("#b8b8b8"))
    canvas.setLineWidth(2)

    # 👉 BORDER OUTSIDE FEEL
    canvas.rect(
        0.4 * inch,   # left (less → outside feel)
        0.4 * inch,   # bottom
        width - 0.8 * inch,
        height - 0.8 * inch
    )

# ==============================
# MAIN PDF GENERATOR
# ==============================

def generate_pdf(student, sections, figures, grade):

    file = f"generated_reports/{student}.pdf"

    styles = getSampleStyleSheet()

    # ==============================
    # STYLES
    # ==============================

    title_style = ParagraphStyle(
        "Title",
        parent=styles["Title"],
        fontName="HindiFont",
        fontSize=24,
        alignment=1,
        spaceAfter=18
    )

    subtitle_style1 = ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        fontName="Times-Roman",
        fontSize=13,
        alignment=1,
        textColor=colors.HexColor("#444444"),
    )

    heading_style = ParagraphStyle(
        "Heading",
        parent=styles["Heading2"],
        fontName="Times-Bold",
        fontSize=16,
        textColor=colors.HexColor("#1f4e79"),
        spaceBefore=12,
        spaceAfter=4,
    )

    body_style = ParagraphStyle(
        "Body",
        parent=styles["BodyText"],
        fontName="Times-Roman",
        fontSize=11,
        leading=16,
    )

    subheading_style = ParagraphStyle(
        "SubHeading",
        parent=styles["Heading3"],
        fontName="Times-Bold",
        fontSize=13,
        spaceBefore=8,
        spaceAfter=4,
    )

    credit_style = ParagraphStyle(
        "Credit",
        parent=styles["BodyText"],
        fontName="Times-Italic",
        fontSize=10,
        alignment=1,
        spaceBefore=20
    )

    story = []

    # ==============================
    # HEADER
    # ==============================

    left_logo = Image("logo.jpeg", width=110, height=70)
    right_logo = Image("logo2.jpeg", width=110, height=70)

    header = Table([[left_logo, "", right_logo]],
                   colWidths=[180, None, 180])

    header.setStyle([
        ('ALIGN', (0,0), (0,0), 'LEFT'),
        ('ALIGN', (2,0), (2,0), 'RIGHT'),
    ])

    story.append(header)
    story.append(Spacer(1, 10))

    # ==============================
    # TITLE
    # ==============================

    title_text = f'''
    <font name="Times-Roman">
    Discovering {student}: A
    <font name="Times-BoldItalic">Life</font> 
    <font name="HindiFont">में</font>
    <font name="Times-BoldItalic">Marks</font> Journey
    </font>
    '''

    story.append(Paragraph(title_text, title_style))

    story.append(
        Paragraph(
            f"Student: {student}<br/>Grade: {grade}",
            subtitle_style1
        )
    )

    story.append(Spacer(1, 10))

    # ==============================
    # SECTIONS LOOP
    # ==============================

    for title, text in sections.items():
        if title == "RIASEC Personality":
         continue

        if "Interpretation" in title:
            story.append(Paragraph(title, subheading_style))
        else:
            story.append(Paragraph(title, heading_style))

        cleaned = clean_text(text)
        for line in cleaned.split("<br/>"):
            if line.strip():
                story.append(Paragraph(line, body_style))

        # ==============================
        # GRAPH LOGIC
        # ==============================

        # 👉 MI + RIASEC side by side
        if title == "Developmental Portrait" and "RIASEC Personality" in figures:

            img1_path = "generated_reports/mi.png"
            img2_path = "generated_reports/riasec.png"

            figures["Developmental Portrait"].savefig(img1_path, bbox_inches="tight", dpi=300)
            figures["RIASEC Personality"].savefig(img2_path, bbox_inches="tight", dpi=300)

            import matplotlib.pyplot as plt
            plt.close("all")

            story.append(Spacer(1, 10))

            img1 = Image(img1_path, width=240, height=190)
            img2 = Image(img2_path, width=240, height=190)

            table = Table([[img1, img2]])
            table.setStyle([('ALIGN', (0,0), (-1,-1), 'CENTER')])

            story.append(table)

        # 👉 skip duplicate RIASEC graph
        elif title in figures and title != "RIASEC Personality":

            img_path = f"generated_reports/{title}.png"

            figures[title].savefig(img_path, bbox_inches="tight", dpi=300)

            import matplotlib.pyplot as plt
            plt.close("all")

            story.append(Spacer(1, 5))
            story.append(Image(img_path, width=250, height=150))

    # ==============================
    # FOOTER
    # ==============================

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            'A LIFE <font name="HindiFont">में</font> MARKS initiative Project Rainbow — Led by Performance Coach: Tsuiltrim Nyima, '
            'with contributions from GDS educators and a dedicated team: Parth, Jahnvi, Pratham, and Ruchi.',
            credit_style
        )
    )

    # ==============================
    # BUILD PDF (MARGIN FIX)
    # ==============================

    pdf = SimpleDocTemplate(
        file,
        pagesize=A4,
        leftMargin=1 * inch,   # 👉 increased
        rightMargin=1 * inch,
        topMargin=1 * inch,
        bottomMargin=1 * inch
    )

    pdf.build(
        story,
        onFirstPage=draw_page_border,
        onLaterPages=draw_page_border
    )

    return file
# from altair import Mark
# from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
# from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# from reportlab.lib.pagesizes import A4
# from reportlab.lib.units import inch
# from reportlab.lib import colors
# import re
# import os
# from reportlab.pdfbase import pdfmetrics
# from reportlab.pdfbase.ttfonts import TTFont
# from reportlab.platypus import Table

# font_path = os.path.join("fonts", "NotoSansDevanagari-Regular.ttf")
# font_path1 = os.path.join("fonts", "NotoSansDevanagari-Bold.ttf")

# pdfmetrics.registerFont(TTFont('HindiFontBold',font_path1))
# pdfmetrics.registerFont(TTFont('HindiFont', font_path))


# # ==============================
# # CLEAN TEXT FUNCTION
# # ==============================

# def clean_text(text):

#     text = text.replace("**", "")

#     text = re.sub(r"\n\s*-\s*", "<br/>• ", text)

#     text = text.replace("•", "<br/>• ")

#     text = text.replace("\n", "<br/>")

#     return text


# # ==============================
# # PAGE BORDER
# # ==============================

# def draw_page_border(canvas, doc):

#     width, height = A4

#     canvas.setStrokeColor(colors.HexColor("#b8b8b8"))
#     canvas.setLineWidth(1.5)

#     canvas.rect(
#         0.6 * inch,
#         0.6 * inch,
#         width - 1.2 * inch,
#         height - 1.2 * inch
#     )


# # ==============================
# # MAIN PDF GENERATOR
# # ==============================

# def generate_pdf(student, sections, figures, grade):

#     file = f"generated_reports/{student}.pdf"

#     styles = getSampleStyleSheet()

#     # ==============================
#     # STYLES
#     # ==============================

#     title_style = ParagraphStyle(
#         "Title",
#         parent=styles["Title"],
#         fontName="HindiFont",
#         fontSize=24,
#         alignment=1,
#         spaceAfter=18
#     )

#     subtitle_style = ParagraphStyle(
#         "Subtitle",
#         parent=styles["Heading2"],
#         fontName="HindiFont",
#         fontSize=13,
#         alignment=1,
#         textColor=colors.HexColor("#444444"),
#         spaceAfter=25
#     )

#     subtitle_style1 = ParagraphStyle(
#     "Subtitle",
#     parent=styles["Normal"],
#     fontName="Times-Roman",
#     fontSize=13,
#     alignment=1,
#     textColor=colors.HexColor("#444444"),
#     spaceAfter=0,
#     spaceBefore=0,
# )

#     heading_style = ParagraphStyle(
#         "Heading",
#         parent=styles["Heading2"],
#         fontName="Times-Bold",
#         fontSize=16,
#         textColor=colors.HexColor("#1f4e79"),
#         spaceAfter=2,
#         keepWithNext=True
#     )

#     body_style = ParagraphStyle(
#         "Body",
#         parent=styles["BodyText"],
#         fontName="Times-Roman",
#         fontSize=11,
#         leading=16,
#         spaceAfter=0
#     )

#     subheading_style = ParagraphStyle(
#         "SubHeading",
#         parent=styles["Heading3"],
#         fontName="Times-Bold",
#         fontSize=13,
#         textColor=colors.black,
#         spaceBefore=10,
#         spaceAfter=6,
#         keepWithNext=True
#     )

#     credit_style = ParagraphStyle(
#         "Credit",
#         parent=styles["BodyText"],
#         fontName="Times-Italic",
#         fontSize=10,
#         alignment=1,
#         spaceBefore=20
#     )

#     story = []

#     # ==============================
#     # SCHOOL LOGO
#     # ==============================
#     from reportlab.platypus import Table

# # ==============================
# # HEADER LOGOS
# # ==============================

#     from reportlab.platypus import Table

#     left_logo = Image("logo.jpeg", width=110, height=70)
#     right_logo = Image("logo2.jpeg", width=110, height=70)

#     header = Table(
#     [[left_logo, "", right_logo]],
#     colWidths=[200, 150, 200]
#      )

#     header.setStyle([
#     ('ALIGN',(0,0),(0,0),'LEFT'),
#     ('ALIGN',(2,0),(2,0),'RIGHT'),
#     ('VALIGN',(0,0),(-1,-1),'MIDDLE'),

#     # IMPORTANT FIX
#     ('LEFTPADDING',(0,0),(0,0),40),
#     ('RIGHTPADDING',(2,0),(2,0),40),
# ])

#     story.append(header)
#     story.append(Spacer(1,20))

#     # ==============================
#     # MAIN TITLE
#     # ==============================
#     title_text = f'''
#     <font name="Times-Roman">
#     Discovering {student}: A
#     <font name="Times-BoldItalic">Life</font> 
#     <font name="HindiFont">में</font>
#     <font name="Times-BoldItalic">Marks</font>  Journey
#     </font>
#     '''

#     story.append(Paragraph(title_text, title_style))

   
#     grade_number = grade.replace("grade","")

#     story.append(
#     Paragraph(
#         f"Student: {student}<br/>Grade: {grade_number}",
#         subtitle_style1
#     )
# )

#     story.append(Spacer(1,10))

#     # ==============================
#     # REPORT SECTIONS
#     # ==============================

#     for title, text in sections.items():

#         if "Academic Performance" in title:
#             story.append(Paragraph(title, heading_style))
#         elif "Interpretation" in title:
#             story.append(Paragraph(title, subheading_style))
#         else:
#             story.append(Paragraph(title, heading_style))

#         cleaned = clean_text(text)

#         lines = cleaned.split("<br/>")

#         for line in lines:

#             line = line.strip()

#             if not line:
#                 continue

#             if (
#                 "Teacher Strategies" in line
#                 or "Parent Support" in line
#                 or "Experiences Worth Exploring" in line
#             ):
#                 story.append(Paragraph(line, subheading_style))

#             else:
#                 story.append(Paragraph(line, body_style))

#         # ==============================
#         # ADD GRAPH
#         # ==============================

#         if title in figures:

#             img_path = f"generated_reports/{title}.png"

#             figures[title].savefig(
#                 img_path,
#                 bbox_inches="tight",
#                 dpi=300
#             )

#             import matplotlib.pyplot as plt
#             plt.close("all")

#             story.append(Spacer(1,5))

#             story.append(
#                 Image(img_path, width=350, height=240, hAlign='CENTER')
#             )

#     # ==============================
#     # INITIATIVE CREDIT (AFTER DISCLAIMER)
#     # ==============================

#     story.append(Spacer(1, 20))

#     story.append(
#         Paragraph(
#             'A LIFE <font name="HindiFont">में</font> MARKS initiative Project Rainbow — Led by Performance Coach: Tsuiltrim Nyima, '
#             'with contributions from GDS educators and a dedicated team: Parth, Jahnvi, Pratham, and Ruchi.',
#             credit_style
#             )
#     )

#     # ==============================
#     # BUILD PDF
#     # ==============================

#     pdf = SimpleDocTemplate(
#         file,
#         pagesize=A4
#     )

#     pdf.build(
#         story,
#         onFirstPage=draw_page_border,
#         onLaterPages=draw_page_border
#     )

#     return file