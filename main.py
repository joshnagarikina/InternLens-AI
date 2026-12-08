from eligibility import check_eligibility
from skills import analyse_skills
print("Welcome to InternLens AI")
print("Your internship preparation assistant")

name = input("Enter your name: ")
cgpa = float(input("Enter your CGPA: "))
semester = int(input("Enter your semester: "))
branch = input("Enter your branch: ").strip().upper()
result = check_eligibility(cgpa, semester, branch)

if result:
    print("Academically eligible")
else:
    print("Academically not eligible")
skills_input = input("Enter your skills separated by commas: ")

student_skills = [
    skill.strip().lower()
    for skill in skills_input.split(",")
    if skill.strip()
]

required_skills = ["python", "sql", "git", "fastapi"]

matched, missing, percentage = analyse_skills(
    student_skills, required_skills
)

print("Matched skills:", matched)
print("Missing skills:", missing)
print(f"Skill match: {percentage:.2f}%")