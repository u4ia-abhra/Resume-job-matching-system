from flask import Flask, jsonify
from db.database import init_db, SessionLocal
from routes.resume_routes import resume_bp
from routes.job_routes import job_bp
from routes.match_routes import match_bp
from models.models import Resume, Job, Match
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)
init_db()

app.register_blueprint(resume_bp, url_prefix="/api")
app.register_blueprint(job_bp, url_prefix="/api")
app.register_blueprint(match_bp, url_prefix="/api")


@app.route('/api/match', methods=['POST'])
def match_resumes_to_jobs():
    db = SessionLocal()
    try:
        resumes = db.query(Resume).all()
        jobs = db.query(Job).all()

        if not resumes or not jobs:
            return jsonify({"error": "No resumes or jobs found!"}), 400

        resume_texts = [r.resume_text for r in resumes]
        job_texts = [j.job_description for j in jobs]
        all_texts = resume_texts + job_texts

        vectorizer = TfidfVectorizer(stop_words='english')
        vectors = vectorizer.fit_transform(all_texts)

        resume_vecs = vectors[:len(resume_texts)]
        job_vecs = vectors[len(resume_texts):]

        sim_matrix = cosine_similarity(resume_vecs, job_vecs)

        for i, r in enumerate(resumes):
            for j, job in enumerate(jobs):
                match = Match(
                    resume_id=r.resume_id,
                    job_id=job.job_id,
                    match_score=float(sim_matrix[i][j])
                )
                db.add(match)
        db.commit()

        return jsonify({"message": "Matching completed successfully!"})
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)})
    finally:
        db.close()

if __name__ == "__main__":
    app.run(debug=True)
