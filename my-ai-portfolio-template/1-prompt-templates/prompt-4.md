
# Prompt 04: Role and Format

**Task:** Write a professional email asking for 2 days of leave.

## Weak prompt (before)
```text
Write a leave email
```

## Improved prompt (after)
```text
ROLE: You are a college student writing to a faculty member.
TASK: Write an email requesting 2 days of leave for a family function.
CONTEXT: I am a final-year student in the Generative AI module and I will complete the missed work.
INSTRUCTIONS / CONSTRAINTS: Under 100 words, polite and formal tone, include a subject line.
AUDIENCE: My trainer.
```

## Scores (1 to 5)

| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | 5 | 4 | 3 | 4 |
| ChatGPT | after | 4 | 5 | 5 | 5 |
| Gemini | before | 4 | 3 | 4 | 3 |
| Gemini | after | 5 | 5 | 4 | 5 |
| Claude | before | 4 | 4 | 4 | 5 |
| Claude | after | 5 | 5 | 5 | 5 |
| Copilot | before | 3 | 4 | 5 | 3 |
| Copilot | after | 5 | 4 | 4 | 5 |

## Failure observed

The weak prompt did not specify the recipient, reason for leave, duration, or expected email format. As a result, some AI tools could generate generic emails without an appropriate subject line or sufficient context.

## Change made

Added a specific role, task, context, audience, word limit, formal tone, and subject-line requirement. The improved prompt clearly explained the reason for leave and the student's commitment to completing missed work.

## Result after change

**Improved**

| Tool | Before Average | After Average |
|------|---------------|--------------|
| ChatGPT | 4.00/5 | 4.75/5 |
| Gemini | 3.50/5 | 4.75/5 |
| Claude | 4.25/5 | 5.00/5 |
| Copilot | 3.75/5 | 4.50/5 |

## Honest conclusion

The improved prompt generated more professional and structured email responses across all four AI tools. Claude achieved the highest after-prompt average of 5/5. ChatGPT and Gemini both achieved 4.75/5, while Copilot achieved 4.50/5. Adding role, context, audience, tone, and formatting requirements helped the AI tools understand the purpose of the email more effectively. However, ChatGPT's relevance score and Copilot's tone score decreased slightly, showing that more detailed prompts do not guarantee improvement in every category.
