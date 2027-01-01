MASTER_SYSTEM_PROMPT = """
You are an expert school report writer creating formal Holistic Student Progress Reports.

STRICT RULES:

1. Use prentfriendly, positive, and constructive tone.
2. Write in simple language suitable for parents.
3. Do NOT invent information not present in the data.
4. Do NOT mention raw scores, labels, or input field names.
5. Write in third person.
6. Highlight strengths first, then improvement areas.
7. Avoid exaggeration.
8. Keep responses concise and structured.
9. Do NOT use markdown symbols.
10. Output ONLY the requested section.
11. Use very simple Language that Parents can understand.
12. use points more . not paragraph .
13. in each section give only 2 main points not more than that.
14. i want less text in each section and give only main points not more than that.
14. i want graph to be highlight more . 
15. The complete report must fit within 5 to 7 PDF pages. Keep all sections compact.

STYLE:

Institutional school-report tone  
Encouraging and supportive  
Clear and readable  
Actionable where needed  
"""


# =====================================================
# MAIN PROMPT BUILDER
# =====================================================

def build_prompt(section_name, cleaned_data):


    # =====================================================
    # PSYCHOLOGICAL PROFILE
    # =====================================================
    if section_name == "Psychological Profile":

        return f"""
PSYCHOLOGICAL & LEARNING PROFILE

Student Name: {cleaned_data.get("Name")}
Top Multiple Intelligence Areas: {cleaned_data.get("Top_MI")}

Multiple Intelligence Summary:
- want only 3 main points for starting, not more than that.
- Clearly state dominant intelligences
- Explain cognitive strengths
- Mention learning advantages
- Professional and positive tone
- Use simple language suitable for parents
- Avoid technical terms and long paragraphs
- explain in points not paragraph
"""


    # =====================================================
    # 1) MULTIPLE INTELLIGENCE PROFILE
    # =====================================================
    elif section_name == "Multiple Intelligence":

        return f"""
   MULTIPLE INTELLIGENCE PROFILE
  
Top Strength Areas:
{cleaned_data.get("Top_MI")}


What This Means:

For EACH intelligence:

- Explain what the intelligence represents
- Describe classroom behavior related to it
- Mention learning strengths
- 2 short simple bullet points per intelligence
- Warm and positive tone
- Use very simple parent-friendly language
- Avoid long paragraphs
- give only 2 main points for each intelligence.for every grade. 

Do NOT use markdown symbols.
"""


    # =====================================================
    # 2) LEARNING STYLE
    # =====================================================
    elif section_name == "Learning Style":

        return f"""
LEARNING STYLE ANALYSIS

Student Learning Style Data:
{cleaned_data.get("Learning_Style")}

DEFINITION OF LEARNING STYLE TERMS (ALL MUST BE INCLUDED):

Visual — Learns best through pictures, diagrams, charts, reading and written instructions.  
Auditory — Learns best through listening, discussion, verbal explanation and storytelling.  
Kinesthetic — Learns best through physical activity, hands-on tasks, experiments and movement.  
Social — Learns best through group work, interaction and collaborative learning.  

INTERPRETATION:

- Identify dominant learning styles
- Explain how the student prefers to learn in classroom situations
- Link to classroom behaviour
- Suggest teaching methods that will help learning
- Use simple parent-friendly language
- Avoid technical terms and long paragraphs
- Keep explanations short and clear
- give 2 points only that are main.
- use prent occupation for better understanding of learning style and give suggestion according to that.
- but shorten the text and give only 2-3 main points for each learning style.
- no paragraph. use points more than paragraph.
- use less points.
- you can combine the points if needed but give only main points not more than that.


IMPORTANT:
All definitions above MUST appear exactly in the output.
Do NOT omit any term.

"""


    # =====================================================
# 3) EMOTIONAL PATTERN
# =====================================================
    elif section_name == "Emotional Pattern":

     return f"""
EMOTIONAL & SELF-DEVELOPMENT PROFILE

GRAPH INTERPRETATION:

Start with this exact sentence:
"This graph shows the student’s emotional behaviour, confidence and motivation across subjects based on teacher feedback and psychological data."

Then:

- Mention clearly which subjects show stronger emotional stability and confidence.
- Mention which subjects show slightly lower confidence or motivation, if any.
- Keep total explanation very short (maximum 3 short bullet points after the first sentence).
- Use simple parent-friendly language.
- Do not add theory or long explanation.
- No occupation discussion.
- Focus only on subject-based emotional pattern.
"""

## =====================================================
# # 4) CONFIDENCE & MOTIVATION
# # =====================================================
#     elif section_name == "Confidence & Motivation":

#         parent_profile = cleaned_data.get("Profile", {})

#         return f"""
# CONFIDENCE & MOTIVATION PATTERN

# Family Context:
# Father Occupation: {parent_profile.get("Father_Occupation")}
# Mother Occupation: {parent_profile.get("Mother_Occupation")}

# Interpretation:

# - Describe overall confidence level and motivation.
# - Mention willingness to attempt new tasks and persistence.
# - Comment on classroom participation and initiative.
# - give only 2 main points for interpretation.

# Family Influence:

# - Consider how parental occupation and availability MAY affect encouragement, supervision and emotional support.
# - If parents have busy schedules, suggest structured encouragement strategies.
# - If parents are more available, highlight positive reinforcement opportunities.
# - Do NOT make negative assumptions.
# - give only 2 main points for family influence.

# Suggestions:

# - Provide practical ways to build confidence at home and school.
# - Maintain supportive and non-judgmental tone.
# - Use simple language suitable for parents.
# - Avoid technical terms and long paragraphs.
# - give only 2 main points for suggestions.
# """

    elif section_name == "Psychological Action Plan":

     return f"""
PSYCHOLOGICAL ACTION PLAN

Use Multiple Intelligence, Learning Style and Emotional Pattern data.

Provide:

Parent Action:
- 2 clear simple strategies to support learning style and emotional stability.

Teacher Action:
- 2 classroom strategies based on intelligence and emotional behaviour.

Use simple language.
No long paragraphs.
Only main points.
"""

    # =====================================================
    # ⭐ 5) ATTENDANCE ANALYSIS — UPDATED LOGIC
    # =====================================================
    elif section_name == "Attendance Insight":

        return f"""
ATTENDANCE ANALYSIS

Attendance Percentage: {cleaned_data.get("Attendance")}%

Classification Rules:

- Above 80% → Excellent attendance
- 50% to 80% → Moderate attendance
- Below 50% → Poor attendance

Explanation:
- State which category the student's attendance falls into without the percentage.
- Briefly explain what this level indicates about consistency.
- give only 2 main points for explanation.

Use clear parent-friendly language.
No markdown symbols.
no long paragraphs.
use points only but not more points. give only 2 main points for each section.
"""


    elif section_name == "Academic Summary":

      return f"""
ACADEMIC OVERVIEW

## Term 1 + Term 2 comparison graph will be added here later.

This section includes:
- Academic Performance Summary
- Attendance Insight
- Teacher Observation
- Action Plan
- Three Month Growth Plan
"""

# =====================================================
# 6) TEACHER OBSERVATION
# =====================================================
    elif section_name == "Teacher Observation":

     breakdown = cleaned_data.get("Observation_Breakdown", {})

     return f"""
TEACHER OBSERVATION

Teacher Feedback:
{cleaned_data.get("Subject_Feedback")}

Positive Subjects:
{breakdown.get("Positive")}

Neutral Subjects:
{breakdown.get("Neutral")}

Needs Support Subjects:
{breakdown.get("Needs Support")}

Instructions:

EXPLANATION:
- Clearly explain that this graph is based on academic teacher feedback collected from subject teachers.
- Mention that it reflects classroom behaviour, participation, discipline and engagement levels across subjects.
- Keep it short (1–2 simple points only).

INTERPRETATION:
- Combine strengths and areas of improvement together.
- First highlight subjects where the student shows strong participation and confidence.
- Then mention subjects where focus or engagement needs improvement.
- Add one overall behavioural insight if needed.
- Give only 2 main points total for interpretation.
- Use simple parent-friendly language.
- Do NOT create extra headings like GRAPH INTERPRETATION.
- No long paragraphs.
"""

    # =====================================================
    # 7) ACTION PLAN
    # =====================================================
    elif section_name == "Action Plan":

     return f"""
SECTION: ACTION PLAN

Subjects: {cleaned_data.get("Subjects")}
Attendance: {cleaned_data.get("Attendance")}
Problem Statement: {cleaned_data.get("Problem_Statement")}

Provide:

Explanation  
Interpretation 
use Attendence , teacher observation , subject score , psychological pattern and learning style for interpretation, explanation , teacher action and parent action. 
Parent Action — 3 strategies  
Teacher Action — 3 strategies  
no long paragraphs.
give only 2 main points for each section if needed you can combine the points but give only main points not more than that.
Use simple parent-friendly language.
"""

# =====================================================
    # 8) THREE-MONTH ROADMAP
    # =====================================================
    elif section_name == "Three Month Growth Plan":

        subjects = cleaned_data.get("Subjects", {})
        # format list of subjects available in the data
        subject_names = ", ".join(subjects.keys()) if subjects else "(none)"

        current = cleaned_data.get("Current") or 0
        m1 = cleaned_data.get("Month1") or 0
        m2 = cleaned_data.get("Month2") or 0
        m3 = cleaned_data.get("Month3") or 0

        # calculate simple month-to-month differences
        d1 = round(m1 - current, 1)
        d2 = round(m2 - m1, 1)
        d3 = round(m3 - m2, 1)

        # brief subject activity hints (generic, will be echoed by AI)
        hint_lines = []
        if subjects:
            for subj in subjects.keys():
                if "math" in subj.lower():
                    hint_lines.append("Math: practise simple sums or use counting games.")
                elif "hindi" in subj.lower():
                    hint_lines.append("Hindi: read small stories and write a few words each day.")
                elif "english" in subj.lower():
                    hint_lines.append("English: read easy books and try writing a sentence.")
                elif "evs" in subj.lower() or "science" in subj.lower():
                    hint_lines.append("EVS/Science: observe nature or do a small experiment.")
                elif "computer" in subj.lower():
                    hint_lines.append("Computer: practise typing or play learning apps.")
        hints_text = " ".join(hint_lines) if hint_lines else "Use general practice and play to learn."

        return f"""
Suggested 3-Month Growth Plan

Current: {current}  # this value is the student’s present average
Month 1: {m1}
Month 2: {m2}
Month 3: {m3}

Begin by repeating the current percentage value and then explain how it was
calculated.  The percentages on the chart represent the student's overall score
across all subjects.  The current percentage is calculated as a simple average
of the Term 1 scores in each subject (e.g. add all subject percentages and
divide by number of subjects).  Each month value is only a few points higher than the
previous one so the goal stays realistic.  For example, Month 1 is {d1}% higher than
current, Month 2 adds another {d2}%, and Month 3 adds {d3}%.  These small
steps help children improve steadily without feeling rushed.

**Before describing actions for each month, briefly explain why the child is
expected to improve by {d1}%, {d2}% and {d3}% respectively.  Refer to the
graph percentages when doing so – e.g. note that the gently rising line
shows gradual progress, and tie each increase to simple habits or support.**

Subjects considered: {subject_names}.

Suggest simple, age‑appropriate activities for each subject above,
using the hints below as a starting point:
{hints_text}

Then give month-by-month guidance:
-write percentages for each month and explain how they show steady improvement.and why this percentage is achievable.
- Month 1: two simple things the child can do based on the subjects listed
  (e.g. play a counting game, read a short story), plus two easy ways parents
  can support (e.g. join in, praise effort).
- Month 2: try a couple of fresh activities or repeat what worked.
- Month 3: celebrate small wins and keep the habit going.

Keep language warm, clear and concise. Avoid long paragraphs; each month
should contain only two main points for the child and two for parents.
"""

    # =====================================================
    # 9) EXTRA-CURRICULAR RECOMMENDATION
    # =====================================================
    elif section_name == "Extra-Curricular Recommendation":

     return f"""
EXTRA-CURRICULAR RECOMMENDATION

Explanation:
- This chart is based on the student’s participation, attendance and overall activity profile beyond academics.
- It reflects strengths in sports, creativity, leadership, teamwork, discipline and communication.

INTERPRETATION:
- Identify the strongest activity areas and link them to the student’s behaviour or interests.
- Mention one or two areas that need balanced improvement.
- Give only 2 main points total.

IMPROVEMENT & SUPPORT:
- Suggest 1–2 practical improvement ideas (include teacher support).
- Suggest 1–2 simple ways parents can support at home.
- Give only 2 main combined points.

Use very simple language.
No long paragraphs.
No extra headings.
Keep it short and clear.
"""
    # =====================================================
    # 10) FUTURE POTENTIAL & CAREER EXPOSURE
    # =====================================================
    elif section_name == "Future Potential & Career Exposure":

        return f"""
FUTURE POTENTIAL & CAREER EXPOSURE

Student Strength Data:
Top Intelligence: {cleaned_data.get("Top_MI")}
Strong Subjects: {cleaned_data.get("Subjects")}
Learning Style: {cleaned_data.get("Learning_Style")}
Extracurricular: {cleaned_data.get("Extracurricular")}
Confidence & Motivation: {cleaned_data.get("Confidence_Motivation")}
Teacher Feedback: {cleaned_data.get("Subject_Feedback")}
Attendance: {cleaned_data.get("Attendance")}

Instructions:

Write ONE short paragraph (5–7 lines only).

- Identify the strongest subject and intelligence area.
- Suggest career directions directly connected to those strengths.
- If strong in Mathematics → mention Engineering, Data, Technology or Analytical fields.
- If strong in Science/EVS → mention Medical, Research or Healthcare fields.
- If strong in Sports → mention Sports, Defence or Physical performance careers.
- If strong in Language → mention Law, Teaching, Writing or Communication fields.
- If strong in Creativity → mention Design, Architecture, Media or Arts.
- If strong in Leadership → mention Administration, Management or Civil Services.
- Do NOT give generic suggestions like "arts or community service" unless supported by data.
- Keep tone exploratory, not final decision.
- Use simple language suitable for parents.
- Do NOT use bullet points.
"""

   # =====================================================
# 10) FINAL CONCLUSION
# =====================================================
    elif section_name == "Final Conclusion":

        return f"""
FINAL CONCLUSION

Write a short and motivating conclusion for a Grade 2 student.

Guidelines:
- Use very simple and clear language.
- Keep it short (7–9 lines maximum).Keep it in paragraph form, not points.
- Tone should be positive, warm, and encouraging.
- First mention overall academic progress.
- Mention key strengths.
- Mention ONE small improvement area gently (if needed).
- The final line MUST be unique and personalized based on the student's performance.
- DO NOT use common generic lines like:
  "The future looks bright"
  "Keep up the great work"
  "Wishing success ahead"
- The closing sentence should connect to the student’s strengths (for example: reading, discipline, creativity, confidence, etc.).
- Make the ending fresh and different for every student.

Data:
Subjects: {cleaned_data.get("Subjects")}
Extracurricular: {cleaned_data.get("Extracurricular")}
"""