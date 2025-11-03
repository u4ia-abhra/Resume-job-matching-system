from sqlalchemy import Column, Integer, String, Text, Float, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Resume(Base):
    __tablename__ = "resumes"

    resume_id = Column(Integer, primary_key=True, index=True)
    candidate_name = Column(String(100))
    email = Column(String(100))
    resume_text = Column(Text)
    skills = Column(Text)
    education_level = Column(String(100))
    years_of_experience = Column(Float)

    matches = relationship("Match", back_populates="resume")


class Job(Base):
    __tablename__ = "jobs"

    job_id = Column(Integer, primary_key=True, index=True)
    job_title = Column(String(100))
    company_name = Column(String(100))
    job_description = Column(Text)
    required_skills = Column(Text)
    required_education = Column(String(100))
    required_experience = Column(Float)

    matches = relationship("Match", back_populates="job")


class Match(Base):
    __tablename__ = "matches"

    match_id = Column(Integer, primary_key=True, index=True)
    resume_id = Column(Integer, ForeignKey("resumes.resume_id"))
    job_id = Column(Integer, ForeignKey("jobs.job_id"))
    match_score = Column(Float)

    resume = relationship("Resume", back_populates="matches")
    job = relationship("Job", back_populates="matches")
