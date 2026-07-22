from flask import Flask, render_template, request
import os

from dotenv import load_dotenv
load_dotenv()

from utils.pdf_reader import extract_text
from utils.ats import calculate_ats_score
from utils.skills import (
    extract_skills,
    calculate_skill_match
)
from utils.suggestions import generate_suggestions
from utils.gemini_ai import generate_ai_analysis

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    resume = request.files.get("resume")
    job_description = request.form.get("job_description", "")

    if resume is None or resume.filename == "":
        return "Please upload a PDF Resume."

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        resume.filename
    )

    resume.save(filepath)

    # -------------------------------
    # Resume Extraction
    # -------------------------------

    resume_text = extract_text(filepath)

    # -------------------------------
    # ATS Score
    # -------------------------------

    ats_score = calculate_ats_score(
        resume_text,
        job_description
    )
    resume_words = len(resume_text.split())
    resume_sections_found = 0

    sections = [
        "education",
        "experience",
        "projects",
        "skills",
        "certifications",
        "summary",
        "technical skills"
    ]

    for section in sections:
        if section.lower() in resume_text.lower():
            resume_sections_found += 1

    keyword_density = round(
        len(set(job_description.lower().split()) &
            set(resume_text.lower().split()))
        /
        max(len(set(job_description.lower().split())), 1)
        * 100,
        2
    )

    resume_quality = round(
        (
            ats_score * 0.6 +
            (resume_sections_found / 7) * 40
        ),
        2
    )

    # -------------------------------
    # Skill Matching
    # -------------------------------

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    matched_skills, missing_skills, skill_percentage = calculate_skill_match(
        resume_skills,
        job_skills
    )

    # -------------------------------
    # Suggestions
    # -------------------------------

    suggestions = generate_suggestions(
        ats_score,
        missing_skills,
        resume_text
    )

    # -------------------------------
    # Gemini AI
    # -------------------------------

    ai = generate_ai_analysis(
        resume_text,
        job_description
    )

    return render_template(

        "result.html",

        ats_score=round(ats_score, 2),

        matched_skills=matched_skills,

        missing_skills=missing_skills,

        skill_percentage=round(skill_percentage, 2),

        suggestions=suggestions,

        resume_text=resume_text,

        job_description=job_description,

        resume_words=resume_words,

        resume_sections_found=resume_sections_found,

        keyword_density=keyword_density,

        resume_quality=resume_quality,

        # ---------- AI ----------

        ai_summary=ai.get("summary", ""),

        ai_strengths=ai.get("strengths", []),

        ai_weaknesses=ai.get("weaknesses", []),

        ai_missing_skills=ai.get("missing_skills", []),

        ai_recommendation=ai.get("recommendation", ""),

        ai_confidence=ai.get("confidence", 0),

        ai_resume_rating=ai.get("resume_rating", 0),

        ai_interview_probability=ai.get(
            "interview_probability",
            0
        )
    )


if __name__ == "__main__":
    app.run(debug=True)