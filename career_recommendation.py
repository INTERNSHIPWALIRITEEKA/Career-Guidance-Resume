from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

CAREERS = {
    "Data Analyst": "data analysis python sql excel statistics pandas numpy power bi tableau data visualization",
    "Python Developer": "python programming git api automation software development sql",
    "Machine Learning Engineer": "python machine learning deep learning statistics pandas numpy scikit-learn tensorflow",
    "Business Analyst": "business analysis excel sql communication requirements project management power bi",
    "Frontend Developer": "html css javascript react git user interface web development",
    "EHS / Safety Officer": "ehs hse fire safety industrial safety risk assessment iso 45001 iso 14001 communication",
    "Accounts Executive": "accounting tally excel financial accounting taxation"
}

def recommend_careers(skills, top_n=3):
    profile = " ".join(skills)
    if not profile.strip():
        return [("Explore entry-level roles", 0.0)]
    names = list(CAREERS)
    docs = [profile] + [CAREERS[name] for name in names]
    matrix = TfidfVectorizer(ngram_range=(1, 2)).fit_transform(docs)
    scores = cosine_similarity(matrix[0:1], matrix[1:]).flatten()
    ranked = sorted(zip(names, scores), key=lambda item: item[1], reverse=True)
    return [(name, float(score)) for name, score in ranked[:top_n]]
