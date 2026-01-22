from fastapi import FastAPI, HTTPException, UploadFile, File, Form
import shutil
import os
from .extract import extract_text
from .preprocess import clean_text
from .skills import get_skills
from .similarity import get_score

app = FastAPI(title="Resume Matcher Inference Service")


@app.post("/match")
async def match_resume(
    resume: UploadFile = File(...), 
    job_description: str = Form(...)
):
    temp_path = f"temp_{resume.filename}"
    try:
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(resume.file, buffer)
        
        raw_resume_text = extract_text(temp_path)
        
        if not raw_resume_text.strip():
            raise ValueError("Could not extract text from the provided PDF.")

        cleaned_resume = clean_text(raw_resume_text)
        cleaned_jd = clean_text(job_description)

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
    
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

@app.get("/health")
def health_check():
    return {"status": "healthy"}