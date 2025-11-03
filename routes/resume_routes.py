from flask import Blueprint, request, jsonify
from utils.pdf_parser import extract_text_from_pdf, parse_resume_data  # include parser
from db.database import SessionLocal
from models.models import Resume
from routes.match_routes import generate_matches
import os

resume_bp = Blueprint("resume_bp", __name__)
UPLOAD_FOLDER = "uploads/resumes"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@resume_bp.route("/upload_resume", methods=["POST"])
def upload_resume():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]

    # Save uploaded PDF
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    # --- Extract text and structured data from the PDF ---
    text = extract_text_from_pdf(file_path)
    parsed_data = parse_resume_data(file_path)

    candidate_name = parsed_data.get("name", "Unknown Candidate")
    email = parsed_data.get("email", "not_provided@example.com")
    skills = parsed_data.get("skills", "")
    education_level = parsed_data.get("education_level", "Unknown")
    years_of_experience = parsed_data.get("years_of_experience", 0.0)

    # --- Store in the database ---
    db = SessionLocal()
    resume = Resume(
        candidate_name=candidate_name,
        email=email,
        resume_text=text,
        skills=skills,
        education_level=education_level,
        years_of_experience=years_of_experience
    )
    db.add(resume)
    db.commit()
    db.refresh(resume)

    # Optionally trigger matching automatically
    try:
        generate_matches()
    except Exception as e:
        print(f"⚠️ Error generating matches automatically: {e}")

    db.close()

    # --- Response ---
    return jsonify({
        "message": "Resume uploaded successfully!",
        "resume_id": resume.resume_id,
        "candidate_name": candidate_name,
        "email": email,
        "skills": skills,
        "education_level": education_level,
        "years_of_experience": years_of_experience
    })
