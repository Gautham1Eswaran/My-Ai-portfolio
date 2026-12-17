# Reflection

## What AI did well
Through building the Weather Report & Farm Advisory mini-project, I learned how effective structured prompting and AI-assisted coding are when paired with clear system constraints. Breaking tasks into focused prompts—such as generating a weekly weather summary from compact Pandas statistics and producing day-wise advisories for irrigation, spraying, and outdoor work—allowed the Groq LLM (`openai/gpt-oss-20b`) to deliver practical, readable outputs quickly. AI-assisted coding also sped up boilerplate UI setup in Streamlit and Altair charting, letting me focus more on data validation and application architecture.

## Where AI failed
The biggest challenge I faced was keeping LLM outputs strictly grounded and consistently formatted. During testing (Test #8), the model occasionally wrapped its JSON advisory output in extra explanatory text or markdown fences, which caused JSON parsing failures in Python. Additionally, LLMs are unreliable at performing arithmetic over large datasets directly, so sending raw CSV data risks hallucinated numbers or dates outside the user's selected range.

## What I will do differently
I solved the formatting and grounding issues by offloading all calculations, averages, and extreme-weather flags (heat >40°C and heavy rain >64.5 mm) to Pandas first, sending only compact filtered summaries to the API, tightening the prompt to enforce strict JSON-only output with exact keys, and programmatically verifying in Python that every returned advisory date exists in the selected range. In future software engineering projects, I will always treat LLMs as reasoning and language layers rather than calculators, validate every AI output in code, keep API keys strictly in environment secrets, and apply responsible AI guardrails—such as labeling historical analyses clearly and avoiding unsafe or unverified recommendations.
