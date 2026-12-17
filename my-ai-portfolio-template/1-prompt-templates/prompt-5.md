
# Prompt 05: Debugging with Context

**Task:** Get the AI to find and fix a Python error.

## Weak prompt (before)
```python
Fix this code

for i in range(5)
    print(i)
```

## Improved prompt (after)
```text
ROLE: You are a Python tutor.
TASK: Find and fix the error in my code, and explain why it happened.
CODE:
for i in range(5)
    print(i)
ERROR: SyntaxError: expected ':'
EXPECTED OUTPUT: Numbers 0 to 4, one per line.
INSTRUCTIONS / CONSTRAINTS: Show the corrected code first, then explain in 2 sentences for a beginner.
```

## Scores (1 to 5)

| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | 4 | 4 | 5 | 5 |
| ChatGPT | after | 5 | 5 | 5 | 5 |
| Gemini | before | 3 | 4 | 4 | 5 |
| Gemini | after | 4 | 5 | 5 | 5 |
| Claude | before | 5 | 4 | 4 | 5 |
| Claude | after | 5 | 5 | 5 | 5 |
| Copilot | before | 4 | 5 | 4 | 3 |
| Copilot | after | 5 | 5 | 5 | 5 |

## Failure observed

The weak prompt did not provide the exact error message, expected output, or the learner's skill level. This could result in explanations that fix the code without clearly explaining the cause of the error. Copilot also received a lower accuracy score of 3/5.

## Change made

Added a Python tutor role, exact error message, expected output, and clear instructions. Asked the AI to show corrected code first, followed by a simple two-sentence explanation suitable for a beginner.

## Result after change

**Improved**

| Tool | Before Average | After Average |
|------|---------------|--------------|
| ChatGPT | 4.50/5 | 5.00/5 |
| Gemini | 4.00/5 | 4.75/5 |
| Claude | 4.50/5 | 5.00/5 |
| Copilot | 4.00/5 | 5.00/5 |

## Honest conclusion

The improved prompt produced better debugging results across all four AI tools. ChatGPT, Claude, and Copilot achieved perfect scores of 5/5 after improvement, while Gemini achieved 4.75/5. Providing the exact error message, expected output, role, and explanation requirements helped the AI understand the debugging task more effectively. This demonstrates that adding technical context and clear output expectations can improve AI-assisted debugging.
