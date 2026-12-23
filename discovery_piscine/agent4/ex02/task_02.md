# Job Application Follow-Up Writer

## Task Name
Job Application Follow-Up Writer

## Context
After applying for Data Scientist and AI engineering roles, I regularly send short follow-up emails to recruiters or hiring managers to keep my application visible. Writing each email from scratch is repetitive, yet generic templates feel impersonal and miss the specific technical work that fits the role.

## Input
Structured plain-text details including: target role, company name, recipient name (if known), date applied, optional referral context, and 1 to 2 relevant project highlights or skills. Input can be typed interactively in the terminal or passed via a `.txt` file path.

## Expected Output
A ready-to-send plain-text email starting with a `Subject:` line, followed by a polite 2-paragraph body and a brief sign-off. Tone is confident, respectful, and concise, with a maximum length of 130 words.

## Constraints
- Never invent prior conversations, interview dates, company facts, metrics, or skills not provided in the input.
- If the recipient name is missing, address the email to `Hiring Team`.
- If a referral is not mentioned, do not fabricate one.
- Output plain text only: no Markdown symbols (`#`, `*`, `` ` ``) and no HTML-breaking characters (`<`, `>`, `&`).
- Keep the email body polite and direct; no pushy language, flattery, or clichés.
- Keep the total length at or under 130 words.

## Example
**Input:**
Role: Junior Data Scientist
Company: Acme Analytics
Recipient: Sara Mansour
Date applied: December 15, 2026
Referral: None
Highlights: Built a PyTorch/YOLOv8 safety-helmet detector (91% mAP50) and handled imbalanced datasets with custom Python scripts.

**Ideal output:**
Subject: Follow-up on Junior Data Scientist application

Dear Sara Mansour,

I am writing to follow up on my application for the Junior Data Scientist role submitted on December 15, 2026. I remain very interested in contributing to Acme Analytics.

My background includes practical work in Python and deep learning, such as building a YOLOv8 safety-helmet detection system that reached 91 percent mAP50 and writing custom scripts to address dataset imbalance. I would welcome the chance to discuss how this experience fits your team.

Best regards,
AbdulRahman Nawasreh

## Tool 02

**Prompt used to generate tool_02.py:**
Based on `tool_template.py` and the improvements from `tool_01.py`, write a complete Python script named `tool_02.py` implementing the Job Application Follow-Up Writer from `task_02.md`. Use only the Python standard library (`urllib.request`, `json`, `os`, `re`, `sys`, `html`). Load `GROQ_API_KEY` from `.env` in the script folder or parent folder, call `llama-3.3-70b-versatile` on `https://api.groq.com/openai/v1/chat/completions` with temperature `0.3` and `max_tokens` `380`. Accept either a `.txt` file path via `sys.argv[1]` or guided field-by-field terminal prompts (`Target role`, `Company name`, optional `Recipient name` defaulting to `Hiring Team`, `Date applied`, optional `Referral context` defaulting to `None`, and `1-2 relevant project highlights`). Validate that role, company, and highlights are non-empty. In `SYSTEM_PROMPT`, enforce the exact email structure (`Subject:`, `Dear [Recipient],`, 2 short paragraphs, `Best regards,\nAbdulRahman Nawasreh`), max 130 words, plain text only, zero invented facts or referrals. Sanitize output with `sanitize_plain_text()`, escape HTML with `html.escape()`, use a lambda replacement inside `re.sub()`, and inject into `dashboard/index.html` relative to the script directory between `<!-- TOOL_02_OUTPUT_START -->` and `<!-- TOOL_02_OUTPUT_END -->` while keeping the markers intact.

**How this prompt differed from the one you wrote in Exercise 01 and why:**
In Exercise 02, I specified the exact edge-case handling upfront in the very first prompt: `html.escape()`, lambda replacement in `re.sub()`, script-relative path resolution, `sanitize_plain_text()`, and guided field validation with safe defaults (`Hiring Team`, `None`). Because every pitfall discovered during Exercise 01 was explicitly addressed in the prompt, `tool_02.py` worked cleanly on the first generation without needing a debugging round.

**How this tool complements the first one in your daily life (2 sentences):**
Tool 01 turns raw technical project notes into a tight, accurate summary I can place on GitHub or my CV. Tool 02 immediately reuses those exact project highlights to draft a tailored, honest follow-up email for each job application, completing my end-to-end portfolio-to-outreach workflow.
