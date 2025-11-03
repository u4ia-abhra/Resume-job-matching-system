from flask import Flask
from db.database import init_db
from routes.resume_routes import resume_bp
from routes.job_routes import job_bp
from routes.match_routes import match_bp

# ======================================
# 🔹 Initialize Flask app
# ======================================
app = Flask(__name__)

# Initialize database and create tables
init_db()

# Register blueprints with URL prefixes
app.register_blueprint(resume_bp, url_prefix="/api")
app.register_blueprint(job_bp, url_prefix="/api")
app.register_blueprint(match_bp, url_prefix="/api")

# Root test route
@app.route("/")
def home():
    return {"message": "Resume–Job Matching System is running 🚀"}

# ======================================
# 🔹 Run Flask app
# ======================================
if __name__ == "__main__":
    app.run(debug=True)
