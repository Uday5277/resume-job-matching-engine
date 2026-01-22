from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .preprocess import clean_text
from .skills import get_skills
from .similarity import get_score

app = FastAPI(title="Resume Matcher Inference Service")


class MatchRequest(BaseModel):
    resume_text: str = Field(..., min_length=10, description="Raw text from resume")
    job_description: str = Field(..., min_length=10, description="Job description text")

class MatchResponse(BaseModel):
    similarity_score: float
    matched_skills: list[str]
    missing_skills: list[str]
    resume_skills: list[str]
    job_skills: list[str]



@app.post("/match", response_model=MatchResponse)
async def match_resume(request: MatchRequest):
    try:
        
        cleaned_resume = clean_text(request.resume_text)
        cleaned_jd = clean_text(request.job_description)

       
        resume_skills = get_skills(cleaned_resume)
        jd_skills = get_skills(cleaned_jd)

        matched = list(resume_skills.intersection(jd_skills))
        missing = list(jd_skills - resume_skills)
        
        score = get_score(cleaned_resume, cleaned_jd, resume_skills, jd_skills)

        return {
            "similarity_score": score,
            "matched_skills": matched,
            "missing_skills": missing,
            "resume_skills": list(resume_skills),
            "job_skills": list(jd_skills)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Inference Error: {str(e)}")

@app.get("/health")
def health_check():
    return {"status": "healthy"}