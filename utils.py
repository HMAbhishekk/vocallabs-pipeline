import csv
from datetime import datetime

def deduplicate_contacts(contacts):
    print("\n[Dedup] Removing duplicate contacts...")
    seen_emails = set()
    seen_names = set()
    unique = []
    
    for contact in contacts:
        email = contact.get("email", "")
        name = f"{contact.get('first_name','')} {contact.get('last_name','')}".strip()
        
        if email and email in seen_emails:
            print(f"  Duplicate email skipped: {email}")
            continue
        
        if name and name in seen_names:
            print(f"  Duplicate name skipped: {name}")
            continue
        
        if email:
            seen_emails.add(email)
        if name:
            seen_names.add(name)
        
        unique.append(contact)
    
    removed = len(contacts) - len(unique)
    print(f"[Dedup] {removed} duplicates removed. {len(unique)} unique contacts remaining.")
    return unique


def export_to_csv(contacts):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"outreach_results_{timestamp}.csv"
    
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            fieldnames = [
                'first_name', 'last_name', 'email',
                'title', 'domain', 'linkedin'
            ]
            writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction='ignore')
            writer.writeheader()
            writer.writerows(contacts)
        print(f"\n[CSV] Results exported to: {filename}")
    except Exception as e:
        print(f"\n[CSV] Export failed: {e}")


def print_summary(seed_domain, companies, contacts_found, 
                  emails_resolved, emails_sent, elapsed):
    
    success_rate = (emails_sent / contacts_found * 100) if contacts_found > 0 else 0
    minutes = int(elapsed // 60)
    seconds = int(elapsed % 60)
    
    print("\n")
    print("╔══════════════════════════════════════╗")
    print("║       PIPELINE SUMMARY REPORT        ║")
    print("╠══════════════════════════════════════╣")
    print(f"║  Seed Domain    : {seed_domain:<20}║")
    print(f"║  Companies Found: {companies:<20}║")
    print(f"║  Contacts Found : {contacts_found:<20}║")
    print(f"║  Emails Resolved: {emails_resolved:<20}║")
    print(f"║  Emails Sent    : {emails_sent:<20}║")
    print(f"║  Success Rate   : {success_rate:<19.1f}%║")
    print(f"║  Time Taken     : {minutes}m {seconds}s{'':<16}║")
    print("╚══════════════════════════════════════╝")