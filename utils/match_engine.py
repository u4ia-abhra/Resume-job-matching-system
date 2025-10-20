from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

def match_resume_to_jobs(resume_text, jobs):
    resume_emb = model.encode(resume_text, convert_to_tensor=True)
    results = []
    for job in jobs:
        score = util.cos_sim(resume_emb, model.encode(job["description"], convert_to_tensor=True))
        results.append({"job_title": job["title"], "match_score": round(float(score), 3)})
    return sorted(results, key=lambda x: x["match_score"], reverse=True)
