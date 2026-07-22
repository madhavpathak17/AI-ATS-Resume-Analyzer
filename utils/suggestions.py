# ==========================================
# ResumeIQ AI - AI Suggestions Engine
# ==========================================

def generate_suggestions(ats_score, missing_skills, resume_text):

    suggestions = []

    resume = resume_text.lower()

    # ATS Score Based Suggestions
    if ats_score >= 85:
        suggestions.append(
            "Excellent ATS compatibility. Your resume already matches most job requirements."
        )

    elif ats_score >= 70:
        suggestions.append(
            "Good ATS score. A few improvements can significantly increase your chances."
        )

    elif ats_score >= 50:
        suggestions.append(
            "Your resume matches only part of the job description. Consider improving the missing areas."
        )

    else:
        suggestions.append(
            "Low ATS score. Your resume requires major improvements for this job role."
        )

    # Missing Skills
    if len(missing_skills) > 0:

        skill_string = ", ".join(missing_skills)

        suggestions.append(
            f"Add or demonstrate experience with: {skill_string}."
        )

    # Resume Sections
    if "project" not in resume:
        suggestions.append(
            "Add a Projects section showcasing real-world work."
        )

    if "experience" not in resume:
        suggestions.append(
            "Include an Experience section if you have internships, freelance work, or practical training."
        )

    if "education" not in resume:
        suggestions.append(
            "Add your Education section."
        )

    if "skill" not in resume:
        suggestions.append(
            "Create a dedicated Skills section."
        )

    if "certification" not in resume:
        suggestions.append(
            "Include certifications relevant to the role."
        )

    # Achievement Check
    achievement_words = [
        "%",
        "improved",
        "increased",
        "reduced",
        "developed",
        "built",
        "created",
        "optimized",
        "implemented"
    ]

    found = False

    for word in achievement_words:

        if word in resume:
            found = True
            break

    if not found:
        suggestions.append(
            "Add measurable achievements using numbers and action verbs."
        )

    return suggestions