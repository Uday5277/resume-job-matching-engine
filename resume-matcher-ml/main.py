from extract import extract_text
from preprocess import clean_text
from skills import get_skills
from similarity import get_score

def run_matcher(pdf_path, job_description):
    
    raw_resume = extract_text(pdf_path)
    
    
    clean_resume = clean_text(raw_resume)
    clean_job = clean_text(job_description)
    
    
    resume_skills = get_skills(clean_resume)
    job_skills = get_skills(clean_job)
    
    matched = resume_skills.intersection(job_skills)
    missing = job_skills - resume_skills
    
   
    score = get_score(clean_resume, clean_job, resume_skills, job_skills)
    
    
    print("\n--- RESUME MATCHING RESULT ---")
    print(f"Similarity Score: {score}")
    print(f"Matched Skills: {list(matched)}")
    print(f"Missing Skills: {list(missing)}")
    print("------------------------------\n")

if __name__ == "__main__":
    test_job = "Looking for a Python developer with experience in Docker, Redis, and PostgreSQL."
    run_matcher("sample_data/resume.pdf", test_job)