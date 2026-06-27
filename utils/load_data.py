import pandas as pd
from preprocess import clean_resume
from parser import extract_skills, extract_jd_skills
from scoring import calculate_score

df = pd.read_csv("../datasets/Resume.csv")

sample_resume = df["Resume_str"][0]

print("ORIGINAL TEXT:")
print(sample_resume[:500])

print("\n" + "="*50 + "\n")

cleaned_text = clean_resume(sample_resume)

print("CLEANED TEXT:")
print(cleaned_text[:500])
skills = extract_skills(cleaned_text)

print("\nEXTRACTED SKILLS:")
print(skills)
with open("../job_description.txt", "r") as file:
    jd_text = file.read()

cleaned_jd = clean_resume(jd_text)
jd_skills = extract_jd_skills(cleaned_jd)

print("\nJOB DESCRIPTION SKILLS:")
print(jd_skills)
matched_skills, missing_skills, ats_score = calculate_score(skills, jd_skills)

print("\nMATCHED SKILLS:")
print(matched_skills)

print("\nMISSING SKILLS:")
print(missing_skills)

print("\nATS SCORE:")
print(f"{ats_score:.2f}%")