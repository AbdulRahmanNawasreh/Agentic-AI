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

## Tool 01

**Prompt used to generate tool_01.py:**
Based on `tool_template.py`, write a complete Python script named `tool_01.py` that implements the Portfolio Project Summarizer specified in `task_01.md`. Use only the Python standard library (`urllib.request`, `json`, `os`, `re`, `sys`, `html`). Load `GROQ_API_KEY` from `.env` in the script directory or its parent directory, call `llama-3.3-70b-versatile` on `https://api.groq.com/openai/v1/chat/completions` with temperature `0.25` and `max_tokens` `350`. Accept input either as multi-line pasted text in the terminal (terminated by pressing Enter twice) or from a `.txt` file path passed as a CLI argument. Enforce the exact `task_01.md` rules in `SYSTEM_PROMPT`: four labeled lines (`Project`, `Problem`, `Stack`, `Impact`), one blank line, one 2-sentence overview paragraph, max 120 words, plain text only (no Markdown, no `<`, `>`, `&`), never inventing missing metrics (use `Not specified`). Print the result and inject it into `dashboard/index.html` between `<!-- TOOL_01_OUTPUT_START -->` and `<!-- TOOL_01_OUTPUT_END -->`, keeping the markers so the script is re-runnable.

**What you had to fix and how many iterations it took:**
It took 2 iterations to get everything solid. In the first version, the script used a raw replacement string in `re.sub()`, which could fail if the AI response contained backslashes, and it did not HTML-escape `<`, `>`, or `&` before injecting into `dashboard/index.html`. I also added a defensive `sanitize_plain_text()` helper and resolved `dashboard/index.html` relative to `os.path.dirname(os.path.abspath(__file__))` so the script behaves consistently regardless of working directory.

**Why this tool is useful for you specifically (2 sentences):**
It saves me from rewriting the same recruiter-facing project structure every time I push a new AI or Python repository to GitHub. Because it strictly blocks invented metrics and flags missing details as `Not specified`, I can trust the output as a starting draft for my CV and portfolio without worrying about inflated claims.
