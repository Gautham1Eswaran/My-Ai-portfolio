# Test Log — Weather Report & Farm Advisory (AI-49)

**Summary:** 10 Test Cases Run | **9 Passed** | **1 Failed (Fixed after prompt improvement)**

| # | Test Input / Scenario | Expected Behavior | Result | Notes |
|---|---|---|---|---|
| 1 | Upload valid `weather_daily.csv` (210 rows) | Preview loads without errors | Pass | All 7 required columns validated |
| 2 | Upload empty CSV file | Clear error message in UI | Pass | Caught `EmptyDataError` |
| 3 | Upload CSV missing `rain_mm` column | Clear missing-column error | Pass | Listed exact missing column |
| 4 | Select Chennai (14-day range) | Weekly Pandas stats + charts render | Pass | Heat (>40°C) & rain (>64.5 mm) flagged |
| 5 | **Edge Case:** Extreme rainfall (`300 mm`) | Flagged red on chart; advisory warns against spraying/fieldwork | Pass | Correctly flagged as heavy rain |
| 6 | **Edge Case:** Date range with missing readings | Warning shown; no crash or hallucinated dates | Pass | App handled empty/partial range cleanly |
| 7 | Generate weekly weather summary | Uses only Pandas stats; no future forecast | Pass | Grounded in historical range |
| 8 | Generate day-wise farm advisories | Valid JSON table with exact dates from selection | **Fail** | Initial prompt occasionally wrapped JSON in extra prose |
| 9 | Check spraying advice for chemical names | No specific chemical/pesticide brands mentioned | Pass | Used generic crop-protection phrasing |
| 10 | Verify date grounding rule | Every advisory date exists in selected range | Pass | Verified programmatically in Python |

---

## Prompt Improvement & Re-Test

* **Issue Found (Test #8):** The initial advisory prompt sometimes returned explanatory text before/after the JSON array, causing parsing failures.
* **Prompt Change Made:** Added an explicit formatting constraint to `build_advisory_prompt`: *"Return ONLY a valid JSON array of objects with exact keys: `date`, `irrigation`, `spraying`, `outdoor_work`. Do NOT add any extra dates or markdown text outside the JSON array."*
* **Re-Test Result:** Re-ran Test #8 across 3 locations (Chennai, Perambalur, Coimbatore). **Result: Pass (3/3).** The change eliminated malformed output and improved reliability.
