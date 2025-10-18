# Central connection utility for all database operations.
import psycopg2

def get_db_connection():
    return psycopg2.connect(
        host="localhost",
        database="resume_match_db",
        user="postgres",
        password="yourpassword"
    )
