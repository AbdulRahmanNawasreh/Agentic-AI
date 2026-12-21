# README — Exercise 01: Format as a Constraint

## Format Tests

### Format A — Labeled fields

System prompt:
```text
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one sentence]
Never add anything outside these three fields.
```

Result:
```text
PROFILE: Sophie Bernard is a customer support manager with three years of experience and a Bachelor's degree in Business Administration.
STRENGTHS: Her core strengths include fluent English communication, conflict resolution, and proficiency with CRM tools.
WATCH OUT: The profile lacks quantifiable performance metrics to demonstrate the impact of her management.
```

### Format B — Bullet list

System prompt:
```text
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.
```

Result:
```text
Sophie Bernard brings three years of relevant leadership experience as a customer support manager.
Her Bachelor in Business Administration provides a strong foundational understanding of business operations and management.
She possesses core competencies required for support leadership, specifically conflict resolution and proficiency with CRM tools.
Her fluency in English makes her well-suited for roles involving international clients or English-speaking markets.
During the initial screening, we should clarify which specific CRM platforms she has used and the size of the teams she managed.
We should also ask for quantifiable achievements, such as improvements in customer satisfaction scores or ticket resolution times.
I recommend advancing her profile to a preliminary interview for mid-level customer support or service management roles.
```

### Format C — One-line verdict

System prompt:
```text
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.
```

Result:
```text
SHORTLIST: Sophie brings three years of direct customer support management experience backed by a relevant Bachelor's degree and essential skills in CRM tools, conflict resolution, and fluent English.
```

### Recommendation

I recommend Format A (labeled fields) because fixed, consistent field names like PROFILE, STRENGTHS, and WATCH OUT are easy for an ATS to extract programmatically, while the bullet list and the one-line verdict have no fixed field names and are harder to parse. In the outputs above, Format A cleanly separates Sophie's background, skills, and missing metrics into three distinct lines, whereas Format B mixes profile details, screening questions, and a recommendation across seven unlabeled sentences and Format C packs everything into a single sentence.

## USER_PROMPT_TEMPLATE vs USER_PROMPT

Unlike the fixed USER_PROMPT in article.py that was written for a single request, USER_PROMPT_TEMPLATE uses the {candidate_profile} placeholder so the script automatically inserts each candidate's text from candidates.txt before calling the AI. This matters because one system prompt and one template can process all 47 profiles with the exact same structure, without me having to rewrite the prompt for every candidate.
