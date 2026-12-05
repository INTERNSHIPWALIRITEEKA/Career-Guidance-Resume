from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from src.skill_extraction import extract_skills

def match_job(resume_text, job_description):
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform([resume_text, job_description])
    similarity = float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0] * 100)
    resume_skills = set(extract_skills(resume_text))
    required_skills = set(extract_skills(job_description))
    matched = sorted(resume_skills & required_skills)
    missing = sorted(required_skills - resume_skills)
    return {"similarity_percent": round(similarity, 2),
            "matched_skills": matched, "missing_skills": missing}
