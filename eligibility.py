def check_eligibility(cgpa, semester, branch, internship):

    cgpa_check = cgpa >= internship["min_cgpa"]

    semester_check = semester >= internship["min_semester"]

    branch_check = branch in internship["branches"]

    return cgpa_check and semester_check and branch_check