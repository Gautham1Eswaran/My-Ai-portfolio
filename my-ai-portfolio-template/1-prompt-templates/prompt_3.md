# Prompt 02: Zero-shot vs Few-shot

**Task:** classification - Query, complaint or feedback

## Zero shot ( before )
```
Classify as complaint, query or a feedback
"my order has not arrived"

```

## Few shot (after)
```
Classify as complaint, query or feedback
"Where is my invoice?" -> query
"Great service, thanks!" -> feedback
"Item arrived broken" -> complaint

user-message-to-classify: "My order has not arrived"
```

## Scores (1 to 5)
| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | 5 | 4 | 3 | 5 |
| ChatGPT | after | 5 | 5 | 4 | 5 |
| Gemini | before | 4 | 4 | 3 | 5 |
| Gemini | after | 5 | 5 | 4 | 5 |
| Claude | before | 3 | 3 | 2 | 4 |
| Claude | after | 4 | 5 | 4 | 5 |
| Copilot | before | 5 | 4 | 4 | 5 |
| Copilot | after | 5 | 4 | 2 | 3 |

## Failure observed
```
Copilot : Failed to make a tone as a Biology Teacher
```

## Change made

## Result after change
Improved / No change / Worse

## Honest conclusion
