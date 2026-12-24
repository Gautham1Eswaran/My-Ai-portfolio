# My AI Portfolio

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,100:2563eb&height=200&section=header&text=E%20Gautham&fontSize=42&fontColor=ffffff&fontAlignY=38&desc=AI%20Portfolio%20%7C%20B.E.%20CSE%20(Software%20Systems)&descAlignY=58&descSize=18&animation=fadeIn" width="100%"/>

<a href="https://linkedin.com/in/gautham-e"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
<a href="https://github.com/Gautham1Eswaran"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white"/></a>
<img src="https://img.shields.io/badge/Course-B.E.%20CSE%20(Software%20Systems)-2563eb?style=for-the-badge" alt="Course"/>

</div>

<br/>

## Profile
* **Name:** E Gautham
* **Course:** B.E. Computer Science and Engineering (Software Systems) — Sathyabama Institute of Science and Technology, Chennai
* **Focus:** Mobile App Development (Flutter & Firebase), AI Integration (Groq API, Streamlit, Prompt Engineering), and Full-Stack Development

<br/>

## Skills
* **Languages:** Python, Java, C++, C, Dart, JavaScript, TypeScript, SQL
* **AI & Data:** Groq API, Prompt Engineering, Streamlit, Pandas, OpenCV
* **Frameworks & Tools:** Flutter, Firebase, React, Node.js, Git, GitHub, Docker, AWS, GCP, VS Code

<p align="left">
  <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg" alt="python" width="36" height="36"/>
  <img src="https://raw.githubusercontent.com/devicons/devicon/2ae2a900d2f041da66e950e4d48052658d850630/icons/pandas/pandas-original.svg" alt="pandas" width="36" height="36"/>
  <img src="https://www.vectorlogo.zone/logos/flutterio/flutterio-icon.svg" alt="flutter" width="36" height="36"/>
  <img src="https://www.vectorlogo.zone/logos/firebase/firebase-icon.svg" alt="firebase" width="36" height="36"/>
  <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/java/java-original.svg" alt="java" width="36" height="36"/>
  <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/react/react-original-wordmark.svg" alt="react" width="36" height="36"/>
  <img src="https://www.vectorlogo.zone/logos/git-scm/git-scm-icon.svg" alt="git" width="36" height="36"/>
</p>

<br/>

## My work
| Day | Folder | What is inside |
|-----|--------|----------------|
| 1 | [day1](day1/) | Hallucination log, tool comparison |
| 2 | [1-prompt-templates](1-prompt-templates/) | 5 best prompts, before and after, score sheet |
| 3-4 | [2-ai-coding](2-ai-coding/) | Code the AI wrote, a bug I found and fixed |
| 4 | [3-productivity](3-productivity/) | Summary, email, slide outline |
| 5 | [4-mini-project](4-mini-project/) | Team project and my role |
| 5 | [5-reflection.md](5-reflection.md) | What AI did well, where it failed |

## Portfolio Contents
| Module | Folder / File | Description |
|---|---|---|
| **1. Prompt Templates** | `1-prompt-templates/` | Reusable structured prompt templates |
| **2. AI Coding** | `2-ai-coding/` | AI-assisted coding exercises and solutions |
| **3. Productivity** | `3-productivity/` | AI-generated summary, email, and slide outline samples |
| **4. Mini-Project (AI-49)** | `4-mini-project/` | Weather Report & Farm Advisory (Streamlit, Pandas, Groq API) |
| **5. Reflection** | `5-reflection.md` | Key learnings, challenges, and responsible AI takeaways |## Problem Statement
Farmers and outdoor workers often struggle to turn raw daily weather logs into actionable field decisions. This project builds a local **Weather Report & Farm Advisory** web app using **Streamlit**, **Pandas**, and the **Groq API** (`openai/gpt-oss-20b`). Users upload historical weather data (`weather_daily.csv`), filter by location and date range, view Pandas-computed weekly summaries and flagged extreme-weather charts (heavy rain > 64.5 mm, heat > 40°C), and generate date-grounded day-wise advisories for irrigation, spraying, and outdoor work—without predicting future weather or naming specific chemicals.

## Live Demo
https://my-ai-portfolio-zvgpdsecxnwyugoksqemjn.streamlit.app/

## Test Results
* **Total Tests Run:** 10 (see `test-log.md` for full table)
* **Passed:** 9 / 10 (initial run) → **10 / 10 (after re-test)**
* **Failed:** 1 / 10 (initial run — Test #8 JSON formatting issue)
* **Edge Cases Tested:** Extreme rainfall (`300 mm` day) and date ranges with missing readings.

## Improvement & Re-Test
* **Change:** Tightened `build_advisory_prompt` to enforce strict JSON-only output with exact keys (`date`, `irrigation`, `spraying`, `outdoor_work`) and no surrounding text.
* **Outcome:** Re-tested Test #8 across 3 locations; all 3 runs parsed cleanly on the first try (**Pass**). The prompt change directly resolved the JSON parsing failure.
