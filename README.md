# SP26_B581_Week_9 - FHIR Search Assignment

## Code Structure

I organized this project using separate Python scripts, one for each search
category. All scripts live inside the `src/` package and share common utilities
from `get_fhir_resource.py`, which provides the `get_headers()` function and
`BASE_URL` used in every request.

- `search_1.py` - Basic resource-specific search
- `search_2.py` - Common parameter search
- `search_3.py` - Modifier search
- `search_4.py` - Prefix search
- `search_5.py` - Multi-parameter search
- `search_6.py` - Chaining search
- `search_7.py` - Reverse chaining search

---

## Part 1: Search Implementation Summary

### Category 1: Basic Resource-Specific Search

**Category Name:** Basic Resource-Specific Search

**Exact URL:**
`https://in-info-web20.luddy.indianapolis.iu.edu/apis/default/fhir/Patient?birthdate=1968-02-15`

**Why this query belongs to this category:**
I used `birthdate` as the search parameter because it is a Patient-specific
parameter - it only works on the Patient resource and is not shared across
all FHIR resource types. This makes it a clear example of a resource-specific
search.

**Outcome:** The query returned results - 2 matching patients were found.

**Interpretation:** The server successfully filtered patients by their exact
birthdate. I displayed the patient ID, name, gender, and date of birth for
each result.
```
Total patients found: 2

  ID      : 9d035c87-7743-45cd-a765-71c8e24e55ca
  Name    : Emily Gaylord
  Gender  : female
  DOB     : 1968-02-15

  ID      : 9d03d79e-5710-43b9-ad55-b770c66236b1
  Name    : Donald Mayert
  Gender  : male
  DOB     : 1968-02-15
```
![Image1 Output](Images/Image1.png)
---

### Category 2: Common Parameter Search

**Category Name:** Common Parameter Search

**Exact URL:**
`https://in-info-web20.luddy.indianapolis.iu.edu/apis/default/fhir/Patient?_lastUpdated=2026-01-19&_count=5`

**Why this query belongs to this category:**
I used `_lastUpdated` because it is a common FHIR parameter that applies to
all resource types, not just Patient. I intentionally did not use a prefix
here to keep this search focused on demonstrating the common parameter and
to avoid overlapping with Category 4 where prefixes are required.

**Outcome:** The query returned results - 5 patients displayed out of 109 total.

**Interpretation:** The server correctly returned patients that were last
updated on January 19, 2026. I displayed patient ID, name, gender, date of
birth, and the last updated timestamp.
```
Total patients found: 5

  ID          : 9d035657-dbd0-4aab-a466-5b51aa73ac38
  Name        : Charles Abbott
  Gender      : male
  DOB         : 1980-12-16
  Last Updated: 2026-01-19T21:37:36+00:00

  ID          : 9d035658-51c6-4121-8cbc-15f11aa6e454
  Name        : Eric Bartoletti
  Gender      : male
  DOB         : 1981-08-03
  Last Updated: 2026-01-19T21:37:36+00:00
```
![Image2 Output](Images/Image2.png)
---

### Category 3: Modifier Search

**Category Name:** Modifier Search

**Exact URL:**
`https://in-info-web20.luddy.indianapolis.iu.edu/apis/default/fhir/Patient?name%3Acontains=Gaylord`

**Why this query belongs to this category:**
I applied the `:contains` modifier to the `name` parameter. This tells the
server to return any patient whose name includes the substring "Gaylord",
rather than requiring an exact match. I chose "Gaylord" as the search value
because I had already seen this name appear in previous API results, making
it a realistic test value.

**Outcome:** The query returned results - 28 matching patients were found.

**Interpretation:** The server correctly applied the `:contains` modifier and
returned all patients with "Gaylord" anywhere in their name. I displayed
patient ID, name, gender, and date of birth.
```
Total patients found: 28

  ID      : 9d035a3e-d000-4b0b-9e22-13bc3d1de45b
  Name    : Karen Gaylord
  Gender  : female
  DOB     : 1963-02-14

  ID      : 9d035c87-7743-45cd-a765-71c8e24e55ca
  Name    : Emily Gaylord
  Gender  : female
  DOB     : 1968-02-15
```
![Image3 Output](Images/Image3.png)
---

### Category 4: Prefix Search

**Category Name:** Prefix Search

**Exact URL:**
`https://in-info-web20.luddy.indianapolis.iu.edu/apis/default/fhir/Patient?birthdate=gt2019-04-10`

**Why this query belongs to this category:**
I applied the `gt` (greater than) prefix to the `birthdate` parameter. Prefixes
like `gt`, `lt`, `ge`, and `le` are used with ordered data types such as dates
and numbers. This query asks the server to return all patients born after
April 10, 2019.

**Outcome:** The query returned results - 508 matching patients were found.

**Interpretation:** The server correctly applied the `gt` prefix and filtered
patients by birthdate. I displayed patient ID, name, gender, and date of birth.
```
Total patients found: 508

  ID      : 9d035902-3e44-4e57-9b29-ef535bb3fc14
  Name    : Matthew Gutkowski
  Gender  : male
  DOB     : 2021-10-24

  ID      : 9d035910-c7fc-4031-b36c-5ea4b74340ec
  Name    : Raymond Powlowski
  Gender  : male
  DOB     : 2023-03-19
```
![Image4 Output](Images/Image4.png)
---

### Category 5: Multi-Parameter Search

**Category Name:** Multi-Parameter Search

**Exact URL:**
`https://in-info-web20.luddy.indianapolis.iu.edu/apis/default/fhir/Patient?gender=female&birthdate=lt1972-08-01`

**Why this query belongs to this category:**
I combined two search parameters in a single request: `gender=female` and
`birthdate=lt1972-08-01`. Both conditions must be true at the same time for
a patient to show up in the results. This demonstrates how multiple parameters
work together in one query.

**Outcome:** The query returned results - 2475 matching patients were found.

**Interpretation:** The server correctly applied both filters together and
returned only female patients born before August 1, 1972. I displayed patient
ID, name, gender, and date of birth.
```
Total patients found: 2475

  ID      : 9d035918-b974-4996-b35f-4b913d70f9fd
  Name    : Katherine Schroeder
  Gender  : female
  DOB     : 1951-10-26

  ID      : 9d03591c-04e3-4cbd-9c60-6ebe1ff3bb47
  Name    : Debra Beahan
  Gender  : female
  DOB     : 1971-11-15
```
![Image5 Output](Images/Image5.png)
---

### Category 6: Chaining Search

**Category Name:** Chaining Search

**Exact URL:**
`https://in-info-web20.luddy.indianapolis.iu.edu/apis/default/fhir/Patient?general-practitioner.name=Smith`

**HTTP Status Code:** 200

**Why this query belongs to this category:**
I attempted to filter Patients by the name of their linked Practitioner using
chaining. Chaining uses dot notation to filter a resource based on a field from
a related resource. In this case, I wanted to find Patients whose general
practitioner has the name "Smith".

**Outcome:** Zero matches returned - the server appears not to support chaining.

**Response Body:**
```
{
  "meta": {"lastUpdated": "2026-03-24T23:13:48"},
  "resourceType": "Bundle",
  "type": "collection",
  "total": 0,
  "link": [
    {
      "relation": "self",
      "url": "https://in-info-web20.luddy.indianapolis.iu.edu/apis/default/fhir/Patient"
    }
  ]
}
```

**Why I believe this search is unsupported:**
The most telling sign is the self link in the response. Instead of reflecting
the chaining parameter I sent, the server returned
`.../fhir/Patient` with no parameter at all. This means the server stripped
the chaining parameter completely and ignored it. I also tried other chaining
queries such as `Encounter?subject:Patient.gender=female` and
`Encounter?subject=Patient/known-id`, and both showed the same behavior -
total 0 with the parameter stripped from the self link. Based on this, I
believe this OpenEMR server does not support chaining.

![Image6 Output](Images/Image6.png)
---

### Category 7: Reverse Chaining (_has)

**Category Name:** Reverse Chaining with _has

**Exact URL:**
`https://in-info-web20.luddy.indianapolis.iu.edu/apis/default/fhir/Practitioner?_has%3APatient%3Ageneral-practitioner%3Abirthdate=gt2010-04-11`

**HTTP Status Code:** 200

**Why this query belongs to this category:**
I used the `_has` parameter to find Practitioners that are referenced by
Patients born after April 11, 2010. Reverse chaining with `_has` works in
the opposite direction of regular chaining — instead of following a reference
forward, it looks back at resources that point to the target resource.

**Outcome:** Zero matches returned - the server appears not to support _has.

**Response Body:**
```
{
  "meta": {"lastUpdated": "2026-03-24T23:14:09"},
  "resourceType": "Bundle",
  "type": "collection",
  "total": 0,
  "link": [
    {
      "relation": "self",
      "url": "https://in-info-web20.luddy.indianapolis.iu.edu/apis/default/fhir/Practitioner"
    }
  ]
}
```

**Why I believe this search is unsupported:**
Just like in Category 6, the self link in the response shows
`.../fhir/Practitioner` with no `_has` parameter. The server stripped the
parameter entirely and returned total 0. This is consistent with the chaining
behavior I observed in Category 6, and it strongly suggests that this OpenEMR
server does not support cross-resource search features like chaining or
reverse chaining.

![Image7 Output](Images/Image7.png)
---

## Part 2: Authentication and Authorization

### Overview

To access patient data from the OpenEMR FHIR server, my Python scripts need
to be authorized. This is handled through three connected technologies:
OAuth 2.0, OpenID Connect, and SMART-on-FHIR. This section explains how each
one works and how they fit into this assignment.

---

### OAuth 2.0

OAuth 2.0 is an authorization framework that protects access to FHIR resources
by requiring every client application to obtain an access token before making
API requests. In this assignment, my Python scripts cannot retrieve any patient
data from the OpenEMR FHIR server without first including a valid access token
in the HTTP `Authorization` header of every request.

The way OAuth 2.0 works in this assignment is through the Authorization Code
flow. I had to log in, authorize the client application, and receive an
authorization code which was then exchanged for an access token. This token
is what my scripts use to prove they are allowed to access the server.

Without OAuth 2.0, anyone could send requests to the FHIR server and retrieve
sensitive patient data. OAuth 2.0 ensures that only authorized applications
with a valid token can access those resources.

---

### Access Token

The access token is the key piece that my Python scripts use to authenticate
every request. It represents proof that the client application has been
authorized to access the OpenEMR FHIR API.

In this assignment, the access token is generated by running `access_token.py`
and is saved to `src/data/access_token.json`. Every search script I wrote
calls `get_access_token_from_file()` from `get_fhir_resource.py` to load this
token, and then includes it in the request header like this:
```
Authorization: Bearer <access_token>
```

This header is sent with every HTTP GET request to endpoints such as `/Patient`
when performing FHIR searches. If the token is missing or expired, the server
returns a 401 Unauthorized error and no data is returned.

---

### OpenID Connect

OpenID Connect is built on top of OAuth 2.0 and adds an identity layer to the
authorization process. While OAuth 2.0 focuses purely on authorization - meaning
what the client is allowed to do - OpenID Connect focuses on authentication -
meaning who the user actually is.

When I completed the authorization code flow in this assignment, the server
returned not just an access token but also an ID token. This ID token is part
of OpenID Connect and contains identity information about the authenticated
user. This allows the OpenEMR system to verify the identity of the person or
application requesting access to patient data, adding an extra layer of
security on top of what OAuth 2.0 provides on its own.

---

### SMART-on-FHIR

SMART-on-FHIR builds on both OAuth 2.0 and OpenID Connect to create a
standardized authorization framework designed specifically for healthcare
applications that interact with FHIR servers. It defines exactly how
healthcare apps should:

- Authenticate with the server
- Request specific access scopes such as `patient/*.read` or `openid`
- Securely retrieve patient data from FHIR systems like OpenEMR

Without SMART-on-FHIR, every FHIR server might implement authorization
differently, making it hard to build apps that work across multiple systems.
SMART-on-FHIR solves this by providing a consistent standard that healthcare
developers can rely on.

In this assignment, the OpenEMR server implements SMART-on-FHIR, which is
why I had to follow the full OAuth 2.0 authorization code flow before my
scripts could access any FHIR resources.

---

### Connecting These Concepts to the Starter Project

The starter project provided for this assignment includes several files that
implement the full SMART-on-FHIR authorization workflow:

- `registration.py` - stores the student name, client credentials, and
server endpoints needed for the OAuth flow
- `authorization_code.py` - initiates the OAuth 2.0 authorization code flow
by redirecting to the OpenEMR login page where the user authenticates and
authorizes the client
- `access_token.py` - exchanges the authorization code for an access token
and saves it to `src/data/access_token.json`
- `get_fhir_resource.py` - provides the `get_headers()` function that loads
the saved access token and attaches it to every HTTP request my scripts send

My 7 search scripts all rely on `get_headers()` from `get_fhir_resource.py`
to include the access token in their requests. Without this token, none of
the FHIR search queries in this assignment would work.

---

### How Authentication Fits Into My Overall Workflow

Before any of my search scripts can retrieve patient data, the following
authentication steps must be completed:

1. Run `authorization_code.py` to start the SMART-on-FHIR OAuth flow and
open the OpenEMR login page
2. Log in and authorize the client application
3. Copy the redirect URL from the browser into `url_from_browser.txt`
4. Run `access_token.py` to exchange the authorization code for an access
token, which gets saved to `src/data/access_token.json`
5. Each search script calls `get_headers()` to load the token and attach it
to the `Authorization` header of every HTTP GET request sent to the FHIR
server

Only after these steps are complete can my scripts successfully send requests
to FHIR endpoints like `/Patient`, `/Encounter`, or `/Practitioner` and
retrieve data from the OpenEMR server.