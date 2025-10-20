from flask import Flask
from routes.job_routes import job_routes
from routes.resume_routes import resume_routes
from db.database import init_db
import os

app = Flask(__name__)

# Upload folders
app.config["UPLOAD_FOLDER"] = "uploads"
os.makedirs("uploads/resumes", exist_ok=True)
os.makedirs("uploads/jobs", exist_ok=True)

# Register blueprints
app.register_blueprint(job_routes, url_prefix="/api/jobs")
app.register_blueprint(resume_routes, url_prefix="/api/resumes")

# Initialize DB
init_db()

if __name__ == "__main__":
    app.run(debug=True)
