import requests
from config import EAZYREACH_API_KEY

def resolve_emails(contacts):
    print(f"\n[Stage 3] Resolving emails for {len(contacts)} contacts")
    
    enriched = []
    
    for contact in contacts:
        # If email already found by Prospeo, use it
        if contact.get("email"):
            enriched.append(contact)
            print(f"  Email already found: {contact['email']}")
            continue
        
        # Try Eazyreach for LinkedIn URL
        linkedin_url = contact.get("linkedin")
        if not linkedin_url or not EAZYREACH_API_KEY or EAZYREACH_API_KEY == "your_eazyreach_key_here":
            enriched.append(contact)
            continue
        
        try:
            url = "https://api.eazyreach.app/v1/email"
            headers = {
                "Authorization": f"Bearer {EAZYREACH_API_KEY}",
                "Content-Type": "application/json"
            }
            payload = {"linkedin_url": linkedin_url}
            
            response = requests.post(url, json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()
            
            email = data.get("email", "")
            if email:
                contact["email"] = email
                print(f"  Resolved: {email}")
            
            enriched.append(contact)
        
        except Exception as e:
            print(f"  [Stage 3] Error for {contact.get('linkedin')}: {e}")
            enriched.append(contact)
    
    valid = [c for c in enriched if c.get("email")]
    print(f"[Stage 3] Contacts with valid emails: {len(valid)}")
    return valid