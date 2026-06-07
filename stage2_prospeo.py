import requests
import time
from config import PROSPEO_API_KEY

def find_decision_makers(domains):
    print(f"\n[Stage 2] Finding decision makers for {len(domains)} companies")
    
    all_contacts = []
    
    for domain in domains:
        print(f"  Searching: {domain}")
        
        url = "https://api.prospeo.io/search-person"
        headers = {
            "Content-Type": "application/json",
            "X-KEY": PROSPEO_API_KEY
        }
        payload = {
            "page": 1,
            "filters": {
                "company": {
                    "websites": {
                        "include": [domain]
                    }
                },
                "person_seniority": {
                    "include": [
                        "C-Suite",
                        "Director",
                        "Founder/Owner"
                    ]
                }
            }
        }
        
        try:
            response = requests.post(url, json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()
            
            if data.get("error"):
                print(f"  API Error: {data.get('error_code')} - {data.get('filter_error','')}")
                time.sleep(2)
                continue
            
            results = data.get("results", [])
            print(f"  Found {len(results)} results for {domain}")
            
            for item in results[:3]:
                person = item.get("person", {})
                all_contacts.append({
                    "domain": domain,
                    "person_id": person.get("person_id", ""),
                    "first_name": person.get("first_name", ""),
                    "last_name": person.get("last_name", ""),
                    "title": person.get("job_title", ""),
                    "linkedin": person.get("linkedin_url", ""),
                    "email": ""
                })
                print(f"    Found: {person.get('first_name')} {person.get('last_name')} - {person.get('job_title')}")
            
            time.sleep(2)
        
        except Exception as e:
            print(f"  [Stage 2] Error for {domain}: {e}")
            if hasattr(e, 'response') and e.response is not None:
                print(f"  Response: {e.response.text}")
            time.sleep(3)
            continue
    
    # Enrich emails
    if all_contacts:
        print(f"\n  Enriching emails for {len(all_contacts)} contacts...")
        all_contacts = enrich_emails(all_contacts)
    
    print(f"[Stage 2] Total decision makers found: {len(all_contacts)}")
    return all_contacts

def enrich_emails(contacts):
    enriched = []
    for contact in contacts:
        person_id = contact.get("person_id")
        if not person_id:
            enriched.append(contact)
            continue
        
        url = "https://api.prospeo.io/enrich-person"
        headers = {
            "Content-Type": "application/json",
            "X-KEY": PROSPEO_API_KEY
        }
        payload = {
            "data": {
                "person_id": person_id
            }
        }
        
        try:
            response = requests.post(url, json=payload, headers=headers)
            data = response.json()
            
            if not data.get("error"):
                person = data.get("person", {})
                email_data = person.get("email", {})
                email = email_data.get("email", "") if isinstance(email_data, dict) else ""
                if email:
                    contact["email"] = email
                    print(f"    Email found: {email}")
            else:
                print(f"    Enrich error: {data.get('error_code')}")
            
            time.sleep(1)
        
        except Exception as e:
            print(f"    Enrich error: {e}")
        
        enriched.append(contact)
    
    return enriched