from flask import Flask
from main import process_emails
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

@app.route("/unread", methods=["GET"])
def get_unread():
    process_emails()
    return {"status": "Processed unread emails"}

if __name__ == "__main__":
    app.run(port=int(os.getenv("ROHM_APP_PORT", 4000)))
