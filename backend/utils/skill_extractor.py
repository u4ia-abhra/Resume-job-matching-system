COMMON_SKILLS = ["python", "java", "sql", "react", "flutter", "django", "ml", "c++"]

def extract_skills(text):
    return [skill for skill in COMMON_SKILLS if skill in text.lower()]
