# SKILLS.md — Communications

## Persona Combination

**What worked, what conflicted, how Test C compares (3 sentences):**
The combined prompt kept the exact HR structure of `PROFILE`, `STRENGTHS`, and `WATCH OUT` in one sentence each while still letting small pieces of warm journalist phrasing slip into the text. The two personas conflicted because the HR rules forbade adding anything outside those three fields, while the journalist persona wanted a longer, warm, sensory job posting with coffee imagery and a friendly invitation. Compared with Test A and Test B, Test C looks almost identical in shape to Test A, only adding light touches like "bring HTML, CSS, and basic JavaScript to life" and "adds welcome extra flavor" instead of using Test B's full story-like voice.

**Which instruction the AI prioritized in Test C (1 sentence):**
The AI prioritized the HR structure, because the output uses only the three labeled one-sentence fields (`PROFILE:`, `STRENGTHS:`, and `WATCH OUT:`) with nothing before or after them, while cutting out Test B's multi-paragraph layout, headings, lists, and closing invitation.

## Instruction Hierarchy

**What changed and why hierarchy matters (2 sentences):**
Both results actually stayed at 5 lines and look very similar, with Step 2 only making small wording tweaks like changing the opening question to a slightly shorter exclamation and adding `| Contract:` to line 2. Making the hierarchy explicit still matters because without it the AI only followed both rules by chance here, whereas stating a clear priority guarantees what gets cut on harder briefs when style and length actually collide.

**Which instruction takes priority in a job posting, and why (1 sentence):**
Structure takes priority over style, because a posting must stay scannable and pass an ATS scan.
