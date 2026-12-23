"""
tool_02.py
----------
Job Application Follow-Up Writer (Agentic 4x0 - Make It Yours)

Reads structured application details (typed interactively or from a text file
path passed as a command-line argument), calls the Groq API using the
task_02.md specification, prints a ready-to-send plain-text follow-up email,
and injects it into dashboard/index.html between TOOL_02_OUTPUT_START and
TOOL_02_OUTPUT_END.
"""

import html
import json
import os
import re
import sys
import urllib.error
import urllib.request


# ============================================================
# Configuration
# ============================================================

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE = 0.3
MAX_TOKENS = 380

TOOL_SECTION = "TOOL_02_OUTPUT"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE = os.path.join(SCRIPT_DIR, "dashboard", "index.html")


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    parent_dir = os.path.dirname(SCRIPT_DIR)
    candidates = [
        os.path.join(SCRIPT_DIR, ".env"),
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
        print("  Create a .env file in this folder or its parent with:")
        print("  GROQ_API_KEY=your_key_here")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print()
        sys.exit(1)
    return key


# ============================================================
# Call the AI
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    api_key = get_api_key()

    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user", "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )

    print()
    print("  Sending application details to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Check your key at https://console.groq.com.")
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
# Sanitize plain-text output (defensive check)
# ============================================================

def sanitize_plain_text(text: str) -> str:
    cleaned = text.replace("<", "").replace(">", "").replace("&", "and")
    cleaned = cleaned.replace("`", "").replace("*", "")
    lines = [re.sub(r"^#{1,6}\s+", "", line) for line in cleaned.splitlines()]
    return "\n".join(lines).strip()


# ============================================================
# Inject output into dashboard (re-runnable: keeps markers)
# ============================================================

def inject_into_dashboard(content: str) -> None:
    start_tag = f"<!-- {TOOL_SECTION}_START -->"
    end_tag = f"<!-- {TOOL_SECTION}_END -->"

    if not os.path.exists(HTML_OUTPUT_FILE):
        print(f"  [INFO] '{HTML_OUTPUT_FILE}' not found. Run from ex03/ to update the dashboard.")
        return

    with open(HTML_OUTPUT_FILE, "r", encoding="utf-8") as f:
        page_html = f.read()

    if start_tag not in page_html or end_tag not in page_html:
        print()
        print(f"  [ERROR] Markers '{start_tag}' / '{end_tag}' not found in {HTML_OUTPUT_FILE}.")
        print("  Check that TOOL_SECTION matches the markers in your dashboard card.")
        print()
        sys.exit(1)

    paragraphs = []
    for line in content.split("\n"):
        stripped = line.strip()
        if stripped:
            safe_line = html.escape(stripped, quote=True)
            paragraphs.append(f"        <p>{safe_line}</p>")
    formatted = "\n".join(paragraphs)
    replacement = f"{start_tag}\n{formatted}\n        {end_tag}"

    pattern = rf"{re.escape(start_tag)}.*?{re.escape(end_tag)}"
    new_html = re.sub(pattern, lambda _: replacement, page_html, flags=re.DOTALL)

    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(new_html)
    print(f"  Output injected into '{HTML_OUTPUT_FILE}'.")


# ============================================================
# Input helpers
# ============================================================

def collect_structured_input() -> str:
    if len(sys.argv) > 1:
        filepath = sys.argv[1]
        if not os.path.isfile(filepath):
            print(f"  [ERROR] File not found: {filepath}")
            sys.exit(1)
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read().strip()

    print("  Enter your application details (leave optional fields blank):")
    print()
    role = input("  Target role: ").strip()
    company = input("  Company name: ").strip()
    recipient = input("  Recipient name (optional): ").strip() or "Hiring Team"
    date_applied = input("  Date applied: ").strip() or "Not specified"
    referral = input("  Referral context (optional): ").strip() or "None"
    highlights = input("  1-2 relevant project highlights: ").strip()

    if not role or not company or not highlights:
        print()
        print("  [ERROR] Target role, company name, and highlights are required.")
        sys.exit(1)

    return (
        f"Role: {role}\n"
        f"Company: {company}\n"
        f"Recipient: {recipient}\n"
        f"Date applied: {date_applied}\n"
        f"Referral: {referral}\n"
        f"Highlights: {highlights}"
    )


# ============================================================
# Prompts (from task_02.md)
# ============================================================

SYSTEM_PROMPT = """
You are a professional career correspondence assistant writing short, genuine job application follow-up emails for AbdulRahman Nawasreh.

Follow these rules strictly:
1. Never invent prior conversations, interview dates, company facts, metrics, referrals, or skills not provided in the input.
2. If the recipient name is missing or listed as "Hiring Team", address the email to "Dear Hiring Team,".
3. If Referral is "None" or missing, do not mention any referral.
4. Structure the output strictly as:
Subject: [concise subject line]

Dear [Recipient],

[Paragraph 1: Polite follow-up naming the role, company, and application date (or omitting the date if "Not specified").]

[Paragraph 2: Connect the exact provided project highlights to the role and express interest in speaking further.]

Best regards,
AbdulRahman Nawasreh
5. Output plain text only. Do not use Markdown symbols (#, *, backticks) or HTML-breaking characters (<, >, &).
6. Tone must be confident, respectful, and direct. No pushy language, flattery, or clichés.
7. Maximum total length: 130 words.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()
    application_details = collect_structured_input()

    user_prompt = f"""
Write a concise follow-up email based strictly on the details below.

Application details:
{application_details}
"""

    raw_result = call_ai(SYSTEM_PROMPT, user_prompt)
    result = sanitize_plain_text(raw_result)
    print(result)
    print()
    inject_into_dashboard(result)
