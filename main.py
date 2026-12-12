from eligibility import check_eligibility
from skills import analyse_skills
from data import load_internships
from validation import get_valid_number, get_valid_text

print("Welcome to InternLens AI")
# Load internship data
internships = load_internships()
if not internships:
    print("No internships available.")
    raise SystemExit
# Display available internships
print("\nAvailable Internships:")

for internship in internships:
    print(
        internship["id"],
        internship["company"],
        "-",
        internship["role"]
    )

# Select an internship
while True:
    try:
        choice = int(input("\nSelect internship ID: "))

        selected = None

        for internship in internships:
            if internship["id"] == choice:
                selected = internship
                break

        if selected is not None:
            break

        print("Internship ID not found. Try again.")

    except ValueError:
        print("Please enter a numeric internship ID.")

# Collect student details
name = get_valid_text("Enter your name: ")
cgpa = get_valid_number(
    "Enter your CGPA: ", 0, 10, float
)

semester = get_valid_number(
    "Enter your semester: ", 1, 8, int
)
branch = get_valid_text(
    "Enter your branch: "
).upper()

# Check academic eligibility
result = check_eligibility(
    cgpa, semester, branch, selected
)

if result:
    print("\nAcademic eligibility: PASSED")
else:
    print("\nAcademic eligibility: FAILED")

# Collect technical skills
skills_input = input("\nEnter your skills separated by commas: ")

student_skills = [
    skill.strip().lower()
    for skill in skills_input.split(",")
    if skill.strip()
]

# Analyse skills dynamically
required_skills = selected["required_skills"]

matched, missing, percentage = analyse_skills(
    student_skills, required_skills
)

# Display final report
print("\n----- INTERNSHIP ANALYSIS -----")
print("Student:", name)
print("Company:", selected["company"])
print("Role:", selected["role"])
print("Matched skills:", matched)
print("Missing skills:", missing)
print(f"Skill match: {percentage:.2f}%")
