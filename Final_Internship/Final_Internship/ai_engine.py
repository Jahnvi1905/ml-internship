# import os
# from dotenv import load_dotenv
# from openai import OpenAI

# from prompts import build_prompt, MASTER_SYSTEM_PROMPT, build_insight_prompt

# load_dotenv()

# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# def generate_text(prompt):

#     response = client.chat.completions.create(
#         model="gpt-4o-mini",
#         messages=[
#             {"role": "system", "content": MASTER_SYSTEM_PROMPT},
#             {"role": "user", "content": prompt}
#         ],
#         temperature=0.3,
#         max_tokens=max_tokens,
#         timeout=60
#     )

#     return response.choices[0].message.content.strip()

# def generate_section(section_name, data):

#     insights = generate_text(build_insight_prompt(data))
#     prompt = build_prompt(section_name, data,insights)

#     if not prompt:
#         return ""

#     response = client.chat.completions.create(
#         model="gpt-4o-mini",
#         messages=[
#             {"role": "system", "content": MASTER_SYSTEM_PROMPT},
#             {"role": "user", "content": prompt}
#         ],
#         temperature=0.3,
#         max_tokens=400
#     )

#     return response.choices[0].message.content.strip()

import os
from dotenv import load_dotenv
from openai import OpenAI

from prompts import build_prompt, MASTER_SYSTEM_PROMPT, build_insight_prompt

load_dotenv()

client = OpenAI(api_key=os.getenv(os.getenv("OPENAI_API_KEY", "")))


def generate_text(prompt, max_tokens=300):

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": MASTER_SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=max_tokens,
        timeout=60
    )

    return response.choices[0].message.content.strip()


# -------- Generate Insights ONCE --------

def generate_insights(data):

    prompt = build_insight_prompt(data,grade=data.get("Grade"))

    return generate_text(prompt, 300)


# -------- Generate Section --------

def generate_section(section_name, data, insights,grade):

    prompt = build_prompt(section_name, data, insights,grade)

    if not prompt:
        return ""

    return generate_text(prompt, 400)
