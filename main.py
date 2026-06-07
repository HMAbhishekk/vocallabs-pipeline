import time
from stage1_ocean import find_lookalike_companies
from stage2_prospeo import find_decision_makers
from stage3_eazyreach import resolve_emails
from stage4_brevo import send_emails
from utils import export_to_csv, deduplicate_contacts, print_summary

def run_pipeline(seed_domain):
    start_time = time.time()
    
    print("\n" + "="*50)
    print(f"  VOCALLABS OUTREACH PIPELINE")
    print(f"  Seed Domain: {seed_domain}")
    print("="*50)
    
    # Stage 1
    domains = find_lookalike_companies(seed_domain)
    if not domains:
        print("No lookalike companies found. Exiting.")
        return
    
    # Stage 2
    contacts = find_decision_makers(domains)
    if not contacts:
        print("No decision makers found. Exiting.")
        return
    
    # Deduplicate
    contacts = deduplicate_contacts(contacts)
    
    # Stage 3
    enriched_contacts = resolve_emails(contacts)
    if not enriched_contacts:
        print("No valid emails found. Exiting.")
        return
    
    # Export to CSV
    export_to_csv(enriched_contacts)
    
    # Stage 4
    sent_count = send_emails(enriched_contacts)
    
    # Summary
    elapsed = time.time() - start_time
    print_summary(
        seed_domain=seed_domain,
        companies=len(domains),
        contacts_found=len(contacts),
        emails_resolved=len(enriched_contacts),
        emails_sent=sent_count,
        elapsed=elapsed
    )

if __name__ == "__main__":
    seed = input("Enter seed domain (e.g. stripe.com): ").strip()
    run_pipeline(seed)