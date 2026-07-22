import os
import json
import re

from google import genai

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_ai_analysis(resume_text, job_description):

    prompt = f"""
You are an expert ATS recruiter.

Compare the resume with the job description.

Return ONLY valid JSON.

Do not write markdown.
Do not use ```json.

Return exactly this structure:

{{
  "resume_rating":8,
  "confidence":85,
  "interview_probability":72,

  "resume_summary":"",

  "resume_skills":[
      "Python",
      "SQL"
  ],

  "job_skills":[
      "Python",
      "SQL",
      "Power BI"
  ],

  "strengths":[
      "",
      "",
      ""
  ],

  "weaknesses":[
      "",
      "",
      ""
  ],

  "recommendation":"",

  "suggestions":[
      "",
      "",
      ""
  ]
}}

Resume:

{resume_text}

Job Description:

{job_description}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    text = response.text.strip()

    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)

    return json.loads(text)