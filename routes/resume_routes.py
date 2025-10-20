from flask import Blueprint, request, jsonify
from models.job_model import get_all_jobs
from utils.match_engine import match_resume_to_jobs
from utils.resume_parser import parse_resume
import os

resume_routes = Blueprint("resume_routes", __name__)

@resume_routes.route("/upload", methods=["POST"])
def upload_resume():
    if "resume" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["resume"]
    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    upload_path = os.path.join("uploads/resumes", file.filename)
    file.save(upload_path)

    try:
        resume_text = parse_resume(upload_path)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    jobs = get_all_jobs()
    job_list = [{"title": job["title"], "description": job["description"]} for job in jobs]
    results = match_resume_to_jobs(resume_text, job_list)

    return jsonify(results[:10])  # top 10 matches
