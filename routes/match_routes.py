from flask import Blueprint, jsonify
from db.database import SessionLocal
from models.models import Resume, Job, Match
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

match_bp = Blueprint("match_bp", __name__)

# ==========================================================
# 🔹 Utility function: Generate matches (can be imported)
# ==========================================================
def generate_matches():
    """Utility function to generate matches without calling the API route."""
    db = SessionLocal()

    resumes = db.query(Resume).all()
    jobs = db.query(Job).all()

    if not resumes or not jobs:
        db.close()
        return "No resumes or jobs found!"

    # --- Step 1: TF-IDF similarity ---
    resume_texts = [r.resume_text for r in resumes]
    job_texts = [j.job_description for j in jobs]
    all_texts = resume_texts + job_texts

    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform(all_texts)
    resume_vecs = vectors[:len(resume_texts)]
    job_vecs = vectors[len(resume_texts):]
    sim_matrix = cosine_similarity(resume_vecs, job_vecs)

    # Clear old matches
    db.query(Match).delete()

    # --- Step 2: Weighted scoring ---
    edu_order = {"High School": 1, "Bachelor": 2, "Master": 3, "PhD": 4}

    for i, resume in enumerate(resumes):
        for j, job in enumerate(jobs):
            text_similarity = float(sim_matrix[i][j])
            resume_skills = set([s.strip().lower() for s in (resume.skills or "").split(",")])
            job_skills = set([s.strip().lower() for s in (job.required_skills or "").split(",")])
            skill_match = len(resume_skills & job_skills) / len(job_skills) if job_skills else 0

            r_edu = edu_order.get(resume.education_level, 0)
            j_edu = edu_order.get(job.required_education, 0)
            education_match = 1.0 if r_edu >= j_edu else 0.5 if r_edu > 0 else 0.0

            if resume.years_of_experience and job.required_experience:
                diff = abs(resume.years_of_experience - job.required_experience)
                experience_match = max(0, 1 - (diff / max(job.required_experience, 1)))
            else:
                experience_match = 0.5

            total_score = (
                (text_similarity * 0.3)
                + (skill_match * 0.4)
                + (education_match * 0.15)
                + (experience_match * 0.15)
            )

            db.add(Match(
                resume_id=resume.resume_id,
                job_id=job.job_id,
                match_score=round(total_score * 100, 2)
            ))

    db.commit()
    db.close()
    return "Matches generated successfully."


# ==========================================================
# 🔹 Route 1: Generate weighted matches between resumes & jobs
# ==========================================================
@match_bp.route("/match", methods=["POST"])
def match_resumes_to_jobs():
    try:
        message = generate_matches()  # Use the function directly
        return jsonify({"message": message})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ==========================================================
# 🔹 Route 2: Get top 10 job matches for a specific resume
# ==========================================================
@match_bp.route("/matches/top/<int:resume_id>", methods=["GET"])
def get_top_matches(resume_id):
    db = SessionLocal()
    matches = (
        db.query(Match)
        .filter(Match.resume_id == resume_id)
        .order_by(Match.match_score.desc())
        .limit(10)
        .all()
    )

    if not matches:
        db.close()
        return jsonify({"message": "No matches found for this resume ID."}), 404

    results = [
        {
            "job_id": m.job.job_id,
            "job_title": m.job.job_title,
            "company_name": m.job.company_name,
            "match_score": m.match_score
        }
        for m in matches
    ]
    db.close()
    return jsonify(results)
