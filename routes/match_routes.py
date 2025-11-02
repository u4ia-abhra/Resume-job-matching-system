# routes/match_routes.py
from flask import Blueprint, jsonify
from db.database import SessionLocal
from models.models import Resume, Job, Match
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

match_bp = Blueprint("match_bp", __name__)

@match_bp.route("/match", methods=["POST"])
def match_resumes_to_jobs():
    try:
        db = SessionLocal()

        # Fetch resumes and jobs from DB
        resumes = db.query(Resume).all()
        jobs = db.query(Job).all()

        if not resumes or not jobs:
            return jsonify({"error": "No resumes or jobs found!"}), 400

        resume_texts = [r.resume_text for r in resumes]
        job_texts = [j.job_description for j in jobs]
        all_texts = resume_texts + job_texts

        # TF-IDF vectorization + cosine similarity
        vectorizer = TfidfVectorizer(stop_words='english')
        vectors = vectorizer.fit_transform(all_texts)
        resume_vecs = vectors[:len(resume_texts)]
        job_vecs = vectors[len(resume_texts):]

        sim_matrix = cosine_similarity(resume_vecs, job_vecs)

        # Store matches in DB
        for i, r in enumerate(resumes):
            for j, job in enumerate(jobs):
                db.add(Match(
                    resume_id=r.resume_id,
                    job_id=job.job_id,
                    match_score=float(sim_matrix[i][j])
                ))

        db.commit()
        db.close()
        return jsonify({"message": "Matching completed successfully!"})

    except Exception as e:
        return jsonify({"error": str(e)})
