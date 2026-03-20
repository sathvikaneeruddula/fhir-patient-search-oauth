import requests
from pprint import pprint
from src.get_fhir_resource import get_headers, BASE_URL

print("=== Category 3: Modifier Search ===")
print("Query: Patient?name:contains=Gay")
print()

url = f"{BASE_URL}/Patient"
params = {"name:contains": "Gaylord"}

response = requests.get(url=url, headers=get_headers(), params=params)
print("URL:", response.url)
print("Status:", response.status_code)
print()

data = response.json()
if "entry" in data:
    print(f"Total patients found: {data.get('total', len(data['entry']))}")
    print()
    for item in data["entry"]:
        r = item["resource"]
        given = r["name"][0].get("given", ["N/A"])[0]
        family = r["name"][0].get("family", "N/A")
        print(f"  ID      : {r['id']}")
        print(f"  Name    : {given} {family}")
        print(f"  Gender  : {r.get('gender', 'N/A')}")
        print(f"  DOB     : {r.get('birthDate', 'N/A')}")
        print()
else:
    print("No entries returned.")
    pprint(data)