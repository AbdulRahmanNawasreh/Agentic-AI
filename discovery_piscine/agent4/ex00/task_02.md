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
