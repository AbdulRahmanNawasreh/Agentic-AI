# README — Exercise 03: Three Profiles, One Format

## Format Robustness

### Which candidate broke my format and what happened

Candidate 3, the incomplete profile where every field was "unknown", broke my format when I tested my Exercise 02 prompt in my browser AI tool. The AI kept the field names, but it wrote "Unknown" in NAME and CURRENT ROLE, filled the 3 skill bullets with non-skills like "Experience unknown" and "Profile received incomplete with no further information", and wrote a free-form verdict with no fixed wording. This happened because my Exercise 02 prompt had no instructions for handling missing data.

### How I handled the incomplete profile

To fix this in SYSTEM_PROMPT_LABELED, I added explicit missing-information rules telling the AI to treat "unknown", empty fields, and incomplete notes as missing data rather than content, and never to invent anything. I required it to keep the same fields in the same order, write "Not provided" in missing fields, use one single "• Not provided" bullet under SKILLS, and use the exact fallback verdict when the profile cannot be assessed. I made these rules strict and intentional so the output stays predictable for an ATS.

### How I adapted my system prompt for the prose version

For SYSTEM_PROMPT_PROSE, I could not just delete the labels from the labeled prompt because the whole structure had to change. I rewrote the rules to require one single paragraph on one line with exactly 3 plain sentences: the name and role first, three skills written inline instead of bullets, and the recruiter verdict last. I also rewrote the missing-data fallback as plain sentences instead of "Not provided" fields, and prohibited pronouns so the AI does not assume gender.

### Reflection on the manager's message

Legal flagged that labeled field names like PROFILE or STRENGTHS cannot be used in official HR documents due to data protection policy, and asked for plain prose with the same information before the meeting. I responded by keeping the labeled prompt and writing a new prose system prompt that keeps the same role, facts, and missing-data safety with no field labels or bullets. Doing this under a 20-minute deadline showed me that when a prompt already separates its role, content rules, and fallback rules clearly, it is much faster to adapt it safely to a new format.
