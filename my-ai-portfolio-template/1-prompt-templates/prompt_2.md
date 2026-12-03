# Prompt 01: prompt_structure

**Task:** Text simmarization

## Weak prompt (before)
```
summarize the text below
```

## Improved prompt (after)
```
Summarizer the text below
-maximum 60 words
-Exactly 3 bullet points
-Include technical jargons
-Do not add facts or citations that are not in the text

TONE : Explain in a formal manner

Text : In electrical engineering, a transformer is a passive component that transfers electrical
energy from one electrical circuit to another circuit, or multiple circuits. A varying current in
any coil of the transformer produces a varying magnetic flux in the transformer's core,
which induces a varying electromotive force (EMF) across any other coils wound around the same core.
 Electrical energy can be transferred between separate coils without a metallic (conductive)
connection between the two circuits. Faraday's law of induction, discovered in 1831,
describes the induced voltage effect in any coil due to a changing magnetic flux encircled by the
coil.

Transformers are used to change AC voltage levels, such transformers being termed step-up or
step-down type to increase or decrease voltage level, respectively. Transformers can also be used to
provide galvanic isolation between circuits as well as to couple stages of signal-processing
circuits. Since the invention of the first constant-potential transformer in 1885,
transformers have become essential for the transmission, distribution, and utilization of
alternating current electric power.[2] A wide range of transformer designs is encountered in
electronic and electric power applications. Transformers range in size from RF transformers less
than a cubic centimeter in volume, to units weighing hundreds of tons used to interconnect the power
grid.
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
Before prompt engineering, the response is attending in previous chats
```

## Change made

## Result after change
Improved / No change / Worse

## Honest conclusion
