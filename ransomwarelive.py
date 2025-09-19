import requests
import pandas as pd

BASE_URL = "https://api.ransomware.live/v2"
YEAR = 2025

def fetch_victims(year, month):
    """Fetch victims for a specific year and month."""
    url = f"{BASE_URL}/victims/{year}/{month}"
    try:
        response = requests.get(url, timeout=30)
        if response.status_code == 200:
            return response.json()  # List of victim dicts
        else:
            print(f"❌ Error {response.status_code} for {year}-{month}")
            return []
    except Exception as e:
        print(f"❌ Exception fetching {year}-{month}: {e}")
        return []

def safe_get(d, key):
    """Return d[key] or None if missing."""
    return d.get(key) if isinstance(d, dict) else None

all_victims = []

for month in range(1, 10):
    data = fetch_victims(YEAR, month)
    for victim in data:
        all_victims.append({
            "victim": safe_get(victim, "victim"),
            "group": safe_get(victim, "group"),
            "attackdate": safe_get(victim, "attackdate"),
            "country": safe_get(victim, "country"),
            "description": safe_get(victim, "description"),
            "infostealer_employees": safe_get(safe_get(victim, "infostealer"), "employees"),
            "infostealer_users": safe_get(safe_get(victim, "infostealer"), "users"),
            "press": safe_get(victim, "press"),
            "website": safe_get(victim, "website"),
            "post_url": safe_get(victim, "post_url"),
            "id": safe_get(victim, "id"),
            "permalink": safe_get(victim, "permalink"),
            "activity": safe_get(victim,"activity")
        })
    print(f"✅ {len(data)} victims fetched for {YEAR}-{month}")

# Convert to DataFrame
df = pd.DataFrame(all_victims)

# Optionally truncate descriptions for Excel
df['description'] = df['description'].apply(lambda x: x[:500] if isinstance(x, str) else x)

# Save to Excel
output_file = f"victims_{YEAR}.xlsx"
df.to_excel(output_file, index=False, engine='openpyxl')
print(f"✅ Data saved to {output_file}")
