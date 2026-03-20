import requests
from pprint import pprint
from src.get_fhir_resource import get_headers, BASE_URL

print("=== Category 4: Prefix Search ===")
print("Query: Patient?birthdate=gt2019-04-10")
print()

url = f"{BASE_URL}/Patient"
params = {"birthdate": "gt2019-04-10"}

response = requests.get(url=url, headers=get_headers(), params=params)
print("URL:", response.url)
print("Status:", response.status_code)
print()

data = response.json()
if "issue" in data:
    print("OperationOutcome - server may not support this prefix:")
    for issue in data["issue"]:
        print(f"  Severity   : {issue.get('severity')}")
        print(f"  Diagnostics: {issue.get('diagnostics', 'N/A')}")
elif "entry" in data:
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