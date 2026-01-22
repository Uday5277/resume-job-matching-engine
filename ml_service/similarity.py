from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def get_score(resume_text, job_text, resume_skills, job_skills):

    vectorizer = TfidfVectorizer(ngram_range=(1, 2))
    vectors = vectorizer.fit_transform([resume_text, job_text])
    semantic_score = float(cosine_similarity(vectors[0:1], vectors[1:2])[0][0])
    
    if not job_skills:
        keyword_score = 0
    else:
        matched_count = len(resume_skills.intersection(job_skills))
        keyword_score = matched_count / len(job_skills)
    
    final_score = (keyword_score * 0.7) + (semantic_score * 0.3)
    
    return round(final_score, 2)