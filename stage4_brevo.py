import requests
from config import BREVO_API_KEY, SENDER_EMAIL, SENDER_NAME

def generate_email(contact):
    first_name = contact.get("first_name", "there")
    company = contact.get("domain", "your company").replace(".com", "").replace(".io", "")
    title = contact.get("title", "")
    
    subject = f"Quick question about {company}'s growth"
    
    body = f"""Hi {first_name},

I came across {company} and was genuinely impressed by what you're building.

I'm working on AI-powered outreach automation tools that help companies like yours identify and connect with high-value prospects automatically — saving hours of manual work every week.

Given your role as {title}, I thought this might be relevant to your growth goals.

Would you be open to a quick 15-minute call this week to explore if there's a fit?

Best regards,
HM Abhishek
hmabhishek@hmabhishek.xyz
"""
    return subject, body

def send_emails(contacts):
    print(f"\n[Stage 4] Preparing to send emails to {len(contacts)} contacts")
    
    if not contacts:
        print("[Stage 4] No contacts to email!")
        return 0
    
    # Safety checkpoint
    print("\n" + "="*50)
    print("SAFETY CHECKPOINT - Review before sending")
    print("="*50)
    for i, contact in enumerate(contacts, 1):
        print(f"{i}. {contact.get('first_name')} {contact.get('last_name')} "
              f"<{contact.get('email')}> - {contact.get('domain')}")
    
    print(f"\nTotal emails to send: {len(contacts)}")
    confirm = input("\nDo you want to send these emails? (yes/no): ").strip().lower()
    
    if confirm != "yes":
        print("Email sending cancelled.")
        return 0
    
    url = "https://api.brevo.com/v3/smtp/email"
    headers = {
        "accept": "application/json",
        "api-key": BREVO_API_KEY,
        "content-type": "application/json"
    }
    
    sent = 0
    failed = 0
    
    for contact in contacts:
        subject, body = generate_email(contact)
        
        payload = {
            "sender": {
                "name": SENDER_NAME,
                "email": SENDER_EMAIL
            },
            "to": [
                {
                    "email": contact.get("email"),
                    "name": f"{contact.get('first_name','')} {contact.get('last_name','')}".strip()
                }
            ],
            "subject": subject,
            "textContent": body
        }
        
        try:
            response = requests.post(url, json=payload, headers=headers)
            response.raise_for_status()
            print(f"  ✓ Email sent to {contact.get('email')}")
            sent += 1
        
        except Exception as e:
            print(f"  ✗ Failed to send to {contact.get('email')}: {e}")
            failed += 1
    
    print(f"\n[Stage 4] Sent: {sent} | Failed: {failed}")
    return sent