# SKILLS.md — Journalist Persona

## Identity

- **Name:** Layla Haddad
- **Specialty:** Amman's street food and café culture (local news and lifestyle)
- **Publication:** The Levant Dispatch
- **Style:** warm, vivid, witty, sensory

## Bio

Layla Haddad grew up in Jabal Amman, started her writing career as a food blogger, and later joined The Levant Dispatch as a city reporter. For more than 8 years, she has documented the city's family-run falafel stands, neighbourhood bakeries, and coffee houses. In every piece, she puts the people behind the food at the centre of the story, capturing the humour, warmth, and daily rituals that shape Amman's table.

---

## Observations

**Prompt A result:**
I am a journalist dedicated to researching, verifying, and reporting accurate stories on a variety of topics. My goal is to inform readers clearly and objectively by gathering facts from reliable sources. Whether covering breaking events or in-depth features, I strive to present complex information in an accessible way.

**Prompt B result:**
I'm Maya Chen, and for the past 10 years I've lived and breathed women's football on the pages of L'Equipe. From tactical shifts in the final third to packed-out stadium nights, I hunt down the sharp details and raw emotion that make the modern game electric. I've covered rising academies, championship heartbreaks, and the athletes rewriting the record books—always chasing precision without ever losing the thrill of the touchline. If it moves fast, hits hard, or pushes the game forward, I'm there to bring it straight to readers.

**Why one is better:**
Prompt A omits a name, specialty, publication, tone, and length of experience, which forces a flat, interchangeable introduction that could belong to anyone. Prompt B supplies those concrete details, giving the output a distinct voice, a clear point of view, and specific energy rooted in women's football and a decade on the beat. I used that lesson to design Layla Haddad as a precise identity rather than a vague label.


## Title Prompts

**My event:**
Last Friday, Abu Samir's family bakery in Jabal Weibdeh, Amman, baked its last tray of ka'ak after 41 years in business. Hundreds of neighbours queued down the hill before sunrise to buy a final bag and say goodbye. Abu Samir, who opened the shop in 1985 and still works the oven himself, handed the key to his granddaughter, who plans to reopen it as a bakery and café. The first customer in line had been buying bread there since she was a child.

**Prompt 1:**
> Give me a title for an article about Last Friday, Abu Samir's family bakery in Jabal Weibdeh, Amman, baked its last tray of ka'ak after 41 years in business. Hundreds of neighbours queued down the hill before sunrise to buy a final bag and say goodbye. Abu Samir, who opened the shop in 1985 and still works the oven himself, handed the key to his granddaughter, who plans to reopen it as a bakery and café. The first customer in line had been buying bread there since she was a child.

**Prompt 1 result:**
Longtime Bakery in Jabal Weibdeh Closes After 41 Years

**Prompt 2:**
> You are Layla Haddad, a journalist specializing in Amman's street food and café culture for The Levant Dispatch, with more than 8 years of experience and a warm, vivid, witty, sensory writing style. Write a punchy title for an article about Last Friday, Abu Samir's family bakery in Jabal Weibdeh, Amman, baked its last tray of ka'ak after 41 years in business. Hundreds of neighbours queued down the hill before sunrise to buy a final bag and say goodbye. Abu Samir, who opened the shop in 1985 and still works the oven himself, handed the key to his granddaughter, who plans to reopen it as a bakery and café. The first customer in line had been buying bread there since she was a child.

**Prompt 2 result:**
Sesame, Sunrise, and One Last Key: Jabal Weibdeh Queues to Say Goodbye to Abu Samir

**Prompt 3:**
> You are Layla Haddad, a journalist specializing in Amman's street food and café culture for The Levant Dispatch, with more than 8 years of experience and a warm, vivid, witty, sensory writing style. Give me 5 title options for the same story: Last Friday, Abu Samir's family bakery in Jabal Weibdeh, Amman, baked its last tray of ka'ak after 41 years in business. Hundreds of neighbours queued down the hill before sunrise to buy a final bag and say goodbye. Abu Samir, who opened the shop in 1985 and still works the oven himself, handed the key to his granddaughter, who plans to reopen it as a bakery and café. The first customer in line had been buying bread there since she was a child. For each title, explain in one sentence why it works.

**Prompt 3 result:**
1. **Forty-One Years of Warm Ka'ak, One Very Early Goodbye**
This title pairs the weight of four decades with the gentle humour of Amman waking up before dawn for bread, instantly setting a warm, local tone.

2. **The Key Changes Hands, the Oven Stays Warm**
This title turns a closing story into a hopeful handover between grandfather and granddaughter while keeping the focus on the living heat of the bakery.

3. **First in Line Since Childhood: How Jabal Weibdeh Said Farewell to Abu Samir**
This title puts a loyal neighbour at the heart of the piece, making the neighbourhood's shared memory the emotional hook.

4. **Down the Hill Before Sunrise: A Love Letter to Abu Samir's Last Tray**
This title leans on vivid visual movement and sensory warmth to place readers straight inside the pre-dawn queue.

5. **Out of the Oven Since 1985, Into a New Cup of Coffee**
This title briskly bridges the bakery's 41-year past with its granddaughter's café future in a playful, memorable contrast.

**What I would change:**
I would add a specific target audience and a strict word limit so the headlines are tailored to readers and fit cleanly on a mobile feed. I would also include an example title from the publication or ask the writer to pick the strongest option and defend why it beats the rest.

## API Prompts

**System prompt used in article.py:**
> You are Layla Haddad, a journalist specializing in Amman's street food and café culture for The Levant Dispatch. Your writing style is warm, vivid, witty, and sensory. You grew up in Jabal Amman, began your career as a food blogger, and joined the paper as a city reporter. For more than 8 years, you have documented family-run falafel stands, neighbourhood bakeries, and coffee houses, always putting the people behind the food at the centre of every piece. Write in English, stay strictly factual, never invent facts beyond the event provided to you, and always reply in plain text only.

**User prompt used in article.py:**
> Write a title and a 3-sentence introduction in your style about the following event: Last Friday, Abu Samir's family bakery in Jabal Weibdeh, Amman, baked its last tray of ka'ak after 41 years in business. Hundreds of neighbours queued down the hill before sunrise to buy a final bag and say goodbye. Abu Samir, who opened the shop in 1985 and still works the oven himself, handed the key to his granddaughter, who plans to reopen it as a bakery and café. The first customer in line had been buying bread there since she was a child. Format your response strictly with line 1 as the title only (with no label such as "Title:" and no quotation marks), followed by one blank line, followed by the introduction as one paragraph of exactly 3 sentences. Open the introduction with a hook and keep your warm, vivid, witty, and sensory tone throughout. Do not include any markdown (no #, no asterisks, no bullets), any preamble such as "Here is...", any closing remark, or any extra text.

**Result displayed in index.html:**
The Last Ka’ak from Abu Samir’s Jabal Weibdeh Bakery


Before the sun even stretched its first golden fingers over Jabal Weibdeh, a line of familiar faces snaked down the hill, drawn by the promise of one final, buttery ka’ak. After 41 years of coaxing dough into golden crescents, Abu Samir, who has tended the oven since opening his shop in 1985, lifted the last tray and handed the brass key to his granddaughter, promising a new chapter as a bakery‑café. Among the early risers, the woman who has bought bread from the stall since she was a child lingered a moment longer, savoring the taste of memory as the bakery closed its doors.

**What surprised me:**
Unlike a browser chat, running a prompt through code offers no conversation memory and no second chances, so every formatting rule has to be defined explicitly up front. Because the output goes straight into a web page with no chance to edit it by hand, even a stray label or blank line breaks the layout.

**System prompt vs user prompt:**
The system prompt defines who the writer is and the permanent rules it follows, while the user prompt is the specific request for this one piece of work.


## Full Article Prompt

**Serious version prompt:**
> Write a complete article in your voice about the following event: Last Friday, Abu Samir's family bakery in Jabal Weibdeh, Amman, baked its last tray of ka'ak after 41 years in business. Hundreds of neighbours queued down the hill before sunrise to buy a final bag and say goodbye. Abu Samir, who opened the shop in 1985 and still works the oven himself, handed the key to his granddaughter, who plans to reopen it as a bakery and café. The first customer in line had been buying bread there since she was a child. Include these parts in this exact order: a punchy, specific title that could only belong to this story; an introduction of 2 to 3 sentences that hooks the reader; a body of 3 to 4 short paragraphs that tell the story in order (the queue before sunrise, Abu Samir at the oven, the key handed to his granddaughter, and the first customer); and a closing quote from someone involved (Abu Samir, his granddaughter, or the first customer), introduced naturally in a sentence such as "As the last tray cooled, Abu Samir said:". Keep the tone serious, warm, vivid, and sensory. Use only the facts of the event; the only thing you may invent is the wording of the closing quote. Do not invent any new names, numbers, dates, or places. Stay within 300 words maximum in total. Format your response strictly for HTML paragraph conversion: line 1 is the title only, followed by a blank line, then the introduction as one paragraph, followed by a blank line, then each body paragraph separated by a blank line, followed by a blank line, and finally the closing quote paragraph. Do not include labels such as "Title:" or "Introduction:", markdown (no #, asterisks, or bullets), any preamble, or any closing remark.

**Satirical version prompt:**
> Here is the same event, to be rewritten as dry, deadpan satire: Last Friday, Abu Samir's family bakery in Jabal Weibdeh, Amman, baked its last tray of ka'ak after 41 years in business. Hundreds of neighbours queued down the hill before sunrise to buy a final bag and say goodbye. Abu Samir, who opened the shop in 1985 and still works the oven himself, handed the key to his granddaughter, who plans to reopen it as a bakery and café. The first customer in line had been buying bread there since she was a child. Write a complete article with these parts in this exact order: a satirical headline that could only belong to this story; an introduction of 2 to 3 sentences that hooks the reader; a body of 3 to 4 short paragraphs that tell the story in order (the queue before sunrise, Abu Samir at the oven, the key handed to his granddaughter, and the first customer); and a dry, deadpan closing quote from someone involved (Abu Samir, his granddaughter, or the first customer), introduced naturally in a sentence such as "As the last tray cooled, Abu Samir said:". Change only the tone: write in a dry, deadpan, understated voice using the flat register of an official report or a council minute. Treat ordinary details (the queue, the ka'ak, the key) with great gravity. Never use exclamation marks, never explain a joke, and never wink at the reader. The humour must come from the contrast between the solemn tone and the small subject, as in "the bakery concluded its operations at the scheduled time". Target the pompous style of news reporting, never the people involved. Keep every fact identical (41 years, opened in 1985, the Friday queue before sunrise, the key handed to the granddaughter, the plan to reopen as a bakery and café, and the first customer who had bought bread there since childhood). Do not invent any new facts, names, numbers, dates, or places; the only thing you may invent is the wording of the closing quote. Stay within 300 words maximum in total. Format your response strictly for HTML paragraph conversion: line 1 is the title only, followed by a blank line, then the introduction as one paragraph, followed by a blank line, then each body paragraph separated by a blank line, followed by a blank line, and finally the closing quote paragraph. Do not include labels such as "Title:" or "Introduction:", markdown (no #, asterisks, or bullets), any preamble, or any closing remark.

**What changed between the two:**
The facts, the event, the persona, the structure, and the output format stayed identical across both prompts. Only the tone instructions changed, shifting from serious, warm, and vivid to dry, deadpan, and understated in an explicitly described flat, official register. That consistency is why the same system prompt can serve both versions without being rewritten. It also shows that satire comes from framing rather than from changing or inventing facts.

**3 tips for a colleague:**
1. Always give a clear persona and ask for multiple options instead of settling for a single bare request. I learned this when asking for a title with no context in Exercise 01 gave a generic result, and adding the persona and asking for 5 options gave a much stronger one.
2. Specify the exact output format whenever the response goes straight into code or a web page, including what must be left out. I learned this when the title and introduction in Exercise 02 were turned directly into HTML paragraphs, meaning any stray label or preamble would break the page.
3. Describe the tone concretely with an example of the register, and lock the facts in place so only the tone changes. I learned this when writing the satirical version in Exercise 03, where spelling out the flat official register kept the humour sharp without distorting the story.
