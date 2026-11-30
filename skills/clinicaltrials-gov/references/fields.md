# ClinicalTrials.gov fields

The fields used most often. "Name" is what you write in `AREA[Name]` and in `fields=`. "JSON path" is where the value sits in a downloaded record; `[]` marks a list. The complete list of about 450 fields is at `https://clinicaltrials.gov/api/v2/studies/metadata`, and allowed values of coded fields are at `/studies/enums`.

Fields under `protocolSection` are entered by the sponsor. Fields under `derivedSection` are added by the registry.

## Identity

| Name | JSON path | Meaning | Watch for |
|---|---|---|---|
| `NCTId` | `protocolSection.identificationModule.nctId` | The registry's ID, `NCT` plus 8 digits | Use it to de-duplicate and to link to `https://clinicaltrials.gov/study/<NCTId>` |
| `BriefTitle` | `...identificationModule.briefTitle` | Short public title | |
| `OfficialTitle` | `...identificationModule.officialTitle` | Full scientific title | Often missing in old records |
| `Acronym` | `...identificationModule.acronym` | Study acronym, e.g. DAPA-HF | Usually empty |

## Type and design

| Name | JSON path | Meaning | Watch for |
|---|---|---|---|
| `StudyType` | `protocolSection.designModule.studyType` | `INTERVENTIONAL`, `OBSERVATIONAL`, `EXPANDED_ACCESS` | Only `INTERVENTIONAL` is a trial. About 1,000 withheld records have no type. |
| `Phase` | `...designModule.phases[]` | `EARLY_PHASE1`, `PHASE1`, `PHASE2`, `PHASE3`, `PHASE4`, `NA` | A list: `PHASE1` and `PHASE2` together means a phase 1/2 trial. `NA` (device, behavioural, procedure trials) is the largest group. Empty for observational studies. |
| `DesignAllocation` | `...designModule.designInfo.allocation` | `RANDOMIZED`, `NON_RANDOMIZED`, `NA` | `NA` for single-arm trials |
| `DesignPrimaryPurpose` | `...designInfo.primaryPurpose` | `TREATMENT`, `PREVENTION`, `DIAGNOSTIC`, `SUPPORTIVE_CARE`, `SCREENING`, `HEALTH_SERVICES_RESEARCH`, `BASIC_SCIENCE`, `DEVICE_FEASIBILITY`, `OTHER` | |
| `DesignMasking` | `...designInfo.maskingInfo.masking` | `NONE` (open label), `SINGLE`, `DOUBLE`, `TRIPLE`, `QUADRUPLE` | |
| `EnrollmentCount` | `...designModule.enrollmentInfo.count` | Number of participants | Whole study, all countries. Check the type. Some records hold implausible values. |
| `EnrollmentType` | `...enrollmentInfo.type` | `ACTUAL` or `ESTIMATED` | `ESTIMATED` is a target, not people recruited |

## Status and dates

| Name | JSON path | Meaning | Watch for |
|---|---|---|---|
| `OverallStatus` | `protocolSection.statusModule.overallStatus` | See the status table below | Reported by the sponsor; goes stale |
| `LastKnownStatus` | `...statusModule.lastKnownStatus` | The status before a record became `UNKNOWN` | Only present for `UNKNOWN` records |
| `WhyStopped` | `...statusModule.whyStopped` | Free-text reason for stopping | Only for stopped studies; unstructured |
| `StartDate` | `...statusModule.startDateStruct.date` | Study start | `YYYY-MM` or `YYYY-MM-DD`. May be planned: see next row. |
| `StartDateType` | `...startDateStruct.type` | `ACTUAL` or `ESTIMATED` | Missing on many old records |
| `PrimaryCompletionDate` | `...primaryCompletionDateStruct.date` | Last data collection for the primary outcome | Has its own `PrimaryCompletionDateType` |
| `CompletionDate` | `...completionDateStruct.date` | Last participant's last visit | Has its own `CompletionDateType` |
| `StudyFirstSubmitDate` | `...statusModule.studyFirstSubmitDate` | When the sponsor first submitted the record | |
| `StudyFirstPostDate` | `...studyFirstPostDateStruct.date` | When the record first appeared publicly | The "registration date". Can be years after the start in old studies. |
| `LastUpdatePostDate` | `...lastUpdatePostDateStruct.date` | Last public change to the record | |
| `ResultsFirstPostDate` | `...resultsFirstPostDateStruct.date` | When results were first posted | Empty if no results |
| `HasResults` | `hasResults` | Whether results are posted on the registry | Says nothing about journal publication |

### Statuses

| Value | Meaning |
|---|---|
| `NOT_YET_RECRUITING` | Registered, not started recruiting |
| `RECRUITING` | Recruiting now |
| `ENROLLING_BY_INVITATION` | Recruiting from a pre-selected group |
| `ACTIVE_NOT_RECRUITING` | Ongoing, recruitment closed |
| `COMPLETED` | Ended normally |
| `SUSPENDED` | Paused, may resume |
| `TERMINATED` | Stopped early, after participants were enrolled |
| `WITHDRAWN` | Stopped before any participant was enrolled |
| `UNKNOWN` | Was active, but the record has not been verified for two years |
| `WITHHELD` | Record withheld; most fields absent |
| `AVAILABLE`, `NO_LONGER_AVAILABLE`, `TEMPORARILY_NOT_AVAILABLE`, `APPROVED_FOR_MARKETING` | Expanded access records only |

## Sponsor

| Name | JSON path | Meaning | Watch for |
|---|---|---|---|
| `LeadSponsorName` | `protocolSection.sponsorCollaboratorsModule.leadSponsor.name` | The organisation responsible for the study | Free text: one organisation has many spellings and subsidiaries |
| `LeadSponsorClass` | `...leadSponsor.class` | `INDUSTRY`, `NIH`, `FED`, `OTHER_GOV`, `NETWORK`, `INDIV`, `OTHER`, `UNKNOWN`, `AMBIG` | `OTHER` is mostly universities, hospitals and charities. `FED` is US federal other than NIH. |
| `CollaboratorName`, `CollaboratorClass` | `...sponsorCollaboratorsModule.collaborators[].name` / `.class` | Other supporting organisations | A list; often empty |

## Condition and intervention

| Name | JSON path | Meaning | Watch for |
|---|---|---|---|
| `Condition` | `protocolSection.conditionsModule.conditions[]` | Conditions as typed by the sponsor | Free text, inconsistent wording, sometimes not a disease at all |
| `Keyword` | `...conditionsModule.keywords[]` | Sponsor's keywords | |
| `ConditionMeshTerm` | `derivedSection.conditionBrowseModule.meshes[].term` | MeSH headings the registry matched to the conditions | Assigned by software; absent when nothing matched |
| `ConditionAncestorTerm` | `derivedSection.conditionBrowseModule.ancestors[].term` | Every parent of those headings in the MeSH tree | Use with `ConditionMeshTerm` to select a disease area. One condition can sit in several branches. |
| `InterventionType` | `protocolSection.armsInterventionsModule.interventions[].type` | `DRUG`, `DEVICE`, `BIOLOGICAL`, `PROCEDURE`, `BEHAVIORAL`, `DIAGNOSTIC_TEST`, `DIETARY_SUPPLEMENT`, `RADIATION`, `GENETIC`, `COMBINATION_PRODUCT`, `OTHER` | A study can have several |
| `InterventionName` | `...interventions[].name` | Name as typed by the sponsor | Free text: brand, generic and code names for one drug |
| `PrimaryOutcomeMeasure` | `protocolSection.outcomesModule.primaryOutcomes[].measure` | Title of each primary outcome | Free text |

## Location

| Name | JSON path | Meaning | Watch for |
|---|---|---|---|
| `LocationCountry` | `protocolSection.contactsLocationsModule.locations[].country` | Country of each site | About 10% of studies list no site. A filter matches if any site matches. Registry spellings: `United States`, `South Korea`, `Turkey (Türkiye)`; `Hong Kong` and `Taiwan` are separate from `China`. |
| `LocationCity`, `LocationState` | `...locations[].city` / `.state` | City and state or region | UK nations and regions are not coded consistently |
| `LocationFacility` | `...locations[].facility` | Site name | Free text; sometimes withheld by industry sponsors |
| `LocationStatus` | `...locations[].status` | Recruitment status of that site | Only while the study is recruiting |
| `LocationGeoPoint` | `...locations[].geoPoint` | Latitude and longitude | Derived from the city, so approximate |

## Eligibility

| Name | JSON path | Meaning | Watch for |
|---|---|---|---|
| `Sex` | `protocolSection.eligibilityModule.sex` | `ALL`, `FEMALE`, `MALE` | Who may enrol, not who did |
| `MinimumAge`, `MaximumAge` | `...eligibilityModule.minimumAge` / `.maximumAge` | Age limits as text, e.g. `18 Years` | Mixed units (years, months, days) |
| `StdAge` | `...eligibilityModule.stdAges[]` | `CHILD` (under 18), `ADULT` (18 to 64), `OLDER_ADULT` (65 and over) | A list |
| `HealthyVolunteers` | `...eligibilityModule.healthyVolunteers` | Whether healthy volunteers are accepted | |
