import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("ROHM_DB_HOST"),
        database=os.getenv("ROHM_DB_NAME"),
        user=os.getenv("ROHM_DB_USERNAME"),
        password=os.getenv("ROHM_DB_PASSWORD"),
        port=os.getenv("ROHM_DB_PORT")
    )

def init_db():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS email_logs (
            id SERIAL PRIMARY KEY,
            sender TEXT,
            subject TEXT,
            body TEXT,
            category VARCHAR(50),
            forwarded_to TEXT,
            received_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)
    conn.commit()
    cur.close()
    conn.close()
