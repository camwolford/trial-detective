# About the data

**File:** `cardiovascular_uk_studies.csv` (4,051 rows, one per registered study)

**Source:** ClinicalTrials.gov public API v2, downloaded on **30 November 2026**. Query: condition "cardiovascular diseases" (the registry expands this to related conditions), at least one site in the United Kingdom. All study types and all statuses are included. Rebuild it with `python tools/build_snapshot.py`; the numbers will drift as the registry is updated.

The data is shown **as the registry provides it**. Nothing has been cleaned or corrected.

| Column | Meaning |
|---|---|
| `nct_id` | The study's unique registry ID. Look it up at `https://clinicaltrials.gov/study/<nct_id>` |
| `brief_title` | Short title of the study |
| `study_type` | `INTERVENTIONAL` (a trial: participants are given an intervention), `OBSERVATIONAL` (participants are observed, not assigned treatment) or `EXPANDED_ACCESS` |
| `overall_status` | Recruitment status, e.g. `COMPLETED`, `RECRUITING`, `TERMINATED`, `WITHDRAWN`, `UNKNOWN` |
| `why_stopped` | Reason given if the trial stopped early or was withdrawn |
| `start_date`, `completion_date` | As registered. Some give a full date, some only year and month. |
| `phases` | Trial phase(s); `NA` means phase does not apply (e.g. device trials) |
| `lead_sponsor` | Name of the organisation responsible for the trial, as typed into the registry |
| `lead_sponsor_class` | Registry category for the lead sponsor: `INDUSTRY`, `OTHER` (universities, hospitals, charities), `OTHER_GOV`, `FED` (US federal) |
| `collaborators` | Other organisations involved, separated by `; ` |
| `enrollment` | Number of participants |
| `enrollment_type` | `ACTUAL` (people really enrolled) or `ESTIMATED` (the number planned) |
| `conditions` | Conditions studied, separated by `; ` |
| `intervention_types` | e.g. `DRUG`, `DEVICE`, `BEHAVIORAL` |
| `countries` | All countries with a trial site, separated by `; ` |
| `n_sites` | Total number of trial sites worldwide |
| `n_uk_sites` | Number of those sites in the UK |
