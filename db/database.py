from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Database URL (with SQLite fallback)
SQLALCHEMY_DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://postgres:Akash9431@localhost:5432/resume_match_db"
)

# Extra args for SQLite
connect_args = {"check_same_thread": False} if SQLALCHEMY_DATABASE_URL.startswith("sqlite") else {}

# Engine setup
engine = create_engine(SQLALCHEMY_DATABASE_URL, echo=True, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Test connection
try:
    with engine.connect() as conn:
        print("✅ Database connection successful.")
except Exception as e:
    print("❌ Database connection failed:", e)

# Initialize tables
def init_db():
    from models.models import Resume, Job, Match
    print("📦 Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Tables created successfully.")
