# Portfolio Project Summarizer

## Task Name
Portfolio Project Summarizer

## Context
Whenever I finish a machine learning or Python project, I need to turn messy notes, code details, and metrics into a clear summary for my GitHub README, CV, or portfolio. Doing this manually takes time because I keep repeating the same structure across projects while trying to stay concise and technical.

## Input
A block of plain-text project notes containing the project name, problem solved, tools or frameworks used, key result or metric (if available), and current status. Input can be typed interactively in the terminal or passed via a `.txt` file path.

## Expected Output
A clean plain-text summary (max 120 words) organized with four short labeled lines (`Project`, `Problem`, `Stack`, `Impact`) followed by one crisp 2-sentence overview paragraph. Tone is direct, technical, and recruiter-friendly with no hype.

## Constraints
- Never invent metrics, dataset sizes, frameworks, or outcomes that are not present in the input.
- If a detail (such as a metric or status) is missing, write `Not specified` rather than guessing.
- Output plain text only: no Markdown symbols (`#`, `*`, `` ` ``, `-` bullet lists) and no HTML-breaking characters (`<`, `>`, `&`).
- Do not include greetings, sign-offs, or meta-commentary.
- Keep the total length at or under 120 words.

## Example
**Input:**
Project: Helmet Detection System
Goal: Detect workers without safety helmets on construction sites in real time.
Stack: Python, PyTorch, YOLOv8, OpenCV
Notes: Trained on a custom imbalanced dataset using class-weight adjustments. Achieved 91% mAP50 on validation set. Runs on live webcam feed.

**Ideal output:**
Project: Helmet Detection System
Problem: Real-time detection of workers not wearing safety helmets on construction sites.
Stack: Python, PyTorch, YOLOv8, OpenCV
Impact: Reached 91 percent mAP50 on the validation set and runs on a live webcam feed.

This computer vision system monitors construction sites in real time to flag missing safety helmets. To handle class imbalance in the custom dataset, training incorporated class-weight adjustments before deployment on live video.
