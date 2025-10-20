from sqlalchemy import Column, Integer, String, Text, Float
from db.database import Base

# Table for storing parsed resume data
class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    email = Column(String(100))
    skills = Column(Text)
    experience = Column(Text)
    education = Column(Text)

# Table for storing job descriptions
class JobDescription(Base):
    __tablename__ = "job_descriptions"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100))
    company = Column(String(100))
    description = Column(Text)
    requirements = Column(Text)
    score = Column(Float, default=0.0)
