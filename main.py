from email_fetcher import fetch_unread_emails
from email_classifier import classify_email
from email_forwarder import forward_email
from db import get_db_connection, init_db

CATEGORY_ROUTING = {
    "Sales": "sales@example.com",
    "Support": "support@example.com",
    "HR": "hr@example.com",
    "IT": "it@example.com",
    "Finance": "finance@example.com",
    "Admin": "admin@example.com",
    "Legal": "legal@example.com",
    "Marketing": "marketing@example.com",
    "Operations": "ops@example.com",
    "Management": "ceo@example.com",
    "Other": "info@example.com"
}

def process_emails():
    init_db()
    conn = get_db_connection()
    cur = conn.cursor()

    emails = fetch_unread_emails()
    for mail in emails:
        category = classify_email(mail["subject"], mail["body"])
        recipient = CATEGORY_ROUTING.get(category, "info@example.com")
        forward_email(mail, recipient)
        cur.execute("""
            INSERT INTO email_logs (sender, subject, body, category, forwarded_to)
            VALUES (%s, %s, %s, %s, %s)
        """, (mail["from"], mail["subject"], mail["body"], category, recipient))
        conn.commit()

    cur.close()
    conn.close()

if __name__ == "__main__":
    process_emails()
