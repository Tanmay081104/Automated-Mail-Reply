import imaplib
import email
from email.header import decode_header
import os
from dotenv import load_dotenv

load_dotenv()

def fetch_unread_emails():
    USERNAME = os.getenv("GMAIL_USERNAME")
    PASSWORD = os.getenv("GMAIL_APP_PASSWORD")

    imap = imaplib.IMAP4_SSL("imap.gmail.com")
    imap.login(USERNAME, PASSWORD)
    imap.select("INBOX")

    status, messages = imap.search(None, 'UNSEEN')
    email_ids = messages[0].split()
    emails = []

    for email_id in email_ids:
        res, msg = imap.fetch(email_id, "(RFC822)")
        for response in msg:
            if isinstance(response, tuple):
                msg = email.message_from_bytes(response[1])
                subject, encoding = decode_header(msg["Subject"])[0]
                if isinstance(subject, bytes):
                    subject = subject.decode(encoding if encoding else "utf-8", errors="replace")
                from_ = msg.get("From")
                body = ""
                if msg.is_multipart():
                    for part in msg.walk():
                        content_type = part.get_content_type()
                        if content_type == "text/plain" and "attachment" not in str(part.get("Content-Disposition")):
                            body = part.get_payload(decode=True).decode(errors="replace")
                            break
                else:
                    body = msg.get_payload(decode=True).decode(errors="replace")
                emails.append({"from": from_, "subject": subject, "body": body})
    imap.close()
    imap.logout()
    return emails
