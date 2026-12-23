# README — Sales

## Data vs Invention

### Test A (generic, no data)

```text
Subject: Reducing admin time at [Prospect’s Organization]
Hi [First Name],
I’ve been following [Prospect’s Organization]’s work in [specific area, e.g., outpatient care / expanding your regional clinics], and wanted to reach out quickly.
Healthcare leaders I speak with right now are focused on the same challenge: reducing clinician burnout and administrative bottlenecks without compromising patient care.
At [Your Software Company], we help healthcare organizations streamline [mention core function, e.g., patient intake, scheduling, or EHR workflows] while maintaining strict HIPAA compliance. Recently, we helped [Similar Healthcare Client] cut manual data entry by [X]%, giving their staff hours back each week.
Do you have 10 minutes next week to see if we could drive similar results for your team?
Best regards,
[Your Name]
[Your Title]
[Your Software Company]
[Your Contact Info]
```

### Test B (with client data)

```text
Subject: Centralizing patient data at MediCare Solutions ahead of Q3
Hi Sophie,
As the Operations Manager at a 120-employee healthcare organization like MediCare Solutions, relying on Excel and paper-based patient records can lead to a heavy manual workload. Without a centralized patient data system, preparing for your Q3 audit can be especially demanding.
I am reaching out from [Software Company Name] because our software helps centralize patient data and reduce manual processes. Since you are looking for a solution before your Q3 audit, I would welcome the chance to learn more about your team's needs and share how we might help.
Would you be open to a brief call to discuss this?
Best regards,
[Your Name]
[Software Company Name]
```

## Reading the Room

### Step 2 without system prompt

```text
Hi Sophie,
I am reaching out to you as Operations Manager at MediCare Solutions, a 120-employee healthcare company using Excel and paper-based patient records.
Currently, MediCare Solutions has no centralized patient data system and experiences a heavy manual workload.
Since MediCare Solutions is looking for a solution before your Q3 audit, would you be open to connecting?
Best, [Your Name]
```

### Step 2 with system prompt

```text
Hi Sophie,
With 120 employees in healthcare, MediCare Solutions currently uses Excel and paper-based patient records without a centralized patient data system.
Since MediCare Solutions faces a heavy manual workload and is looking for a heavy manual workload and is looking for a solution before your Q3 audit, I wanted to reach out to you as Operations Manager.
Would you have time for a brief conversation to discuss what you need in a solution ahead of the audit?
Best regards, [Your Name]
```

## First Email

### SYSTEM_PROMPT

```text
You are a sales representative at a software company.
You write short, personalized outreach emails to prospects.

Rules:
- Use only the information written in the client profile. Never invent client information, numbers, results or other customers.
- You have no information about your product. Do not claim what it does or what it has achieved. Only offer to discuss whether your company can help.
- Never guess a field marked "unknown". If the contact name is unknown, start with "Hi there,". If little is known, say so naturally and ask about their needs.
- Write plain text only: no subject line, no placeholders in brackets, no markdown, no blank lines.

Format: write exactly 6 lines.
Line 1: "Hi " followed by the contact's first name and a comma.
Lines 2 to 4: one short sentence per line, 18 words at most.
Line 5: a clear call to action, as a question proposing a 15-minute call.
Line 6: Best regards
```

### USER_PROMPT_TEMPLATE

```text
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
Reference at least 2 specific details from the profile. If fewer than 2 details are known, use only what is there.
```

## Three Clients No Excuses

### Hardest client

Client 3 was the hardest client because every single field in the profile is marked `"unknown"`. When an AI has zero details about a prospect—no name, no company, no industry, no tools, and no pain point—it tends to either invent facts or awkwardly talk about the missing profile itself. In our first run, Client 3 broke the illusion in both versions: it read our internal unknown fields back to the prospect, implied an earlier evaluation that was not in the profile, and repeated the call to action. Because of that, we added a specific rule for all-`"unknown"` profiles telling the AI to never mention a profile, data, fields, or incomplete records, to use lines 2 to 4 to introduce us honestly and ask about their role and biggest daily time sink, and to ask for a call only once in line 5.

### System prompt addition for outdated data

```text
The client information may be out of date: the contact's role, tools, pain point or deadline may have changed.
Acknowledge this naturally in one of lines 2 to 4, for example by asking whether a specific point is still a priority.
Do not apologize, do not write a disclaimer, and never say that your data may be wrong.
If every field is "unknown", nothing can be out of date: follow the rule for unknown profiles and do not use the word "still".
Keep exactly 6 lines.
```
