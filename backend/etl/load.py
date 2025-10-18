# Store extracted and transformed data into PostgreSQL tables.
from backend.database.db_connection import get_db_connection

def load_to_database(student_id, transformed_data):
    conn = get_db_connection()
    cur = conn.cursor()
    query = """
    INSERT INTO resumes (student_id, skills, education)
    VALUES (%s, %s, %s)
    """
    cur.execute(query, (student_id, ', '.join(transformed_data["skills"]), ', '.join(transformed_data["education"])))
    conn.commit()
    cur.close()
    conn.close()
