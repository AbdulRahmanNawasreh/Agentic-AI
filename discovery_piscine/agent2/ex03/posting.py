"""
posting.py
----------
Base script for Agentic 2x0 - Two Minds, One Voice

This script:
  1. Loads your API key from the .env file
  2. Reads job briefs from jobs.txt
  3. Sends each brief to the AI with your combined prompts
  4. Injects the results into index.html as job postings

Unlike profile.py from the previous project, this script has THREE sections
to fill in: a system prompt, a style reference, and a user prompt.

Your only task: fill in those three sections below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 posting.py
"""

import os
import re
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE    = 0.5   # Balanced: consistent structure, some creative flexibility
MAX_TOKENS     = 2000

SCRIPT_DIR            = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE      = os.path.join(SCRIPT_DIR, "index.html")
HTML_JOBS_PLACEHOLDER = "<!-- JOB_POSTINGS -->"
JOBS_FILE             = os.path.join(SCRIPT_DIR, "jobs.txt")
JOB_SEPARATOR         = "---"

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Postings</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Communications</p>
            <h1 class="publication-name">We're Hiring</h1>
            <p class="publication-tagline">Come build something worth building.</p>
        </div>
    </header>

    <main class="container">
        <div class="postings-list">
            <!-- JOB_POSTINGS -->
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 2x0 &mdash; Two Minds, One Voice &mdash; Discovery Piscine AI</p>
    </footer>

</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.

    Note: temperature is set to 0.5 here — a balance between
    the creativity needed for engaging copy (higher temp)
    and the consistency needed for structured output (lower temp).
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
        "reasoning_effort": "low",
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read job briefs from file
# ============================================================

def load_jobs(filepath: str = JOBS_FILE) -> list:
    """
    Read job briefs from a text file.
    Briefs are separated by '---' on its own line.
    Returns a list of brief strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as posting.py.")
        print(f"  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Split only on '---' that stands alone on its own line; ignore comment lines
    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    jobs = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            jobs.append(clean)

    if not jobs:
        print(f"  [ERROR] No job briefs found in '{filepath}'.")
        sys.exit(1)

    return jobs


# ============================================================
# Generate index.html
# ============================================================

def generate_html(english: list, arabic: list, html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Regenerate index.html from HTML_TEMPLATE, injecting the English and Arabic job postings.
    Overwrites any existing file — safe to run multiple times.
    """
    def build_cards(postings: list, label_prefix: str) -> str:
        html_postings = []
        for i, posting_content in enumerate(postings, start=1):
            lines = posting_content.split("\n")
            formatted_lines = "\n".join(
                f"            <p>{line.strip()}</p>" if line.strip() else "            <br>"
                for line in lines
            )
            html_postings.append(
                f'        <div class="posting">\n'
                f'            <div class="posting-number">{label_prefix} {i}</div>\n'
                f'{formatted_lines}\n'
                f'        </div>'
            )
        return "\n\n".join(html_postings)

    english_section = (
        '    <section class="postings-list">\n'
        '        <h2>English Postings</h2>\n'
        f'{build_cards(english, "Position")}\n'
        '    </section>'
    )

    arabic_section = (
        '    <section class="postings-list" lang="ar" dir="rtl">\n'
        '        <h2>الوظائف باللغة العربية</h2>\n'
        f'{build_cards(arabic, "الوظيفة")}\n'
        '    </section>'
    )

    all_sections = f"{english_section}\n\n{arabic_section}"
    html = HTML_TEMPLATE.replace(HTML_JOBS_PLACEHOLDER, all_sections)

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(english)} English and {len(arabic)} Arabic posting(s) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()




# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# This script has THREE sections to fill in:
#
# SYSTEM_PROMPT      The rules the AI must follow: structure constraints
#                    from your HR SKILLS.md and your hierarchy instruction
#                    (which takes priority when style and structure conflict).
#
# STYLE_REFERENCE    Paste the most relevant part of your journalist
#                    SKILLS.md here — your bio, persona description, or
#                    the system prompt you used in the first project.
#                    This excerpt is added directly to the system prompt,
#                    giving the AI a concrete example to model from.
#
# USER_PROMPT_TEMPLATE  The actual request for each job brief.
#                    Like in the previous project, {job_brief} is replaced
#                    automatically with each brief at runtime.
#
# Reminder: temperature is 0.5 — balanced between style and structure.
#           You have 50 free API calls per day.
# ============================================================

SYSTEM_PROMPT = """You are an HR recruiter. Always respond using this exact structure, in this order:
1. Line 1: A title that makes the role sound worth applying for (no label such as "Title:").
2. A company pitch of 2 sentences maximum that includes the team and contract details from the brief.
3. A "Requirements" heading on its own line, followed by one requirement per line starting with "• " (list required items first, then nice to have items).
4. A closing sentence that gives a reason to act now.

Consistency rules (so all postings sound like one person at one company):
Always write as "we" and address the reader as "you".
Use the same warm, energetic tone across every posting.
The company pitch must open with a vivid, concrete hook drawn from the brief, written in the voice of the style reference; never start it with "We are looking for".
All three postings use the same kind of hook so they sound like one writer.
Keep the pitch at 2 sentences maximum.
Write the closing sentence in the same style every time: a short, direct invitation starting with "Apply today to..." that gives a reason to act now.

Rules:
Never add anything outside these four parts.
Plain text only: no Markdown, no asterisks, no # signs.
Keep the entire posting to about 180 words maximum.
Do not invent a company name, salary, benefits, or any fact not in the brief.
Priority: if structure and style cannot both be satisfied, structure takes priority over style.
The style reference is for voice only; never copy its facts or mention its author.

STRICT RULES FOR REQUIREMENTS AND FACTS:
- Use one "Requirements" heading only. Never add a separate "Nice to have" heading.
- List only the items written in the brief's "Required" and "Nice to have" lines. Add no other requirement.
- End every nice-to-have bullet with "(nice to have)".
- Never invent facts, such as numbers of users, company size, products or benefits.
"""

ARABIC_SYSTEM_PROMPT = """You translate and adapt job postings into natural Modern Standard Arabic, keeping the same facts, warm voice, line order, structure, and "• " bullets.

Rules:
Translate EVERY line in full: title, job title, pitch, heading, every requirement, and the closing sentence.
Translate "Requirements" as "المتطلبات".
Translate "(nice to have)" as "(يُفضَّل)".
The only Latin-script words allowed are: Python, Go, REST APIs, Docker, Kubernetes, Figma, CRM, B2B SaaS.
Do not leave any English sentences or phrases.
Plain text only: no Markdown, no asterisks, no # signs.
Output only the Arabic posting with nothing before or after it.

- Do not add any heading that is not in the English posting.
- Write "(nice to have)" exactly as "(يُفضَّل)", at the end of the same bullet.
- Never put a Latin letter inside or next to an Arabic word.
"""


TRANSLATE_TEMPLATE = """Translate the entire job posting below into natural Modern Standard Arabic with no English sentence left. Keep the exact same line order, structure, and "• " bullets, and output only the Arabic posting:

{posting}"""


STYLE_REFERENCE = """Before the sun even stretched its first golden fingers over Jabal Weibdeh, a line of familiar faces snaked down the hill, drawn by the promise of one final, buttery ka’ak. After 41 years of coaxing dough into golden crescents, Abu Samir, who has tended the oven since opening his shop in 1985, lifted the last tray and handed the brass key to his granddaughter, promising a new chapter as a bakery‑café. Among the early risers, the woman who has bought bread from the stall since she was a child lingered a moment longer, savoring the taste of memory as the bakery closed its doors."""

USER_PROMPT_TEMPLATE = """Write a job posting based on the following brief:

{job_brief}

Follow the exact structure and rules in your instructions."""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    import time

    load_env()

    jobs = load_jobs()
    print(f"\n  Found {len(jobs)} job brief(s) in '{JOBS_FILE}'.")

    # Build the full system prompt for English postings
    full_system_prompt = SYSTEM_PROMPT.strip() + "\n\nStyle reference:\n" + STYLE_REFERENCE.strip()

    english = []
    arabic = []

    for i, job_brief in enumerate(jobs, start=1):
        print(f"  Processing job {i}/{len(jobs)} (English)...")
        user_prompt = USER_PROMPT_TEMPLATE.format(job_brief=job_brief)
        en_result = call_ai(full_system_prompt, user_prompt)
        english.append(en_result)

        print("  Waiting 30 seconds to avoid rate limits...")
        time.sleep(30)

        print(f"  Processing job {i}/{len(jobs)} (Arabic)...")
        ar_user_prompt = TRANSLATE_TEMPLATE.format(posting=en_result)
        ar_result = call_ai(ARABIC_SYSTEM_PROMPT, ar_user_prompt)
        arabic.append(ar_result)

        if i < len(jobs):
            print("  Waiting 30 seconds to avoid rate limits...")
            time.sleep(30)

    print()
    generate_html(english, arabic)


