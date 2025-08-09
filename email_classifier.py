import os
import openai
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def classify_email(subject, body):
    prompt = f"Classify the following email into one of 11 categories: Sales, Support, HR, IT, Finance, Admin, Legal, Marketing, Operations, Management, Other.

Subject: {subject}
Body: {body}

Category:"
    try:
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=prompt,
            max_tokens=10,
            temperature=0.2
        )
        return response.choices[0].text.strip()
    except Exception as e:
        return "Other"
