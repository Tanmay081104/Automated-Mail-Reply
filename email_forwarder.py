def forward_email(mail, recipient):
    print(f"Forwarding to {recipient}:
Subject: {mail['subject']}
Body: {mail['body']}")
