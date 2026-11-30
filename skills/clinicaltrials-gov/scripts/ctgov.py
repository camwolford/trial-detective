#!/usr/bin/env python3
"""Count and download ClinicalTrials.gov studies (API v2). Python 3 standard library only.

  python ctgov.py count --type INTERVENTIONAL --mesh "Cardiovascular Diseases" --country "United Kingdom" --start 2015-01-01 2015-12-31
  python ctgov.py count ... --exclude-mesh "Multiple Myeloma" --exclude-status WITHDRAWN --started-only
  python ctgov.py table --type INTERVENTIONAL --mesh "Cardiovascular Diseases" --countries "United Kingdom" Germany --years 2006 2025 --out data/counts.csv
  python ctgov.py fetch --type INTERVENTIONAL --mesh "Cardiovascular Diseases" --start 2006-01-01 2025-12-31 --out data/studies.csv

Every run prints the exact filter it sent. `table` and `fetch` also save it, with the
registry's data timestamp, next to the output as <out>.query.json.
"""
import argparse, csv, json, sys, time, urllib.error, urllib.parse, urllib.request

API = "https://clinicaltrials.gov/api/v2"
PAUSE = 0.5  # seconds between requests: the registry publishes no limit, so stay gentle
FETCH_FIELDS = ("NCTId,BriefTitle,OverallStatus,StudyType,Phase,StartDate,StartDateType,StudyFirstPostDate,"
                "PrimaryCompletionDate,EnrollmentCount,EnrollmentType,LeadSponsorName,LeadSponsorClass,"
                "Condition,ConditionMeshTerm,InterventionType,LocationCountry,HasResults")


def get(path, params=None):
    url = f"{API}/{path}" + ("?" + urllib.parse.urlencode(params) if params else "")
    for attempt in range(5):
        try:
            with urllib.request.urlopen(url, timeout=60) as resp:
                time.sleep(PAUSE)
                return json.load(resp)
        except urllib.error.HTTPError as err:
            if err.code == 400:  # a mistake in the query: show the registry's message and stop
                sys.exit(f"The registry rejected the query: {err.read().decode()[:300]}")
            if err.code not in (429, 500, 502, 503, 504) or attempt == 4:
                raise
        except urllib.error.URLError:
            if attempt == 4:
                raise
        time.sleep(2 ** attempt)


def quote(value):
    return '"' + value.replace('"', "") + '"'


def build_filter(a, country=None, start=None):
    """Turn the command-line options into one filter.advanced expression."""
    parts = []
    if a.type:
        parts.append(f"AREA[StudyType]{a.type}")
    if a.mesh:
        m = quote(a.mesh)
        parts.append(f"(AREA[ConditionMeshTerm]{m} OR AREA[ConditionAncestorTerm]{m})")
    if a.condition:
        parts.append(f"AREA[Condition]{quote(a.condition)}")
    country = country or getattr(a, "country", None)
    if country == "MISSING":
        parts.append("AREA[LocationCountry]MISSING")
    elif country:
        parts.append(f"AREA[LocationCountry]{quote(country)}")
    start = start or getattr(a, "start", None)
    if start:
        parts.append(f"AREA[{a.date_field}]RANGE[{start[0]},{start[1]}]")
    if a.sponsor_class:
        parts.append(f"AREA[LeadSponsorClass]{a.sponsor_class}")
    if a.phase:
        parts.append(f"AREA[Phase]{a.phase}")
    if a.exclude_mesh:
        for term in a.exclude_mesh:
            parts.append(f"NOT AREA[ConditionMeshTerm]{quote(term)}")
    if a.exclude_status:
        for status in a.exclude_status:
            parts.append(f"NOT AREA[OverallStatus]{status}")
    if a.started_only:
        parts.append("NOT AREA[StartDateType]ESTIMATED")
    if a.advanced:
        parts.append(f"({a.advanced})")
    return " AND ".join(parts)


def params_for(a, expr):
    p = {}
    if expr:
        p["filter.advanced"] = expr
    if a.status:
        p["filter.overallStatus"] = a.status
    if a.text:
        p["query.cond"] = a.text
    return p


def count(a, expr):
    p = params_for(a, expr)
    p.update({"countTotal": "true", "pageSize": "1", "fields": "NCTId"})
    return get("studies", p)["totalCount"]


def save_query(out, a, note):
    info = {"source": API + "/studies", "data_timestamp": get("version")["dataTimestamp"],
            "retrieved": time.strftime("%Y-%m-%d %H:%M:%S"), "options": {k: v for k, v in vars(a).items() if k != "func" and v}}
    info.update(note)
    with open(out + ".query.json", "w") as f:
        json.dump(info, f, indent=2)


def cmd_count(a):
    expr = build_filter(a)
    print("filter.advanced:", expr or "(none)")
    print("data timestamp:", get("version")["dataTimestamp"])
    print("studies:", count(a, expr))


def cmd_table(a):
    years = range(a.years[0], a.years[1] + 1)
    columns = ["All countries", "No country recorded"] + a.countries
    example = build_filter(a, country=a.countries[0], start=(f"{years[0]}-01-01", f"{years[0]}-12-31"))
    print("Example filter:", example)
    rows = []
    for y in years:
        span = (f"{y}-01-01", f"{y}-12-31")
        row = {"year": y, "All countries": count(a, build_filter(a, start=span)),
               "No country recorded": count(a, build_filter(a, country="MISSING", start=span))}
        for c in a.countries:
            row[c] = count(a, build_filter(a, country=c, start=span))
        rows.append(row)
        print(y, " ".join(f"{k}={row[k]}" for k in columns))
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["year"] + columns)
        w.writeheader(); w.writerows(rows)
    save_query(a.out, a, {"example_filter": example,
                          "note": "A study counts for every country where it has a site, so country columns overlap and do not sum to the total."})
    print("Saved", a.out)


def first(d, *keys, default=""):
    for k in keys:
        d = d.get(k, {}) if isinstance(d, dict) else {}
    return d if d not in ({}, None) else default


def cmd_fetch(a):
    expr = build_filter(a)
    print("filter.advanced:", expr or "(none)")
    p = params_for(a, expr)
    p.update({"fields": FETCH_FIELDS, "pageSize": "1000", "countTotal": "true"})
    studies, total, token = [], None, None
    while True:
        page = get("studies", dict(p, pageToken=token) if token else p)
        total = page.get("totalCount", total)
        studies += page.get("studies", [])
        print(f"  {len(studies)} of {total}")
        token = page.get("nextPageToken")
        if not token:
            break
    rows = []
    for s in studies:
        ps, ds = s.get("protocolSection", {}), s.get("derivedSection", {})
        st, de = ps.get("statusModule", {}), ps.get("designModule", {})
        locs = first(ps, "contactsLocationsModule", "locations", default=[])
        rows.append({
            "nct_id": first(ps, "identificationModule", "nctId"),
            "brief_title": first(ps, "identificationModule", "briefTitle"),
            "overall_status": st.get("overallStatus", ""),
            "study_type": de.get("studyType", ""),
            "phases": "; ".join(de.get("phases", [])),
            "start_date": first(st, "startDateStruct", "date"),
            "start_date_type": first(st, "startDateStruct", "type"),
            "first_posted": first(st, "studyFirstPostDateStruct", "date"),
            "primary_completion_date": first(st, "primaryCompletionDateStruct", "date"),
            "enrollment": first(de, "enrollmentInfo", "count"),
            "enrollment_type": first(de, "enrollmentInfo", "type"),
            "lead_sponsor": first(ps, "sponsorCollaboratorsModule", "leadSponsor", "name"),
            "lead_sponsor_class": first(ps, "sponsorCollaboratorsModule", "leadSponsor", "class"),
            "conditions": "; ".join(first(ps, "conditionsModule", "conditions", default=[])),
            "condition_mesh_terms": "; ".join(m.get("term", "") for m in first(ds, "conditionBrowseModule", "meshes", default=[])),
            "intervention_types": "; ".join(sorted({i.get("type", "") for i in first(ps, "armsInterventionsModule", "interventions", default=[])})),
            "countries": "; ".join(sorted({l.get("country", "") for l in locs if l.get("country")})),
            "n_sites": len(locs),
            "has_results": s.get("hasResults", ""),
        })
    unique = len({r["nct_id"] for r in rows})
    if unique != total:
        print(f"WARNING: {unique} unique studies downloaded but the registry reported {total}.")
    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["nct_id"])
        w.writeheader(); w.writerows(rows)
    save_query(a.out, a, {"filter_advanced": expr, "total_count": total, "unique_downloaded": unique})
    print("Saved", a.out, "with", unique, "studies")


def main():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--type", choices=["INTERVENTIONAL", "OBSERVATIONAL", "EXPANDED_ACCESS"], help="study type; INTERVENTIONAL means trials")
    common.add_argument("--mesh", help='exact MeSH heading, matched with all its sub-conditions, e.g. "Cardiovascular Diseases"')
    common.add_argument("--condition", help="phrase in the registrant's own condition list (narrower, literal)")
    common.add_argument("--text", help="broad ranked text search (query.cond); finds more, including off-topic studies")
    common.add_argument("--status", help="comma-separated statuses, e.g. COMPLETED,TERMINATED")
    common.add_argument("--sponsor-class", help="lead sponsor class, e.g. INDUSTRY")
    common.add_argument("--phase", help="e.g. PHASE3")
    common.add_argument("--date-field", default="StartDate", help="StartDate (default) or StudyFirstPostDate")
    common.add_argument("--exclude-mesh", nargs="+", metavar="HEADING", help='MeSH headings to leave out, e.g. "Multiple Myeloma"')
    common.add_argument("--exclude-status", nargs="+", metavar="STATUS", help="statuses to leave out, e.g. WITHDRAWN")
    common.add_argument("--started-only", action="store_true", help="leave out studies whose start date is only an estimate (keeps old records with no date type)")
    common.add_argument("--advanced", help="extra filter.advanced expression, ANDed with the rest")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("count", parents=[common], help="count matching studies")
    c.add_argument("--country", help='exact country name, or MISSING for studies with no site recorded')
    c.add_argument("--start", nargs=2, metavar=("FROM", "TO"), help="date range, e.g. 2015-01-01 2015-12-31")
    c.set_defaults(func=cmd_count)
    t = sub.add_parser("table", parents=[common], help="counts by year and country")
    t.add_argument("--countries", nargs="+", required=True)
    t.add_argument("--years", nargs=2, type=int, required=True, metavar=("FIRST", "LAST"))
    t.add_argument("--out", required=True)
    t.set_defaults(func=cmd_table)
    f = sub.add_parser("fetch", parents=[common], help="download matching studies to a CSV, one row per study")
    f.add_argument("--country")
    f.add_argument("--start", nargs=2, metavar=("FROM", "TO"))
    f.add_argument("--out", required=True)
    f.set_defaults(func=cmd_fetch)
    a = ap.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
