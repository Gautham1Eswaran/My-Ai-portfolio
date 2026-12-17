
## Portfolio Contents
| Module | Folder / File | Description |
|---|---|---|
| **1. Prompt Templates** | `1-prompt-templates/` | Reusable structured prompt templates |
| **2. AI Coding** | `2-ai-coding/` | AI-assisted coding exercises and solutions |
| **3. Productivity** | `3-productivity/` | AI-generated summary, email, and slide outline samples |
| **4. Mini-Project (AI-49)** | `4-mini-project/` | Weather Report & Farm Advisory (Streamlit, Pandas, Groq API) |
| **5. Reflection** | `5-reflection.md` | Key learnings, challenges, and responsible AI takeaways |## Problem Statement
Farmers and outdoor workers often struggle to turn raw daily weather logs into actionable field decisions. This project builds a local **Weather Report & Farm Advisory** web app using **Streamlit**, **Pandas**, and the **Groq API** (`openai/gpt-oss-20b`). Users upload historical weather data (`weather_daily.csv`), filter by location and date range, view Pandas-computed weekly summaries and flagged extreme-weather charts (heavy rain > 64.5 mm, heat > 40°C), and generate date-grounded day-wise advisories for irrigation, spraying, and outdoor work—without predicting future weather or naming specific chemicals.

## Test Results
* **Total Tests Run:** 10 (see `test-log.md` for full table)
* **Passed:** 9 / 10 (initial run) → **10 / 10 (after re-test)**
* **Failed:** 1 / 10 (initial run — Test #8 JSON formatting issue)
* **Edge Cases Tested:** Extreme rainfall (`300 mm` day) and date ranges with missing readings.

## Improvement & Re-Test
* **Change:** Tightened `build_advisory_prompt` to enforce strict JSON-only output with exact keys (`date`, `irrigation`, `spraying`, `outdoor_work`) and no surrounding text.
* **Outcome:** Re-tested Test #8 across 3 locations; all 3 runs parsed cleanly on the first try (**Pass**). The prompt change directly resolved the JSON parsing failure.
