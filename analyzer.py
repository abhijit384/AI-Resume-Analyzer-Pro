import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def analyze_resume(resume_text):

    prompt = f"""
You are an ATS Resume Analyzer.

Analyze the resume below.

Return ONLY valid JSON.

Use this exact format:

{{
    "ats_score":85,

    "summary":"",

    "strengths":[
        "",
        "",
        ""
    ],

    "missing_skills":[
        "",
        ""
    ],

    "suggestions":[
        "",
        "",
        ""
    ],

    "technologies":[
        "",
        "",
        ""
    ],

    "interview_questions":[
        "",
        "",
        "",
        "",
        ""
    ]
}}

Resume:

{resume_text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    text = response.text

    # Remove markdown if Gemini wraps JSON in ```json
    text = text.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(text)

    except Exception:
        return {
            "ats_score": 0,
            "summary": "Unable to parse AI response.",
            "strengths": [],
            "missing_skills": [],
            "suggestions": [text],
            "technologies": [],
            "interview_questions": []
        }