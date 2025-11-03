from db.database import SessionLocal
from models.models import Resume, JobDescription

def test_connection():
    db = SessionLocal()
    try:
        print("Connected to PostgreSQL successfully!")

        resumes = db.query(Resume).all()
        jobs = db.query(JobDescription).all()

        print(f" Found {len(resumes)} resumes and {len(jobs)} job descriptions.")
    except Exception as e:
        print("Database connection failed:", e)
    finally:
        db.close()

if __name__ == "__main__":
    test_connection()
