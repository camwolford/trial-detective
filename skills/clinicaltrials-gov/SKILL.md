---
name: clinicaltrials-gov
description: Query the ClinicalTrials.gov registry correctly through its public API (v2). Use when counting, comparing or downloading registered clinical studies by condition, country, date, sponsor, phase or status, or when you need to know what a ClinicalTrials.gov field means.
---

# Querying ClinicalTrials.gov

ClinicalTrials.gov is the largest public registry of clinical studies (over 600,000 records). Its API is free, needs no key, and returns JSON or CSV. Everything below was checked against API version 2.0.5 on 30 November 2026.

Most wrong answers from this registry come from four things: a text search that matches too much, a date that means something else, studies with no country recorded, and forgetting that this is one registry among several. This skill covers each.

## Workflow

1. **Write down the definitions first** and show them to the person: which studies count (type, condition), what makes a study belong to a country, which date puts it in a period.
2. **Record the data version.** `GET /version` returns `dataTimestamp`. The registry updates daily, so a count is only reproducible with its date.
3. **Count before you download.** A count costs one tiny request. Only download records when you need fields the counts can't give you.
4. **Run the checks** in "Before you report" below.
5. **Report the caveats** in "What this registry cannot tell you" alongside the numbers.

`scripts/ctgov.py` does counting and downloading with these rules built in. It needs only Python 3. If Python isn't available, build the same URLs in R.

## The API in one page

Base URL: `https://clinicaltrials.gov/api/v2`

| Endpoint | Use |
|---|---|
| `/studies` | Search, count and download studies |
| `/studies/{nctId}` | One study in full |
| `/version` | API version and `dataTimestamp` |
| `/studies/metadata` | Every field, its type and JSON path |
| `/studies/enums` | Allowed values of coded fields |
| `/stats/field/values?fields=LocationCountry` | Most common values of a field, and how many studies lack it |

Parameters of `/studies` that matter:

| Parameter | What it does |
|---|---|
| `query.cond`, `query.term`, `query.locn`, `query.intr`, `query.spons`, `query.titles` | **Ranked text search** across several fields at once, with synonyms. Broad. |
| `filter.advanced` | **Precise filter** written as an expression on named fields. Use this for anything you will count. |
| `filter.overallStatus` | Comma-separated statuses, e.g. `COMPLETED,TERMINATED` |
| `fields` | Comma-separated field names to return. Always set it. |
| `countTotal=true` | Adds `totalCount` to the first page |
| `pageSize` | Up to 1000 (default 10) |
| `pageToken` | The `nextPageToken` from the previous page |
| `format` | `json` (default) or `csv` |

### Expressions for `filter.advanced`

```
AREA[StudyType]INTERVENTIONAL
AREA[StartDate]RANGE[2015-01-01,2015-12-31]        inclusive; MIN and MAX are allowed
AREA[LocationCountry]"United Kingdom"
AREA[LeadSponsorClass]INDUSTRY
AREA[Phase]PHASE3
AREA[HasResults]true
AREA[LocationCountry]MISSING                        the field is empty
AREA[Condition]COVERAGE[FullMatch]"Heart Failure"   the whole value equals the phrase
SEARCH[Location](AREA[LocationCountry]"United Kingdom" AND AREA[LocationCity]London)
```

Combine with `AND`, `OR`, `NOT` and brackets. Quote any value containing a space. `SEARCH[Location](...)` makes all its conditions apply to the same site; without it, each condition can be met by a different site. An unknown field name returns HTTP 400 with a message naming it.

Field names used in `AREA[...]` and in `fields=` are the registry's "piece names" (`LocationCountry`). In the JSON they sit at nested paths (`protocolSection.contactsLocationsModule.locations[].country`). `references/fields.md` lists both.

## Getting the condition right

`query.cond=heart failure` does **not** search only the condition field. It searches the condition, both titles, keywords and the disease classification, and expands synonyms. It is built for finding studies, not counting them.

Measured on interventional studies:

| Definition of "cardiovascular" | Studies |
|---|---|
| `query.cond=cardiovascular diseases` | 46,127 |
| Classified under Cardiovascular Diseases (below) | 44,473 |
| In the text search but not classified as cardiovascular | 1,654 |

The 1,654 include a breast cancer exercise study that mentions "cardiovascular fitness" and a liver cirrhosis device study.

**For a disease area, use the classification.** The registry maps each study's conditions to MeSH terms (`ConditionMeshTerm`) and records every parent of those terms (`ConditionAncestorTerm`). To get a whole branch:

```
(AREA[ConditionMeshTerm]"Cardiovascular Diseases" OR AREA[ConditionAncestorTerm]"Cardiovascular Diseases")
```

Use the exact MeSH heading. Know its limits: the mapping is done by software from whatever the registrant typed, studies whose conditions can't be mapped get no term, and the tree is broad (a fainting study sits under Vascular Diseases, and so under Cardiovascular Diseases). Look at a sample of 10 to 20 matched titles before trusting any definition.

**A known surprise:** MeSH files multiple myeloma under Vascular Diseases, so 3,165 of the 44,473 "cardiovascular" trials (7%) are myeloma trials. If the person means heart and circulation, exclude them and say so:

```
(AREA[ConditionMeshTerm]"Cardiovascular Diseases" OR AREA[ConditionAncestorTerm]"Cardiovascular Diseases") AND NOT AREA[ConditionMeshTerm]"Multiple Myeloma"
```

Narrower headings are also available: `Heart Diseases` (17,508 trials) and `Vascular Diseases` (32,619, which is where the myeloma trials sit).

For one specific condition, `AREA[Condition]"Heart Failure"` (4,492 studies) matches the phrase inside the registrant's condition list; adding `COVERAGE[FullMatch]` (2,553) requires the condition to be exactly that. The text search gives 5,322. Say which you used.

## Getting the country right

- `AREA[LocationCountry]"United Kingdom"` means **at least one site in that country**. A trial with 900 sites in 40 countries counts once for each of them. Country counts therefore overlap and do not sum to the total.
- **About 1 in 10 studies has no location at all** (61,314 of 613,955). Among interventional studies started in 2015 it is 14% (2,648 of 18,953), mostly completed or of unknown status. They belong to no country in any count. Measure this for your own query with `AREA[LocationCountry]MISSING` and report it.
- Country names are the registry's spellings: `United States`, `United Kingdom`, `South Korea`, `Turkey (Türkiye)`. `China` does not include `Hong Kong` or `Taiwan`, which are separate values. Check spellings with `/stats/field/values?fields=LocationCountry`.
- The lead sponsor's country is not recorded. Location is where participants are seen, not who runs the trial.
- `EnrollmentCount` is for the whole study worldwide. The registry does not say how many participants each country recruited.

## Getting the date right

| Field | Meaning | Watch for |
|---|---|---|
| `StartDate` | When the study started, or plans to start | Can be in the future: check `StartDateType` (`ACTUAL` or `ESTIMATED`). 47,093 interventional studies have an estimated start. 2,889 have none. |
| `StudyFirstPostDate` | When the record first appeared on the registry | Older studies were often registered years after they started |
| `PrimaryCompletionDate`, `CompletionDate` | End of data collection for the primary outcome; end of the study | Often estimated |
| `LastUpdatePostDate` | Last change to the record | Not a study event |

**Old records have a start date but no date type.** Among cardiovascular trials, 15,880 have a `StartDate` and an empty `StartDateType`, nearly all from before the type was collected. Requiring `AREA[StartDateType]ACTUAL` silently drops them: it cuts UK cardiovascular trials started in 2006 from 76 to 10. To count trials that really started, exclude the estimates instead:

```
NOT AREA[StartDateType]ESTIMATED
```

Some dates are month-only (`2015-01`). `RANGE[2015-01-01,2015-12-31]` handles them correctly. For "trials started in year X" use `StartDate`, and either exclude or flag the current and future years because they are incomplete and partly estimated.

Registration became expected by journals in 2005 and a legal requirement for many US trials from 2007. Counts before about 2008 reflect who chose to register as much as what research happened.

## Other fields that mislead

- **`StudyType`**: `INTERVENTIONAL` is a trial. `OBSERVATIONAL` is not. `EXPANDED_ACCESS` is compassionate use. A "trial" count needs `AREA[StudyType]INTERVENTIONAL`.
- **`OverallStatus`**: `WITHDRAWN` means stopped before anyone enrolled. `TERMINATED` means stopped early after enrolling. `UNKNOWN` means the record has not been updated for two years, which is 16% of all records. Decide whether withdrawn studies count as "run".
- **`EnrollmentType`**: `ESTIMATED` is a target, not people recruited.
- **`LeadSponsorClass`**: `INDUSTRY`, `NIH`, `FED` (other US federal), `OTHER_GOV`, `NETWORK`, `INDIV`, `OTHER` (universities, hospitals, charities). Assigned by the registry.
- **`LeadSponsorName`**: free text. One organisation appears under many spellings and subsidiaries; names need cleaning before ranking.
- **`Phase`**: a list. `NA` means phases don't apply (devices, behavioural studies), which is the largest group. A study can be `PHASE1` and `PHASE2` together.

## Counting

One request per cell of your table:

```
GET /studies?countTotal=true&pageSize=1&fields=NCTId
    &filter.advanced=AREA[StudyType]INTERVENTIONAL AND AREA[StartDate]RANGE[2015-01-01,2015-12-31] AND AREA[LocationCountry]"United Kingdom"
```

Read `totalCount`. URL-encode the parameters. With the helper:

```
python scripts/ctgov.py count --type INTERVENTIONAL --mesh "Cardiovascular Diseases" --country "United Kingdom" --start 2015-01-01 2015-12-31
python scripts/ctgov.py table --type INTERVENTIONAL --mesh "Cardiovascular Diseases" --countries "United Kingdom" "United States" Germany France China --years 2006 2025 --out data/counts.csv
```

Add `--exclude-mesh "Multiple Myeloma"`, `--exclude-status WITHDRAWN` and `--started-only` (drops estimated start dates) to any command. With all three, UK cardiovascular trials started in 2025 go from 116 to 97.

`table` also writes the worldwide total and the no-country count for each year, and a `.query.json` file with the exact filters and data timestamp.

## Downloading records

Set `fields`, use `pageSize=1000`, and follow `nextPageToken` until it is absent, sending the same parameters each time. Results are not sorted unless you ask (`sort=StartDate:asc`). Afterwards, check that the number of unique `NCTId` values equals `totalCount`.

```
python scripts/ctgov.py fetch --type INTERVENTIONAL --mesh "Cardiovascular Diseases" --start 2006-01-01 2025-12-31 --out data/studies.csv
```

`format=csv` returns fixed, readable columns (`NCT Number`, `Study Status`, `Conditions`, `Sponsor`, `Funder Type`, `Phases`, `Enrollment`, `Start Date`, `Locations`...) but leaves out the MeSH classification and date types. Use JSON when you need those.

## Being a good guest

The registry publishes no rate limit. Keep to about two requests a second, one at a time, and wait and retry on HTTP 429 or 5xx. Save what you download and reuse it. A 20-year, 5-country table is about 140 small requests.

## Before you report

1. Say the data timestamp, the exact filter, and each definition you chose.
2. Read 10 to 20 matched titles. Are they what the person meant?
3. Check one number by hand: the same expression works in the website's search box at `https://clinicaltrials.gov/search?term=<expression>`.
4. Report how many studies had no country, no start date, or an estimated start date.
5. Flag the most recent year or two as incomplete.

## What this registry cannot tell you

- **It is one registry.** Trials in Europe, the UK and China are often registered elsewhere instead (EU CTIS, ISRCTN, ChiCTR, DRKS). A country's count here reflects how much it uses this registry as well as how many trials it runs. Comparisons between countries, and trends in a country that changed its habits, need that caveat.
- **Records are entered by sponsors** and updated irregularly. Fields are missing and statuses go stale.
- **It records that a study exists**, not its quality, its size per country, or why numbers changed. Explanations for trends are hypotheses unless another source supports them.
