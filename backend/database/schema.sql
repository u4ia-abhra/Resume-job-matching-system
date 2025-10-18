--  Defines tables for your Data Warehouse.
CREATE TABLE students (
    student_id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    resume_file_path TEXT
);

CREATE TABLE resumes (
    resume_id SERIAL PRIMARY KEY,
    student_id INT REFERENCES students(student_id),
    skills TEXT,
    education TEXT
);

CREATE TABLE jobs (
    job_id SERIAL PRIMARY KEY,
    title VARCHAR(100),
    skills_required TEXT,
    experience_required TEXT,
    keywords TEXT
);

CREATE TABLE matches (
    match_id SERIAL PRIMARY KEY,
    student_id INT REFERENCES students(student_id),
    job_id INT REFERENCES jobs(job_id),
    score FLOAT,
    ranked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
