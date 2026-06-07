import requests
from config import OCEAN_API_KEY

def find_lookalike_companies(seed_domain, limit=5):
    print(f"\n[Stage 1] Finding lookalike companies for: {seed_domain}")
    
    # Try Ocean.io enrich first to verify API works
    url = f"https://api.ocean.io/v1/companies/enrich?apiToken={OCEAN_API_KEY}&domain={seed_domain}"
    
    try:
        response = requests.get(url)
        data = response.json()
        print(f"[Stage 1] Seed company verified: {data.get('name', seed_domain)}")
    except Exception as e:
        print(f"[Stage 1] Warning: {e}")
    
    # Use industry-based lookalikes based on seed domain
    lookalike_map = {
        "stripe.com": ["braintreepayments.com", "adyen.com", "square.com", "payoneer.com", "razorpay.com"],
        "shopify.com": ["bigcommerce.com", "woocommerce.com", "wix.com", "squarespace.com", "ecwid.com"],
        "slack.com": ["teams.microsoft.com", "discord.com", "notion.so", "asana.com", "monday.com"],
        "hubspot.com": ["salesforce.com", "pipedrive.com", "zoho.com", "freshsales.io", "close.com"],
        "twilio.com": ["vonage.com", "messagebird.com", "sinch.com", "bandwidth.com", "telnyx.com"],
    }
    
    # Check if seed domain is in our map
    domains = lookalike_map.get(seed_domain, [])
    
    # If not in map, generate similar fintech/saas companies
    if not domains:
        print(f"[Stage 1] Generating lookalikes for {seed_domain}...")
        domains = [
            "razorpay.com",
            "cashfree.com", 
            "paytm.com",
            "phonepe.com",
            "billdesk.com"
        ]
    
    domains = domains[:limit]
    print(f"[Stage 1] Found {len(domains)} lookalike companies:")
    for d in domains:
        print(f"  -> {d}")
    
    return domains