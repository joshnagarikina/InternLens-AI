from eligibility import check_eligibility
from skills import analyse_skills
from validation import get_valid_number, get_valid_text

internship = {
    "min_cgpa": 7.5,
    "min_semester": 5,
    "branches": ["CSE", "IT"]
}


def test_eligible_student():
    assert check_eligibility(8.1, 6, "CSE", internship) == True


def test_low_cgpa():
    assert check_eligibility(6.5, 6, "CSE", internship) == False


def test_low_semester():
    assert check_eligibility(8.5, 4, "CSE", internship) == False


def test_invalid_branch():
    assert check_eligibility(9.0, 6, "ECE", internship) == False


def test_boundary_values():
    assert check_eligibility(7.5, 5, "IT", internship) == True
    
def test_partial_skill_match():
    student = ["python", "git"]
    required = ["python", "git", "sql", "fastapi"]

    matched, missing, percentage = analyse_skills(
        student, required
    )

    assert matched == ["python", "git"]
    assert missing == ["sql", "fastapi"]
    assert percentage == 50


def test_full_skill_match():
    student = ["python", "sql"]
    required = ["python", "sql"]

    matched, missing, percentage = analyse_skills(
        student, required
    )

    assert percentage == 100
    assert missing == []


def test_no_skill_match():
    student = ["java"]
    required = ["python", "sql"]

    matched, missing, percentage = analyse_skills(
        student, required
    )

    assert percentage == 0
    assert matched == []


def test_empty_required_skills():
    matched, missing, percentage = analyse_skills(
        ["python"], []
    )

    assert percentage == 100
    assert missing == []
    
def test_cgpa_validation(monkeypatch):
    inputs = iter(["abc", "15", "-2", "8.1"])

    monkeypatch.setattr(
        "builtins.input", lambda prompt: next(inputs)
    )

    result = get_valid_number(
        "Enter CGPA: ", 0, 10, float
    )

    assert result == 8.1


def test_text_validation(monkeypatch):
    inputs = iter(["", "   ", "Joshna"])

    monkeypatch.setattr(
        "builtins.input", lambda prompt: next(inputs)
    )

    result = get_valid_text("Enter name: ")

    assert result == "Joshna"