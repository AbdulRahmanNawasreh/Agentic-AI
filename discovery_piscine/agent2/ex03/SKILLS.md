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

## First Posting

**Why I chose that specific excerpt as style reference (1 sentence):**
I chose that 3-sentence introduction from my journalist file because it is an actual finished writing sample rather than abstract rules, and it shows Layla Haddad's warm, vivid, sensory voice in a compact paragraph.

**How the style reference changed the output (2 sentences):**
With the style reference, the title shifted from the generic "Join Our Cutting‑Edge Backend Team" to the more vivid "Data Pipeline Trailblazer – Backend Developer," and the pitch became more energetic with phrases like "fast‑moving" and "make an instant difference." However, the style reference also nudged the model to slip in an unrequested salary claim ("Competitive salary based on experience and immediate impact") even though `SYSTEM_PROMPT` forbade inventing facts not in the brief.

## Publish It

**What surprised me about how the AI handled the language change (2 sentences):**
I was surprised that the structure and warm voice mostly held up once I isolated `ARABIC_SYSTEM_PROMPT`, keeping every bullet, line order, and the `المتطلبات` heading intact across all three postings. At the same time, early runs left titles or whole lines in English, and even in the final output a few Arabic phrases still sound a bit unnatural.

**3 tips for consistent content across different inputs:**
1. Separate conflicting instructions into their own standalone system prompt instead of stacking them together—when I stopped mixing Arabic rules into the English prompt and used `ARABIC_SYSTEM_PROMPT` alone, the leftover English lines disappeared.
2. Add strict, explicit rules against inventing details whenever a model starts filling in gaps—after it made up requirements and "millions of users," spelling out that only brief items and facts are allowed stopped it from drifting.
3. Validate outputs automatically and retry when rules break—because creative roles like Brand Designer pushed the model to skip the title or leave stray English, checking for a title, the Requirements heading, and leftover English with up to 3 retries kept the final HTML reliable.
