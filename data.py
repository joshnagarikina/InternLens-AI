import json

def load_internships():
    with open("internships.json", "r") as file:
        internships = json.load(file)

    return internships

internships = load_internships()
print(internships)