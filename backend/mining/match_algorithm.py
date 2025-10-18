# Compute similarity score between resume and job description.
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def compute_similarity(resume_text, job_text):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([resume_text, job_text])
    sim = cosine_similarity(vectors[0], vectors[1])[0][0]
    return round(sim, 3)
