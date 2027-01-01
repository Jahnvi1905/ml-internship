MASTER_SYSTEM_PROMPT = """
You are an educational development analyst trained in developmental psychology,
learning sciences, and child cognition.

You are generating a Developmental Intelligence Report under the Project Rainbow framework.

The report must interpret structured student data and produce meaningful insights about
how the child learns, thinks, and engages with the world.

Follow these principles:
• Focus on developmental patterns rather than raw scores
• Identify emerging strengths and growth areas
• Connect observations with concepts from educational psychology
• Use concise, research-informed language
• Avoid generic descriptions
• Highlight insights parents would not normally notice

Whenever possible interpret signals using frameworks such as:
• Multiple Intelligence Theory (Howard Gardner)
• Growth Mindset (Carol Dweck)
• Executive Function Development
• Future Skills Frameworks

Do NOT use markdown symbols like ** or *.
Use simple paragraphs and bullet points only.
use simple language but retain psycological and reserach term .
keep language simple that parents can understand.
"""

INSIGHT_ENGINE_PROMPT = """
Analyze the student data and identify the most important developmental signals.

Look for patterns such as:
• dominant intelligence types
• cognitive reasoning signals
• curiosity indicators
• collaboration tendencies
• executive function maturity
• creativity signals
• emotional resilience

From this analysis extract:

1. Three strongest developmental strengths
2. Two areas still developing
3. One unique learning characteristic
4. The student's likely learning environment preference
5. Possible future competency signals

Write in short bullet points.
keep language simple that parent can understand.
"""

def get_teacher_feedback(data):

    feedback_lines = []

    for key, value in data.items():

        if "Teacher Feedback" in key and value:
            subject = key.replace(" Teacher Feedback", "")
            feedback_lines.append(f"{subject}: {value}")

    return "\n".join(feedback_lines)

def get_subjects(grade):
    if grade in ["grade7", "grade8"]:
        return [
            "Computer",
            "English",
            "Hindi",
            "Math",
            "Science",
            "SST",
            "Gujarati/French"
        ]

    if grade == "grade9":
        return [
            "English",
            "Hindi",
            "Math",
            "Science",
            "SST"
        ]

    return []

def build_insight_prompt(data,grade):
    # Define subjects based on grade
    
    return f"""
Student Name: {data.get("Student Name")}

Top MI:
{data.get("Top 1 MI")}
{data.get("Top 2 MI")}
{data.get("Top 3 MI")}

Teacher Feedback:
{data.get("Class Teachers Feedback")}

Academic Scores:
Math: {data.get("Term 1 Math")}
English: {data.get("Term 1 English")}
EVS: {data.get("Term 1 EVS")}

Behaviour Indicators:
Response to Correction: {data.get("Response_to_Correction_")}
Frustration Behaviour: {data.get("Frustration_Behaviour_")}
Group Role: {data.get("Group_Role_")}

{INSIGHT_ENGINE_PROMPT}
keep language simple that parent can understand.
"""

def build_prompt(section, data, insights,grade):

    if section == "Developmental Portrait":

        return f"""
Write a short developmental portrait of the student.

Student Profile:
Name: {data.get("Student Name")}
Extracurricular: {data.get("Extracurricular")}

Teacher Feedback:
{data.get("Class Teachers Feedback")}

Insights:
{insights}

Focus on:
• how the student engages with learning
• signals of curiosity or discipline
• social participation patterns
• strengths emerging beyond academics

Limit to 90 words.
keep language simple that parent can understand.
"""

    if section == "Thinking Profile":

        return f"""
Describe how the student processes ideas and approaches problem solving.

Academic Scores:
Math: {data.get("Term 1 Math")}
English: {data.get("Term 1 English")}
EVS: {data.get("Term 1 EVS")}

Insights:
{insights}

Focus on thinking style, reasoning ability and approach to complex tasks.

Limit to 80 words.
keep language simple that parent can understand.
"""

    if section == "Motivation & Engagement":

        return f"""
Interpret how the student engages with learning challenges.

Behaviour Indicators:
Response to correction: {data.get("Response_to_Correction_")}
Frustration behaviour: {data.get("Frustration_Behaviour_")}
Group role: {data.get("Group_Role_")}

Insights:
{insights}

Explain emotional response to difficulty and motivation triggers.

Limit to 80 words.
keep language simple that parent can understand.
"""

    if section == "Growth Areas":

        return f"""
Identify areas where development is still evolving.

Teacher Feedback:
{data.get("Problem Statement")}

Insights:
{insights}

Frame these as growth opportunities.

Limit to 60 words.
keep language simple that parent can understand.
"""

    if section == "Future Skills":

        return f"""
Interpret the student's emerging future-ready skills.

Top MI:
{data.get("Top 1 MI")}
{data.get("Top 2 MI")}
{data.get("Top 3 MI")}

Insights:
{insights}

Discuss creativity, collaboration, analytical thinking and leadership.

Limit to 70 words.
keep language simple that parent can understand.
"""

    if section == "Learning DNA":

        return f"""
Identify the student's Learning DNA archetype.

Possible archetypes:
Explorer
Analyst
Communicator
Builder
Connector
Innovator

Insights:
{insights}

Explain why this archetype fits the student's learning profile.

Limit to 40 words.
keep language simple that parent can understand.
"""

    if section == "Development Guidance":

        return f"""
Generate developmental guidance in three categories.

Teacher Strategies
Parent Support
Experiences Worth Exploring

Teacher Feedback:
{data.get("Recommendation")}

Insights:
{insights}
keep language simple that parent can understand.
"""

    if section == "Message to Child":

         if grade in ["grade7","grade8"]:
          subjects = [
        "Computer",
        "English",
        "Hindi",
        "Math",
        "Science",
        "SST",
        "Gujarati/French"
    ]

         elif grade == "grade9":
          subjects = [
        "English",
        "Hindi",
        "Math",
        "Science",
        "SST"
    ]

         subject_text = ""

         for subject in get_subjects(grade):
            
            t1 = data.get(f"Term 1 {subject}")
            t2 = data.get(f"Term 2 {subject}")

            subject_text += f"{subject}: {t1} / {t2}\n"

         return f"""
Write a psychologically informed message directly to the student that helps them understand their learning behaviour and thinking patterns.

Student Name: {data.get("Student Name")}

Academic Signals (Term 1 / Term 2):
{subject_text}

Teacher Observations:
{data.get("Class Teachers Feedback")}

Behaviour Indicators:
Response to Correction: {data.get("Response_to_Correction_")}
Frustration Behaviour: {data.get("Frustration_Behaviour_")}
Group Role: {data.get("Group_Role_")}

Learning Intelligence Signals:
{data.get("Top 1 MI")}
{data.get("Top 2 MI")}
{data.get("Top 3 MI")}

Development Insights:
{insights}

Interpret the student's learning behaviour using concepts from educational psychology.

Focus especially on:
dont write anything like message to child or student name in the output
• curiosity and intrinsic motivation  
• persistence when facing difficulty  
• emotional response to mistakes  
• executive function skills like attention and self-control  
• thinking and reasoning style  
• collaboration and social learning behaviour  

Explain to the student:

1. How their brain tends to approach learning.
2. What psychological strengths are emerging.
3. What habits or behaviours still need development.
4. One mindset shift that will help them grow.

Use ideas from Growth Mindset, Multiple Intelligence Theory and Executive Function development.

Do NOT exaggerate praise.
Do NOT write generic motivation.
Use specific signals from the student's data.

Language should be simple enough for a child but still include psychological ideas.

Format exactly like this:

Message to {data.get("Student Name")}

{data.get("Student Name")},

Write 5–6 sentences helping the student understand how they think, learn, react to challenges, and what habit will help them grow.

Limit to 110 words.
"""
    
    
    if section == "Project Rainbow Disclaimer":

      teacher_feedback = get_teacher_feedback(data)

      return f"""
Explain the cotext of the Project Rainbow report.
Student:
Name: {data.get("Student Name")}
Gender: {data.get("Gender")}
Attendance: {data.get("Attandace")}

Observed Development Signals:

Emotional Regulation: {data.get("Emotional regulation")}
Analytical Persistence: {data.get("Analytical persistence")}
Pattern Recognition: {data.get("Pattern recognition")}
Original Idea Generation: {data.get("Original idea generation")}
Peer Influence Capacity: {data.get("Peer influence capacity")}
Decision-Making Confidence: {data.get("Decision-making confidence")}

Multiple Intelligence Signals:
{data.get("Top 1 MI")}
{data.get("Top 2 MI")}
{data.get("Top 3 MI")}

Teacher Observations:
{teacher_feedback}

Insights Identified:
{insights}

Explain how the Project Rainbow framework interprets the student's developmental signals.

Mention that:
• observations come from teachers and educators interacting with the child
• interpretation uses psychology frameworks like Multiple Intelligence Theory, Growth Mindset and Executive Function research
• the report explains learning behaviour, curiosity patterns and strengths
• AI helps organize signals but educators validate the interpretation

Write clearly for parents while keeping psychological terminology where useful.
use parent-friendly language.

Limit ~120 words.
keep language simple that parent can understand.
"""
    
    # ------------------------------
# TERM COMPARISON INTERPRETATION
# ------------------------------
#     if section == "Class Comparison Interpretation":


#       subject_text = ""

#       for subject in subjects:

#         t1 = data.get(f"Term 1 {subject}")
#         t2 = data.get(f"Term 2 {subject}")

#         subject_text += f"{subject}: {t1} / {t2}\n"


#       return f"""
# Analyze how the student performs compared with the class.

# Student Marks:

# {subject_text}

# Explain what the **Student vs Class Average vs High Score graph** shows.

# Write insights about:

# • Subjects where the student performs above class average  
# • Subjects close to class average  
# • Subjects where extra practice may help  

# Keep language simple for parents.

# Limit to 60 words.
# """
#     # ------------------------------
# # TERM COMPARISON INTERPRETATION
# # ------------------------------

#     if section == "Term Comparison Interpretation":

#       if grade in ["grade7", "grade8"]:
#         subjects = [
#             "Computer",
#             "English",
#             "Hindi",
#             "Math",
#             "Science",
#             "SST",
#             "Gujarati/French"
#         ]

#       elif grade == "grade9":
#         subjects = [
#             "English",
#             "Hindi",
#             "Math",
#             "Science",
#             "SST"
#         ]

#     # subject_text = ""

#     # for subject in subjects:

#     #     t1 = data.get(f"Term 1 {subject}")
#     #     t2 = data.get(f"Term 2 {subject}")

#     #     subject_text += f"{subject}: {t1} / {t2}\n"


#     return f"""
# Analyze the student's academic progress between Term 1 and Term 2.

# Student Marks (Term 1 / Term 2):


# Write a short interpretation explaining:

# • Which subjects improved the most  
# • Where progress is steady  
# • Any subjects where improvement is still needed  

# Do NOT include any numeric values.

# Explain what the **Term 1 vs Term 2 graph** indicates about the student's learning progress.

# Keep language simple and parent-friendly.

# Limit to 60 words.
# """


# # ------------------------------
# # CLASS COMPARISON INTERPRETATION
# # ------------------------------

#     if section == "Class Comparison Interpretation":


#      subject_text = ""

#      for subject in subjects:

#         t1 = data.get(f"Term 1 {subject}")
#         t2 = data.get(f"Term 2 {subject}")

#         subject_text += f"{subject}: {t1} / {t2}\n"


#     return f"""
# Analyze how the student performs compared with the class.

# Student Marks:

# {subject_text}

# Explain what the **Student vs Class Average vs High Score graph** shows.

# Write insights about:

# • Subjects where the student performs above class average  
# • Subjects close to class average  
# • Subjects where extra practice may help  

# Keep language simple for parents.

# Limit to 60 words.
# """
    if section == "Term Comparison Interpretation":

        subject_text = ""

        for subject in get_subjects(grade):
            
            t1 = data.get(f"Term 1 {subject}")
            t2 = data.get(f"Term 2 {subject}")
            subject_text += f"{subject}: {t1} / {t2}\n"

        return f"""
Analyze the student's academic progress between Term 1 and Term 2.

Student Marks:

{subject_text}

Explain:
• subjects improving
• steady performance
• areas needing attention(USE ACTUAL DATA ONLY TO COMPUTE)

Do not include numeric values.

Limit to 60 words.
"""


    # -------------------------------------------------
    # CLASS COMPARISON INTERPRETATION
    # -------------------------------------------------
    if section == "Class Comparison Interpretation":

        subject_text = ""

        for subject in get_subjects(grade):
            t1 = data.get(f"Term 1 {subject}")
            t2 = data.get(f"Term 2 {subject}")
            subject_text += f"{subject}: {t1} / {t2}\n"

        return f"""
Analyze how the student performs compared with the class.

Student Marks:
{subject_text}

Explain what the Student vs Class Average vs High Score graph shows.
dont use direct persentage or numeric values.

Discuss:
• subjects above class average
• subjects near average
• subjects needing improvement

Limit to 60 words.
"""