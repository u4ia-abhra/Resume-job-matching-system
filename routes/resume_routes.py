# routes/resume_routes.py
from flask import Blueprint, request, jsonify
from utils.pdf_parser import extract_text_from_pdf
from db.database import SessionLocal
from models.models import Resume
import os

resume_bp = Blueprint("resume_bp", __name__)
UPLOAD_FOLDER = "uploads/resumes"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@resume_bp.route("/upload_resume", methods=["POST"])
def upload_resume():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    candidate_name = request.form.get("candidate_name")
    email = request.form.get("email")

    if not candidate_name or not email:
        return jsonify({"error": "Candidate name and email required"}), 400

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    text = extract_text_from_pdf(file_path)

    db = SessionLocal()
    resume = Resume(candidate_name=candidate_name, email=email, resume_text=text)
    db.add(resume)
    db.commit()
    db.refresh(resume)
    db.close()

    return jsonify({"message": "Resume uploaded successfully!", "resume_id": resume.resume_id})
