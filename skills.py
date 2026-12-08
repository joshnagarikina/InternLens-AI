def analyse_skills(student_skills, required_skills):
    matched = []
    missing = []

    for skill in required_skills:
        if skill in student_skills:
            matched.append(skill)
        else:
            missing.append(skill)

    if len(required_skills) > 0:
        percentage = (len(matched) / len(required_skills)) * 100
    else:
        percentage = 100

    return matched, missing, percentage