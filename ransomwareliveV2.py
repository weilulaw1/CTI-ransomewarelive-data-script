import requests
import pandas as pd

URL = "https://api-pro.ransomware.live/victims/"
API_KEY = "0b2ab9a6-febe-4fcf-9860-37c49f9c95dd"

headers = {
    "accept": "application/json",
    "X-API-KEY": API_KEY
}

def fetch_victims(filters=None):
    """Fetch victims with optional filters"""
    params = filters if filters else {}
    resp = requests.get(URL, headers=headers, params=params, timeout=30)
    if resp.status_code == 200:
        victims = resp.json().get("victims", [])
        print(f"✅ {len(victims)} victims fetched for filters: {params}")
        return victims
    else:
        print(f"❌ Error fetching victims: {resp.status_code}")
        return []

# Example: fetch all victims for year 2025 (adjust filters as needed)
filters = {
    "year": "2025"
    #"month":"01"  # you can add "group": "akira", "month": "01", etc.
}

victims_data = fetch_victims(filters)

# Prepare for Excel
all_victims = []
for v in victims_data:
    all_victims.append({
        "id": v.get("id"),
        "victim": v.get("victim"),
        "group": v.get("group"),
        "discovered": v.get("discovered"),
        "attackdate": v.get("attackdate"),
        "website": v.get("website"),
        "description": v.get("description"),
        "country": v.get("country"),
        "activity": v.get("activity"),
        "permalink": v.get("permalink"),
        "infostealer_employees": v.get("infostealer", {}).get("employees") if isinstance(v.get("infostealer"), dict) else None,
        "infostealer_users": v.get("infostealer", {}).get("users") if isinstance(v.get("infostealer"), dict) else None
    })

df = pd.DataFrame(all_victims)
df.to_excel("victims_all.xlsx", index=False, engine="openpyxl")
print(f"✅ Data saved to victims_all.xlsx, total rows: {len(df)}")
