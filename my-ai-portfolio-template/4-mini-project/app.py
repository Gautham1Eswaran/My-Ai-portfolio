import json
import importlib
import os
import re
import sys
from pathlib import Path
import altair as alt
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from groq import APIError, Groq, RateLimitError

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

weather_prompts = importlib.import_module("prompts.weather_prompts")
SYSTEM_PROMPT = weather_prompts.SYSTEM_PROMPT
build_advisory_prompt = weather_prompts.build_advisory_prompt
build_translation_prompt = weather_prompts.build_translation_prompt
build_weekly_summary_prompt = weather_prompts.build_weekly_summary_prompt

load_dotenv()

REQUIRED_COLUMNS = [
    "date",
    "location",
    "temp_max_c",
    "temp_min_c",
    "rain_mm",
    "humidity_pct",
    "wind_kmph",
]

st.set_page_config(page_title="Weather Report & Farm Advisory", layout="wide")


def get_groq_api_key() -> str | None:
    try:
        if "GROQ_API_KEY" in st.secrets:
            return st.secrets["GROQ_API_KEY"]
    except Exception:
        pass
    return os.getenv("GROQ_API_KEY")


def call_groq(client: Groq, model: str, user_prompt: str) -> str:
    response = client.chat.completions.create(
        model=model,
        temperature=0.2,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
    )
    return response.choices[0].message.content.strip()


def parse_json_array(raw_text: str) -> list[dict]:
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw_text.strip(), flags=re.IGNORECASE)
    start = cleaned.find("[")
    end = cleaned.rfind("]")
    if start == -1 or end == -1:
        raise ValueError("AI output did not contain a valid JSON array.")
    return json.loads(cleaned[start : end + 1])


def load_and_validate_csv(uploaded_file) -> pd.DataFrame:
    try:
        df = pd.read_csv(uploaded_file)
    except UnicodeDecodeError:
        uploaded_file.seek(0)
        df = pd.read_csv(uploaded_file, encoding="latin-1")
    except pd.errors.EmptyDataError:
        raise ValueError("The uploaded CSV file is empty.")

    if df.empty:
        raise ValueError("The uploaded CSV contains no rows.")

    missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {', '.join(missing_cols)}")

    df = df[REQUIRED_COLUMNS].copy()
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])

    numeric_cols = ["temp_max_c", "temp_min_c", "rain_mm", "humidity_pct", "wind_kmph"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=numeric_cols)
    if df.empty:
        raise ValueError("No valid numeric/date rows remain after cleaning.")

    df["date_str"] = df["date"].dt.strftime("%Y-%m-%d")
    df["heavy_rain_flag"] = df["rain_mm"] > 64.5
    df["heat_flag"] = df["temp_max_c"] > 40.0
    return df.sort_values("date")


st.title("Weather Report & Farm Advisory")
st.info(
    "Responsible AI Notice: This tool analyzes uploaded historical weather readings only. "
    "It is NOT an official weather forecast and does not predict future weather."
)

api_key = get_groq_api_key()
if not api_key:
    st.error("GROQ_API_KEY not found. Add it to your .env file or Streamlit Secrets.")
    st.stop()

client = Groq(api_key=api_key)

with st.sidebar:
    st.header("Settings")
    model_name = st.selectbox(
        "Groq Model",
        options=["openai/gpt-oss-20b", "openai/gpt-oss-120b"],
        index=0,
    )
   
uploaded_file = st.file_uploader("Upload weather_daily.csv", type=["csv"])

if not uploaded_file:
    st.caption("Upload a CSV with columns: date, location, temp_max_c, temp_min_c, rain_mm, humidity_pct, wind_kmph.")
    st.stop()

try:
    df = load_and_validate_csv(uploaded_file)
except Exception as e:
    st.error(f"CSV Validation Error: {e}")
    st.stop()

with st.expander("Preview Uploaded Data", expanded=False):
    st.dataframe(df.drop(columns=["date_str"]), use_container_width=True)

col1, col2 = st.columns(2)
with col1:
    locations = sorted(df["location"].dropna().unique().tolist())
    selected_location = st.selectbox("Select Location", locations)

loc_df = df[df["location"] == selected_location].copy()
min_date = loc_df["date"].min().date()
max_date = loc_df["date"].max().date()

with col2:
    date_range = st.date_input(
        "Select Date Range",
        value=(min_date, min(max_date, min_date + pd.Timedelta(days=13))),
        min_value=min_date,
        max_value=max_date,
    )

if not isinstance(date_range, tuple) or len(date_range) != 2:
    st.warning("Please select both a start date and an end date.")
    st.stop()

start_dt, end_dt = date_range
filtered_df = loc_df[
    (loc_df["date"].dt.date >= start_dt) & (loc_df["date"].dt.date <= end_dt)
].copy()

if filtered_df.empty:
    st.warning("No weather readings found for the selected location and date range.")
    st.stop()

# Pandas-computed metrics
m1, m2, m3, m4 = st.columns(4)
m1.metric("Days Selected", len(filtered_df))
m2.metric("Avg Max Temp (°C)", f"{filtered_df['temp_max_c'].mean():.1f}")
m3.metric("Total Rain (mm)", f"{filtered_df['rain_mm'].sum():.1f}")
m4.metric(
    "Flagged Days (Rain / Heat)",
    f"{int(filtered_df['heavy_rain_flag'].sum())} / {int(filtered_df['heat_flag'].sum())}",
)

# Pandas-computed weekly summary table
filtered_df["week"] = filtered_df["date"].dt.to_period("W").astype(str)
weekly_df = (
    filtered_df.groupby("week", as_index=False)
    .agg(
        days=("date", "count"),
        avg_temp_max_c=("temp_max_c", "mean"),
        avg_temp_min_c=("temp_min_c", "mean"),
        total_rain_mm=("rain_mm", "sum"),
        avg_humidity_pct=("humidity_pct", "mean"),
        avg_wind_kmph=("wind_kmph", "mean"),
        heavy_rain_days=("heavy_rain_flag", "sum"),
        heat_days=("heat_flag", "sum"),
    )
    .round(1)
)

st.subheader("Weekly Summary (Computed with Pandas)")
st.dataframe(weekly_df, use_container_width=True)

# Charts with flagged days
st.subheader("Temperature & Rainfall Charts (With Flagged Days)")
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    temp_line = (
        alt.Chart(filtered_df)
        .mark_line(point=True)
        .encode(
            x=alt.X("date:T", title="Date"),
            y=alt.Y("temp_max_c:Q", title="Max Temp (°C)"),
            tooltip=["date_str", "temp_max_c", "temp_min_c", "heat_flag"],
        )
    )
    heat_points = (
        alt.Chart(filtered_df[filtered_df["heat_flag"]])
        .mark_point(color="red", size=120, filled=True)
        .encode(x="date:T", y="temp_max_c:Q", tooltip=["date_str", "temp_max_c"])
    )
    st.altair_chart((temp_line + heat_points).properties(title="Max Temperature (Red = Heat > 40°C)"), use_container_width=True)

with chart_col2:
    rain_bars = (
        alt.Chart(filtered_df)
        .mark_bar()
        .encode(
            x=alt.X("date:T", title="Date"),
            y=alt.Y("rain_mm:Q", title="Rainfall (mm)"),
            color=alt.condition(
                alt.datum.heavy_rain_flag,
                alt.value("#d62728"),
                alt.value("#1f77b4"),
            ),
            tooltip=["date_str", "rain_mm", "heavy_rain_flag"],
        )
    )
    st.altair_chart(rain_bars.properties(title="Daily Rainfall (Red = Heavy Rain > 64.5 mm)"), use_container_width=True)

# AI Generation Section
st.subheader("AI Weather Summary & Day-Wise Farm Advisory")
if len(filtered_df) > 14:
    st.info("Note: To stay within free-tier token limits, day-wise AI advisories are generated for up to 14 days at a time. Select a shorter range for full daily coverage.")

if st.button("Generate AI Summary & Advisories", type="primary"):
    compact_weekly_csv = weekly_df.to_csv(index=False)
    advisory_input_df = filtered_df[
        ["date_str", "temp_max_c", "temp_min_c", "rain_mm", "humidity_pct", "wind_kmph", "heavy_rain_flag", "heat_flag"]
    ].head(14)
    compact_daily_csv = advisory_input_df.to_csv(index=False)
    valid_dates = set(advisory_input_df["date_str"].tolist())

    try:
        with st.spinner("Generating weekly summary..."):
            summary_prompt = build_weekly_summary_prompt(
                selected_location, str(start_dt), str(end_dt), compact_weekly_csv
            )
            weekly_summary = call_groq(client, model_name, summary_prompt)
            st.session_state["weekly_summary"] = weekly_summary

        with st.spinner("Generating date-grounded day-wise advisories..."):
            advisory_prompt = build_advisory_prompt(selected_location, compact_daily_csv)
            raw_advisory = call_groq(client, model_name, advisory_prompt)
            parsed_rows = parse_json_array(raw_advisory)

            # Critical AI Rule: verify every advisory date exists in the selected range
            verified_rows = [r for r in parsed_rows if str(r.get("date", "")).strip() in valid_dates]
            rejected_count = len(parsed_rows) - len(verified_rows)

            if rejected_count > 0:
                st.warning(f"Filtered out {rejected_count} advisory row(s) whose dates were outside the selected data.")

            if not verified_rows:
                st.error("AI returned no valid date-grounded advisories. Please try again.")
            else:
                st.session_state["advisory_df"] = pd.DataFrame(verified_rows)
                st.session_state["translations"] = {}

    except RateLimitError:
        st.error("Groq rate limit reached (429). Wait a few seconds and try again.")
    except (APIError, ValueError, json.JSONDecodeError) as e:
        st.error(f"AI Processing Error: {e}")
    except Exception as e:
        st.error(f"Unexpected Error: {e}")

if "weekly_summary" in st.session_state:
    st.markdown("**Weekly Weather Summary**")
    st.write(st.session_state["weekly_summary"])

if "advisory_df" in st.session_state:
    st.markdown("**Day-Wise Farm Advisory Table**")

    if target_language != "English":
        st.session_state.setdefault("translations", {})

        if target_language not in st.session_state["translations"]:
            combined_text = (
                f"Weekly Summary:\n{st.session_state.get('weekly_summary', '')}\n\n"
                f"Day-Wise Advisories:\n{st.session_state['advisory_df'].to_string(index=False)}"
            )
            try:
                with st.spinner(f"Translating to {target_language}..."):
                    trans_prompt = build_translation_prompt(combined_text, target_language)
                    st.session_state["translations"][target_language] = call_groq(
                        client, model_name, trans_prompt
                    )
            except RateLimitError:
                st.error("Groq rate limit reached (429). Wait a few seconds and try again.")
            except Exception as e:
                st.error(f"Translation Error: {e}")

        if target_language in st.session_state["translations"]:
            st.markdown(f"**Translated Advisory ({target_language})**")
            st.write(st.session_state["translations"][target_language])