from flask import Blueprint, request, jsonify
from utils.pdf_parser import extract_text_from_pdf
from db.database import SessionLocal
from models.models import Job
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

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    text = extract_text_from_pdf(file_path)

    db = SessionLocal()
    job = Job(job_title=job_title, company_name=company_name, job_description=text)
    db.add(job)
    db.commit()
    db.refresh(job)
    db.close()

    return jsonify({"message": "Job uploaded successfully!", "job_id": job.job_id})

