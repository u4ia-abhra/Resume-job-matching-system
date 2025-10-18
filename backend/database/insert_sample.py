# Populate jobs table with sample job descriptions.
from backend.database.db_connection import get_db_connection

def insert_jobs():
    conn = get_db_connection()
    cur = conn.cursor()
    jobs = [
        ("Software Engineer", "Python, SQL, APIs", "0-2 years", "Backend, Django, REST"),
        ("Frontend Developer", "React, HTML, CSS, JS", "0-1 years", "UI, UX, JavaScript"),
    ]
    cur.executemany("INSERT INTO jobs (title, skills_required, experience_required, keywords) VALUES (%s, %s, %s, %s)", jobs)
    conn.commit()
    cur.close()
    conn.close()
