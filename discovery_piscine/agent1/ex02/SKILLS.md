# SKILLS.md — HR Recruiter

## Chosen Approach

Setting a system prompt fixed the role and the rules once up front, so the AI no longer decided the format, length, or tone by itself like it did in Test A. Instead of giving long reports with extra opinions and interview tips, it stuck to the exact plain-text limit every time. That consistency matters when I need to process 47 CVs and feed them into an ATS that expects a predictable structure every single time.

## Chosen Format

```text
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

I chose this format because labeled fields with consistent names are the easiest for an ATS to parse reliably and for the committee to compare across candidates.

## First Card Prompts

System prompt:
```text
You are an HR recruiter at a tech company that uses ATS software. Write standard candidate summaries.

Always respond using these exact labeled fields in this order, one per line:
NAME: [full name of the candidate]
CURRENT ROLE: [current or last role]
SKILLS:
• [skill 1]
• [skill 2]
• [skill 3]
VERDICT: [one sentence]

Rules:
Include exactly 3 bullet points under SKILLS.
Start each bullet point with the • character.
Keep each bullet point to a short phrase of at most 8 words.
Choose the 3 most relevant skills or strengths from the profile.
Write the verdict as exactly one sentence giving a recruiter's judgment of the candidate.
Use plain text only. Do not use Markdown, asterisks, hashtags, backticks, or special characters like <, >, or &.
Do not add any greeting, introduction, conclusion, opinion, or commentary outside the fields.
Do not write anything before NAME or after VERDICT.
Use only information that is in the profile.
```

User prompt template:
```text
Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.
```

Without the system prompt:
Without the system prompt, the AI would decide its own structure, length, and tone, just like in Test A of Exercise 00 where it produced long multi-section reports with role suggestions and screening questions that changed headings between runs. That unpredictability would break the HTML card layout and make it impossible for the ATS to extract candidate fields reliably.
