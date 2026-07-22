import re
from utils.skills_database import SKILLS_DATABASE


def clean_text(text):
    """
    Convert text to lowercase and remove extra symbols.
    """
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text


def extract_skills(text):
    """
    Extract all skills found in the text using the skills database.
    """
    if not text:
        return []

    text = clean_text(text)

    found_skills = set()

    for skill in SKILLS_DATABASE:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"

        if re.search(pattern, text):
            found_skills.add(skill.title())

    return sorted(found_skills)


def calculate_skill_match(resume_skills, job_skills):
    """
    Compare resume skills with job description skills.
    """

    resume_set = set([s.lower() for s in resume_skills])
    job_set = set([s.lower() for s in job_skills])

    if len(job_set) == 0:
        return (
            sorted(list(resume_set)),
            [],
            100
        )

    matched = sorted(list(resume_set.intersection(job_set)))
    missing = sorted(list(job_set - resume_set))

    percentage = round((len(matched) / len(job_set)) * 100)

    return (
        [x.title() for x in matched],
        [x.title() for x in missing],
        percentage
    )