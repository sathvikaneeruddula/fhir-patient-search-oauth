import requests
from pprint import pprint
from src.get_fhir_resource import get_headers, BASE_URL

print("=== Category 7: Reverse Chaining (_has) ===")
print("Query: Practitioner?_has:Patient:general-practitioner:birthdate=gt2010-04-11")
print("Finds Practitioners referenced by Patients born after 1990")
print()

url = f"{BASE_URL}/Practitioner"
params = {"_has:Patient:general-practitioner:birthdate": "gt2010-04-11"}

response = requests.get(url=url, headers=get_headers(), params=params)
print("URL:", response.url)
print("Status:", response.status_code)
print()

data = response.json()
if "issue" in data:
    print("OperationOutcome - _has may be unsupported:")
    for issue in data["issue"]:
        print(f"  Severity   : {issue.get('severity')}")
        print(f"  Diagnostics: {issue.get('diagnostics', 'N/A')}")
elif "entry" in data:
    print(f"Total practitioners found: {data.get('total', len(data['entry']))}")
    print()
    for item in data["entry"]:
        r = item["resource"]
        name = r.get("name", [{}])[0]
        given = name.get("given", ["N/A"])[0]
        family = name.get("family", "N/A")
        print(f"  ID      : {r.get('id')}")
        print(f"  Name    : {given} {family}")
        print()
else:
    print(f"Total: {data.get('total', 0)}")
    print("No entries returned. Server does not appear to support _has.")
    pprint(data)