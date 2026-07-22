import re


SECTION_HEADINGS = [
    "summary",
    "professional summary",
    "objective",
    "education",
    "skills",
    "technical skills",
    "projects",
    "experience",
    "work experience",
    "internships",
    "certifications",
    "achievements",
    "languages"
]


def extract_section(text, section_names):

    lines = text.split("\n")

    capture = False

    collected = []

    for line in lines:

        current = line.strip()

        lower = current.lower()

        if lower in section_names:
            capture = True
            continue

        if capture:

            if lower in SECTION_HEADINGS:
                break

            collected.append(current)

    return "\n".join(collected).strip()


def parse_resume(text):

    parsed = {}

    lines = [x.strip() for x in text.split("\n") if x.strip()]

    # ---------------------------
    # Basic Details
    # ---------------------------

    parsed["name"] = lines[0] if lines else ""

    email = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    parsed["email"] = email[0] if email else ""

    phone = re.findall(
        r"(?:\+91[- ]?)?[6-9]\d{9}",
        text
    )

    parsed["phone"] = phone[0] if phone else ""

    linkedin = re.findall(
        r"https?://(?:www\.)?linkedin\.com/[^\s]+",
        text
    )

    parsed["linkedin"] = linkedin[0] if linkedin else ""

    github = re.findall(
        r"https?://(?:www\.)?github\.com/[^\s]+",
        text
    )

    parsed["github"] = github[0] if github else ""

    # ---------------------------
    # Sections
    # ---------------------------

    parsed["summary"] = extract_section(
        text,
        ["summary", "professional summary", "objective"]
    )

    parsed["education"] = extract_section(
        text,
        ["education"]
    )

    parsed["skills"] = extract_section(
        text,
        ["skills", "technical skills"]
    )

    parsed["projects"] = extract_section(
        text,
        ["projects"]
    )

    parsed["experience"] = extract_section(
        text,
        ["experience", "work experience", "internships"]
    )

    parsed["certifications"] = extract_section(
        text,
        ["certifications"]
    )

    # ---------------------------
    # AI Text
    # ---------------------------

    parsed["full_text"] = text

    parsed["combined_profile"] = f"""
Name:
{parsed['name']}

Summary:
{parsed['summary']}

Education:
{parsed['education']}

Skills:
{parsed['skills']}

Projects:
{parsed['projects']}

Experience:
{parsed['experience']}

Certifications:
{parsed['certifications']}
"""

    return parsed
    