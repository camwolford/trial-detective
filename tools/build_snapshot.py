"""Download the Trial Detective dataset from ClinicalTrials.gov.

You do NOT need to run this for the workshop: the CSV is already in data/.
It is here so anyone can see exactly where the data came from, or rebuild it.

Query: every study (all types) about a cardiovascular condition, with at least one
site in the United Kingdom. Uses the public ClinicalTrials.gov API v2 and only
the Python standard library.

    python tools/build_snapshot.py
"""

import csv
import datetime as dt
import json
import pathlib
import urllib.parse
import urllib.request

API = "https://clinicaltrials.gov/api/v2/studies"
PARAMS = {
    "query.cond": "cardiovascular diseases",
    "query.locn": "United Kingdom",
    "pageSize": "1000",
    "format": "json",
}
OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "cardiovascular_uk_studies.csv"

COLUMNS = [
    "nct_id", "brief_title", "study_type", "overall_status", "why_stopped", "start_date",
    "completion_date", "phases", "lead_sponsor", "lead_sponsor_class",
    "collaborators", "enrollment", "enrollment_type", "conditions",
    "intervention_types", "countries", "n_sites", "n_uk_sites",
]


def fetch_all():
    studies, token = [], None
    while True:
        params = dict(PARAMS)
        if token:
            params["pageToken"] = token
        url = API + "?" + urllib.parse.urlencode(params)
        with urllib.request.urlopen(url, timeout=60) as resp:
            page = json.load(resp)
        studies.extend(page.get("studies", []))
        token = page.get("nextPageToken")
        if not token:
            return studies


def flatten(study):
    p = study.get("protocolSection", {})
    ident = p.get("identificationModule", {})
    status = p.get("statusModule", {})
    sponsors = p.get("sponsorCollaboratorsModule", {})
    design = p.get("designModule", {})
    enrol = design.get("enrollmentInfo", {})
    locs = p.get("contactsLocationsModule", {}).get("locations", []) or []
    countries = sorted({loc.get("country", "") for loc in locs if loc.get("country")})
    lead = sponsors.get("leadSponsor", {})
    return {
        "nct_id": ident.get("nctId", ""),
        "brief_title": ident.get("briefTitle", ""),
        "study_type": design.get("studyType", ""),
        "overall_status": status.get("overallStatus", ""),
        "why_stopped": status.get("whyStopped", ""),
        "start_date": status.get("startDateStruct", {}).get("date", ""),
        "completion_date": status.get("completionDateStruct", {}).get("date", ""),
        "phases": "; ".join(design.get("phases", []) or []),
        "lead_sponsor": lead.get("name", ""),
        "lead_sponsor_class": lead.get("class", ""),
        "collaborators": "; ".join(c.get("name", "") for c in sponsors.get("collaborators", []) or []),
        "enrollment": enrol.get("count", ""),
        "enrollment_type": enrol.get("type", ""),
        "conditions": "; ".join(p.get("conditionsModule", {}).get("conditions", []) or []),
        "intervention_types": "; ".join(sorted({i.get("type", "") for i in
                                               p.get("armsInterventionsModule", {}).get("interventions", []) or []})),
        "countries": "; ".join(countries),
        "n_sites": len(locs),
        "n_uk_sites": sum(1 for loc in locs if loc.get("country") == "United Kingdom"),
    }


def main():
    rows = sorted((flatten(s) for s in fetch_all()), key=lambda r: r["nct_id"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    # utf-8-sig so Excel shows accented sponsor names correctly
    with OUT.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} studies written to {OUT} on {dt.date.today().isoformat()}")


if __name__ == "__main__":
    main()
