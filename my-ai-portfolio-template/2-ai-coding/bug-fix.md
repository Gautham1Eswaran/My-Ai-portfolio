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
