# Clean and structure the text into useful info (skills, education, etc.).
import re
from backend.utils.skill_extractor import extract_skills
from backend.utils.text_cleaner import clean_text

def transform_resume_text(raw_text):
    cleaned_text = clean_text(raw_text)
    skills = extract_skills(cleaned_text)
    # Simple regex example for education/experience
    education = re.findall(r"(B\.Tech|M\.Tech|BSc|MSc|BE|ME)", cleaned_text)
    return {
        "skills": skills,
        "education": education,
        "raw_text": cleaned_text
    }
