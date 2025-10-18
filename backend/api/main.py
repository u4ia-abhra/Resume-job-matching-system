# User interface for resume upload and job recommendations.
from fastapi import FastAPI, UploadFile
from backend.etl.extract import extract_text_from_pdf
from backend.etl.transform import transform_resume_text
from backend.etl.load import load_to_database
from backend.mining.rank_jobs import rank_jobs_for_student

app = FastAPI()

@app.post("/upload-resume/{student_id}")
async def upload_resume(student_id: int, file: UploadFile):
    file_path = f"temp/{file.filename}"
    with open(file_path, "wb") as f:
        f.write(await file.read())

    raw_text = extract_text_from_pdf(file_path)
    transformed = transform_resume_text(raw_text)
    load_to_database(student_id, transformed)
    rank_jobs_for_student(student_id, transformed["raw_text"])
    return {"message": "Resume processed successfully!"}
