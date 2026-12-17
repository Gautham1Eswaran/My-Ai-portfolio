SYSTEM_PROMPT = """You are an agricultural weather advisor.
STRICT RULES:
1. Refer ONLY to the exact dates and weather values provided in the user data.
2. NEVER predict, forecast, or speculate about future weather outside the provided dates.
3. NEVER mention specific chemical, pesticide, or brand names in spraying advice. Use general terms like 'crop protection sprays' or 'foliar applications'.
4. Keep advice practical, clear, and concise."""

def build_weekly_summary_prompt(location: str, start_date: str, end_date: str, weekly_stats_csv: str) -> str:
    return f"""Write a concise weekly weather summary for {location} covering {start_date} to {end_date}.
Use ONLY the Pandas-computed weekly statistics below. Highlight any heavy rain (>64.5 mm) or extreme heat (>40°C) days.
Do not predict future weather.

Weekly Stats:
{weekly_stats_csv}"""

def build_advisory_prompt(location: str, daily_records_csv: str) -> str:
    return f"""Generate day-wise farm advisories for {location} using ONLY the daily weather readings below.
For EACH date in the data, provide short, actionable advice for:
- irrigation
- spraying (NO specific chemical names)
- outdoor_work

Return ONLY a valid JSON array of objects with exact keys:
"date", "irrigation", "spraying", "outdoor_work"

Do NOT add any extra dates or markdown text outside the JSON array.

Daily Weather Data:
{daily_records_csv}"""

def build_translation_prompt(advisory_text: str, target_language: str) -> str:
    return f"""Translate the following farm weather advisory accurately into {target_language}.
Keep all dates and numbers unchanged. Do not add any new predictions or chemical names.

Text to translate:
{advisory_text}"""
