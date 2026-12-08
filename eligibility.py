def check_eligibility(cgpa, semester, branch):
   if cgpa>=8.0 and (branch=="CSE" or branch == "IT"):
    return True
   else:
     return False