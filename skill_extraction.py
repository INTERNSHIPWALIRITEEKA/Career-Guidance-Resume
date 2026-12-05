import re
from src.text_preprocessing import clean_text

SKILLS = [
    "python", "java", "c++", "sql", "excel", "power bi", "tableau",
    "machine learning", "deep learning", "natural language processing", "nlp",
    "data analysis", "data visualization", "pandas", "numpy", "scikit-learn",
    "tensorflow", "pytorch", "statistics", "communication", "leadership",
    "project management", "html", "css", "javascript", "react", "git",
    "linux", "aws", "azure", "docker", "accounting", "tally", "autocad",
    "fire safety", "industrial safety", "ehs", "hse", "risk assessment",
    "iso 45001", "iso 14001", "neBosh".lower()
]

SECTION_PATTERNS = {
    "education": r"(education|academic background|qualification)",
    "experience": r"(experience|employment|work history)",
    "projects": r"(projects|project experience)",
    "certifications": r"(certifications|certificates|licenses)"
}

def extract_skills(text):
    normalized = clean_text(text)
    found = []
    for skill in SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(skill.lower()) + r"(?![a-z0-9])"
        if re.search(pattern, normalized):
            found.append(skill)
    return sorted(set(found))

def extract_sections(text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    result = {}
    for name, pattern in SECTION_PATTERNS.items():
        matches = [line for line in lines if re.search(pattern, line, re.I)]
        result[name] = matches[:5]
    return result

def extract_email(text):
    match = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
    return match.group(0) if match else "Not detected"
