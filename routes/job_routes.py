from flask import Blueprint, request, jsonify
from utils.pdf_parser import extract_text_from_pdf, parse_job_data  # ✅ Updated import
from db.database import SessionLocal
from models.models import Job
from routes.match_routes import generate_matches
import os

job_bp = Blueprint("job_bp", __name__)
UPLOAD_FOLDER = "uploads/jobs"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@job_bp.route("/upload_job", methods=["POST"])
def upload_job():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    job_title = request.form.get("job_title")
    company_name = request.form.get("company_name")

    if not job_title or not company_name:
        return jsonify({"error": "Job title and company name required"}), 400

    # ✅ Save PDF to uploads/jobs folder
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    # ✅ Extract structured data from the job PDF
    try:
        parsed_data = parse_job_data(file_path)
        job_description = extract_text_from_pdf(file_path)
    except Exception as e:
        return jsonify({"error": f"Failed to parse job description: {str(e)}"}), 500

    # ✅ Store in the database
    db = SessionLocal()
    job = Job(
        job_title=job_title,
        company_name=company_name,
        job_description=job_description,
        required_skills=parsed_data.get("required_skills"),
        required_education=parsed_data.get("required_education"),
        required_experience=parsed_data.get("required_experience"),
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    # ✅ Automatically re-run matching after new job upload
    try:
        generate_matches()
    except Exception as e:
        print(f"⚠️ Error generating matches: {e}")

    db.close()

    return jsonify({
        "message": "Job uploaded successfully!",
        "job_id": job.job_id,
        "job_title": job.job_title,
        "company_name": job.company_name,
        "required_skills": job.required_skills,
        "required_education": job.required_education,
        "required_experience": job.required_experience
    })
