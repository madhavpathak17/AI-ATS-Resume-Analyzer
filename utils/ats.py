import re

SECTION_KEYWORDS = [
    "education",
    "experience",
    "project",
    "projects",
    "skills",
    "technical skills",
    "certifications",
    "summary"
]


def count_sections(resume_text):
    resume = resume_text.lower()

    found = 0

    for section in SECTION_KEYWORDS:
        if section in resume:
            found += 1

    return found


def calculate_ats_score(resume_text, job_description):

    resume = resume_text.lower()
    jd = job_description.lower()

    # --------------------------
    # Resume Word Count
    # --------------------------

    resume_words = len(resume.split())

    if resume_words >= 500:
        length_score = 100
    elif resume_words >= 350:
        length_score = 85
    elif resume_words >= 250:
        length_score = 70
    else:
        length_score = 50

    # --------------------------
    # Keyword Match
    # --------------------------

    jd_words = set(re.findall(r"\b[a-zA-Z+#.]+\b", jd))

    resume_words_set = set(
        re.findall(r"\b[a-zA-Z+#.]+\b", resume)
    )

    if len(jd_words) == 0:
        keyword_score = 0
    else:
        keyword_score = (
            len(jd_words & resume_words_set)
            /
            len(jd_words)
        ) * 100

    # --------------------------
    # Section Score
    # --------------------------

    section_count = count_sections(resume)

    section_score = (
        section_count / len(SECTION_KEYWORDS)
    ) * 100

    # --------------------------
    # Contact Info
    # --------------------------

    contact_score = 0

    if "@" in resume:
        contact_score += 50

    if re.search(r"\d{10}", resume):
        contact_score += 50

    # --------------------------
    # Final Weighted Score
    # --------------------------

    ats = (

        keyword_score * 0.50 +

        length_score * 0.20 +

        section_score * 0.20 +

        contact_score * 0.10

    )

    return round(min(ats, 100), 2)