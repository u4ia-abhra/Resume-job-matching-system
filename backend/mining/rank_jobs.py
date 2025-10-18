# Rank job descriptions for each student and store top results.
from backend.database.db_connection import get_db_connection
from backend.mining.match_algorithm import compute_similarity

def rank_jobs_for_student(student_id, resume_text):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT job_id, skills_required, keywords FROM jobs")
    jobs = cur.fetchall()

    results = []
    for job_id, skills, keywords in jobs:
        job_text = f"{skills} {keywords}"
        score = compute_similarity(resume_text, job_text)
        results.append((student_id, job_id, score))

    # Store results
    cur.executemany("INSERT INTO matches (student_id, job_id, score) VALUES (%s, %s, %s)", results)
    conn.commit()
    cur.close()
    conn.close()
