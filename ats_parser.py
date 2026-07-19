import re

# Common technical skills
SKILLS = [
    "python", "java", "c", "c++", "javascript", "typescript",
    "html", "css", "react", "node", "express", "mongodb",
    "mysql", "sql", "postgresql", "firebase",
    "git", "github",
    "streamlit", "langchain", "chroma", "docker",
    "aws", "azure", "linux",
    "machine learning", "deep learning",
    "tensorflow", "pytorch",
    "numpy", "pandas",
    "rest api", "fastapi", "flask", "django"
]


def extract_skills(text):
    text = text.lower()

    found = []

    for skill in SKILLS:
        if skill in text:
            found.append(skill.title())

    return sorted(list(set(found)))


def has_email(text):
    return bool(
        re.search(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            text,
        )
    )


def has_phone(text):
    return bool(
        re.search(
            r"(\+91[- ]?)?[6-9]\d{9}",
            text,
        )
    )


def has_github(text):
    return "github.com" in text.lower()


def has_linkedin(text):
    return "linkedin.com" in text.lower()


def calculate_score(text):

    score = 0

    skills = extract_skills(text)

    score += min(len(skills) * 3, 30)

    if has_email(text):
        score += 10

    if has_phone(text):
        score += 10

    if has_linkedin(text):
        score += 10

    if has_github(text):
        score += 10

    lower = text.lower()

    if "project" in lower:
        score += 10

    if "education" in lower:
        score += 10

    if "certificate" in lower or "certification" in lower:
        score += 5

    if "experience" in lower:
        score += 5

    return min(score, 100)


# Regex patterns for each section's likely heading text (covers common
# synonyms/variants used across resume templates).
SECTION_HEADING_PATTERNS = {
    "Education": [r"education", r"academic\s+(background|qualifications?)"],
    "Experience": [
        r"(work|professional|employment)?\s*experience",
        r"work\s+history",
        r"career\s+history",
    ],
    "Projects": [r"projects?", r"personal\s+projects?"],
    "Skills": [
        r"(technical\s+)?skills",
        r"core\s+competenc(y|ies)",
        r"technical\s+proficienc(y|ies)",
    ],
    "Certifications": [
        r"certificat(e|ion)s?",
        r"licenses?(\s+&?\s*certifications?)?",
    ],
}


def _looks_like_heading(line, patterns):
    """
    A line counts as a section heading if it's short (headings are a
    few words, not full sentences) and matches one of the section's
    patterns as a whole word/phrase rather than a substring buried in
    running text.
    """
    line = line.strip()

    if not line or len(line.split()) > 5:
        return False

    for pattern in patterns:
        if re.fullmatch(rf"[\-•*#\s]*{pattern}[\s:]*", line, flags=re.IGNORECASE):
            return True

    return False


def missing_sections(text):
    lines = text.split("\n")

    missing = []

    for section, patterns in SECTION_HEADING_PATTERNS.items():
        has_heading = any(_looks_like_heading(line, patterns) for line in lines)
        if not has_heading:
            missing.append(section)

    return missing