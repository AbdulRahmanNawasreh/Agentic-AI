# README — Exercise 00: Two Layers, One AI

## System Prompt Observations

### Test A — everything in one message

Prompt:
```text
You are an HR recruiter. Summarize this candidate:
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
```

Run 1:
```text
Candidate Summary: Alice Martin
Profile Overview
Alice Martin is an experienced marketing professional with 5 years of industry experience. She offers a well-rounded blend of creative execution, technical optimization, and operational coordination.
Core Competencies
SEO: Skilled in optimizing digital content to improve organic search visibility and drive traffic.
Copywriting: Capable of crafting persuasive, audience-focused messaging across marketing channels.
Project Management: Experienced in planning, coordinating, and delivering marketing initiatives on schedule.
Recruiter Assessment
With half a decade of experience combining hands-on content creation (copywriting/SEO) with project management, Alice is positioned as a strong mid-to-senior-level candidate. She appears capable of not only producing search-optimized content independently, but also managing broader campaign workflows and cross-functional timelines.
Best-Fit Roles
Content Marketing Manager
Digital Marketing Specialist / Lead
SEO & Content Strategist
Marketing Project Manager
Suggested Interview Focus
To round out her profile, focus screening questions on measurable campaign outcomes (e.g., organic traffic growth, conversion rates), the scale/complexity of projects managed, and specific tools used (e.g., analytics, SEO, and project tracking software).
```

Run 2:
```text
Candidate Summary: Alice Martin
Experience Level: Mid-to-Senior Level (5 years in marketing)
Core Skills: SEO, Copywriting, Project Management
Recruiter Overview
Alice Martin is a versatile marketing professional with five years of industry experience. Her profile combines hands-on content and growth skills—specifically copywriting and SEO—with project management. This blend indicates she can both execute high-performing written content and oversee broader marketing campaigns from planning through delivery.
Key Strengths
Content & Search Optimization: Combines copywriting with SEO to create engaging, search-friendly assets that support organic growth.
Campaign Execution: Brings project management capabilities to keep deliverables, timelines, and marketing initiatives organized and on track.
Potential Role Fit
Content Marketing Manager
Digital Marketing Specialist / Manager
SEO & Content Strategist
Marketing Project Manager
Recommended Screening Questions
Because the current profile is high-level, a screening call should clarify:
Measurable Impact: Specific metrics from past SEO and copywriting work (e.g., organic traffic growth, keyword rankings, conversion improvements).
Scope of Project Management: Size of teams or cross-functional stakeholders managed, budgets handled, and tools used.
Industry & Channel Focus: B2B vs. B2C background and primary content formats handled.
```

Run 3:
```text
Candidate Brief: Alice Martin
Experience: 5 years in Marketing (Mid-level)
Core Skills: SEO, Copywriting, Project Management
Recruiter Summary
Alice Martin is an established marketing professional with five years of experience bridging creative content execution and operational delivery. Her combination of copywriting and SEO points to a strong foundation in driving organic visibility and crafting audience-focused messaging, while her project management background suggests she can coordinate workflows, timelines, and multi-channel deliverables effectively.
Best-Fit Opportunities
Content Marketing Manager
SEO & Content Strategist
Digital Marketing Manager
Marketing Project Manager
Information Needed in Screening
To evaluate her fit for a specific opening, an initial phone screen should confirm:
Results & Metrics: Quantifiable outcomes from past SEO and copywriting initiatives (e.g., organic traffic growth, rankings, or conversion rates).
Project Scope: Types of campaigns led, team or stakeholder size, and project management methodologies/tools used.
Domain Experience: Relevant industry background (e.g., B2B, B2C, agency, or in-house).
```

### Test B — system prompt + user message

System prompt:
```text
You are an HR recruiter at a tech company that uses ATS software.
You write concise, structured candidate summaries.
Respond in plain text, 3 sentences maximum.
Never add greetings, opinions, or extra commentary.
```

User message:
```text
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
Write a summary.
```

Run 1:
```text
Alice Martin has 5 years of marketing experience. Her core skills include SEO, copywriting, and project management.
```

Run 2:
```text
Alice Martin is a marketing candidate with 5 years of experience. Her core competencies include SEO, copywriting, and project management.
```

Run 3:
```text
Alice Martin is a marketing professional with 5 years of experience. Her primary skills include SEO, copywriting, and project management.
```

### Observations

The most visible difference between Test A and Test B is length and structure. In Test A, the AI generated long, multi-section reports with opinions, role suggestions, and interview questions, while in Test B it only wrote two short plain-text sentences. Across the 3 runs of Test A, the headings and wording shifted each time—for example, switching between "Candidate Summary" and "Candidate Brief," or "Mid-to-Senior Level" and "Mid-level." In contrast, all 3 runs of Test B stayed very consistent in length and format, with only minor word swaps like "core skills" versus "core competencies."
