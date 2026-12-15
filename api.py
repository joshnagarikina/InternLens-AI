from fastapi import FastAPI, HTTPException
from data import load_internships
app = FastAPI(title="InternLens AI")


@app.get("/")
def home():
    return {
        "message": "Welcome to InternLens AI",
        "status": "running"
    }
@app.get("/internships")
def get_internships():
    internships = load_internships()

    return {
        "total": len(internships),
        "internships": internships
    } 
@app.get("/internships/{internship_id}")
def get_internship(internship_id: int):

    internships = load_internships()

    for internship in internships:
        if internship["id"] == internship_id:
            return internship

    raise HTTPException(
    status_code=404,
    detail="Internship not found"
    )