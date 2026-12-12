import json
from pathlib import Path

def load_internships():
    path = Path(__file__).parent / "internships.json"

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Internship data file not found.")
        return []

    except json.JSONDecodeError:
        print("Internship data contains invalid JSON.")
        return []