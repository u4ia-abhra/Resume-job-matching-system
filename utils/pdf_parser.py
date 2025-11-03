import re
from PyPDF2 import PdfReader


# ============================================================
# 🔹 Common function: extract raw text from any PDF
# ============================================================
def extract_text_from_pdf(file_path):
    """Extract plain text from PDF."""
    text = ""
    with open(file_path, "rb") as f:
        reader = PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() or ""
    return text.strip()


# ============================================================
# 🔹 Resume Parser — extract candidate data
# ============================================================
def parse_resume_data(file_path):
    """Extract structured data (skills, education, experience) from a resume PDF."""
    text = extract_text_from_pdf(file_path).lower()

    # --- 1. Skills extraction (simple keyword match) ---
    skill_keywords = [
        "python", "java", "sql", "react", "javascript", "aws", "machine learning",
        "deep learning", "data analysis", "docker", "kubernetes", "html", "css",
        "tableau", "power bi", "c++", "project management", "marketing", "seo"
    ]
    found_skills = [skill for skill in skill_keywords if skill in text]

    # --- 2. Education level detection ---
    if "phd" in text:
        education = "PhD"
    elif "master" in text or "m.sc" in text:
        education = "Master"
    elif "bachelor" in text or "b.sc" in text:
        education = "Bachelor"
    elif "high school" in text or "secondary" in text:
        education = "High School"
    else:
        education = "Unknown"

    # --- 3. Experience detection ---
    exp_match = re.search(r"(\d+(?:\.\d+)?)\s*(?:years|yrs)", text)
    years_of_experience = float(exp_match.group(1)) if exp_match else 0.0

    return {
        "skills": ", ".join(found_skills),
        "education_level": education,
        "years_of_experience": years_of_experience
    }


# ============================================================
# 🔹 Job Parser — extract job requirements
# ============================================================
def parse_job_data(file_path):
    """Extract structured data (skills, education, experience) from a job PDF."""
    text = extract_text_from_pdf(file_path).lower()

    # --- 1. Required skills ---
    skill_keywords = [
        "python", "java", "react", "javascript", "aws", "docker",
        "kubernetes", "sql", "machine learning", "data analysis",
        "tableau", "c++", "marketing", "seo", "agile", "scrum"
    ]
    found_skills = [skill for skill in skill_keywords if skill in text]

    # --- 2. Required education ---
    if "phd" in text:
        required_education = "PhD"
    elif "master" in text or "m.sc" in text:
        required_education = "Master"
    elif "bachelor" in text or "b.sc" in text:
        required_education = "Bachelor"
    elif "high school" in text:
        required_education = "High School"
    else:
        required_education = "Unknown"

    # --- 3. Required experience ---
    exp_match = re.search(r"(\d+(?:\.\d+)?)\s*(?:years|yrs)", text)
    required_experience = float(exp_match.group(1)) if exp_match else 0.0

    return {
        "required_skills": ", ".join(found_skills),
        "required_education": required_education,
        "required_experience": required_experience
    }
