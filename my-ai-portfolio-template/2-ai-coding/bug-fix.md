# Bug Found and Fixed

## Context
- **File:** `my-ai-portfolio-template/4-mini-project/app.py`
- **Project:** AI-49 Weather Report & Farm Advisory (Python, Streamlit, Pandas, Groq API)

## The Bug
Running the AI-generated Streamlit app crashed on startup with the following error:

```text
Traceback (most recent call last):
  File "app.py", line 5, in <module>
    import prompts
ModuleNotFoundError: No module named 'prompts'
> Quick check before committing: if your `app.py` uses `from prompt import <function_name>` instead of `import prompt`, swap those two lines in the **Before/After** block so they match your exact import statement.

# Bug Found and Fixed

## Context
- **File:** `my-ai-portfolio-template/4-mini-project/app.py`
- **Project:** AI-49 Weather Report & Farm Advisory (Python, Streamlit, Pandas, Groq API)

## The Bug
Running the AI-generated Streamlit app crashed on startup with the following error:

```text
Traceback (most recent call last):
  File "app.py", line 5, in <module>
    import prompts
ModuleNotFoundError: No module named 'prompts'
```
## Root Cause
The AI-generated `app.py` imported a `prompts` module assuming it lived in the same folder, but the prompt file was originally stored outside `4-mini-project/` and saved locally as `prompt.py` (singular).

## Before vs. After

### Before (Buggy AI-Generated Code)
```python
# app.py - fails because no `prompts` module exists inside 4-mini-project/
import prompts
```

### After (Fixed Code)
Placed the prompt definitions inside `4-mini-project/prompt.py` and updated `app.py` to import the local module:

```python
# app.py - matches 4-mini-project/prompt.py
import prompt
```

## Verification
- **Command run:** `streamlit run app.py` inside `my-ai-portfolio-template/4-mini-project/`
- **Test input:** Uploaded `weather_daily.csv` (`date`, `location`, `temp_max_c`, `temp_min_c`, `rain_mm`, `humidity_pct`, `wind_kmph`) with Groq model `openai/gpt-oss-20b`.
- **Corrected output:** App starts cleanly without `ModuleNotFoundError` both locally and on Streamlit Community Cloud (`https://my-ai-portfolio-zvgpdsecxnwyugoksqemjn.streamlit.app/`), parses the CSV, and returns a date-grounded farm advisory.
