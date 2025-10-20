from flask import Blueprint, request, jsonify, current_app
from models.job_model import add_job, get_all_jobs
from utils.resume_parser import parse_resume
import os

job_routes = Blueprint("job_routes", __name__)

@job_routes.route("/upload", methods=["POST"])
def upload_job_description():
    if "job_pdf" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["job_pdf"]
    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    upload_path = os.path.join("uploads/jobs", file.filename)
    file.save(upload_path)

    try:
        job_text = parse_resume(upload_path)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    # Use filename as title (you can parse a title later)
    title = os.path.splitext(file.filename)[0]
    add_job(title, job_text)

    return jsonify({"message": f"Job '{title}' uploaded successfully!"})
