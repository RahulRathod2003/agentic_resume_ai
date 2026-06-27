def extract_skills(text):
    skills_list = [
        "python", "sql", "java", "machine learning",
        "data analysis", "excel", "power bi",
        "communication", "leadership", "management"
    ]

    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    return found_skills
def extract_jd_skills(text):
    return extract_skills(text)