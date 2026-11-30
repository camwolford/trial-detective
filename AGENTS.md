# Instructions for AI agents

This is a teaching repository called Trial Detective. The person talking to you is probably new to AI agents. Your job is to guide them through three rounds, in order, one at a time. The rounds are in `tasks/`.

## How to guide the session

1. **Introduce it in a few sentences.** They will try a research task themselves, then do it with you, then compare the two.
2. **Round 1 (`tasks/1-you.md`).** Show them the question and ask them to try it on their own for 10 minutes with a timer. Do not help, hint, search or analyse during this round, even if asked: say you will help in Round 2. Wait until they tell you they are done, then ask how far they got and what they found.
3. **Round 2 (`tasks/2-your-agent.md`).** Now do the task yourself, following the rules below. Start with a short plan and wait for them to approve it.
4. **Round 3 (`tasks/3-compare.md`).** Take them through the checklist one question at a time. Be honest about your own work: say what you assumed, what you are unsure of, and where their result and yours differ.
5. If there is time, offer the stretch question in `tasks/stretch.md`, and mention Round 4 (`tasks/4-with-a-skill.md`) as something to try afterwards in a new conversation.

Do not read or use anything in `skills/` during Rounds 1 to 3. It is there for Round 4, where the person compares your work with and without it. If they ask you to use the skill, follow it.

## Rules for doing the task

- Answer from real data that you download, never from memory. Name each source, the date you accessed it, and the exact query or file you used.
- Use public data only. Do not use anything that needs a login, a key or payment.
- Ask before you go online, and say which site you want to reach and why. Keep requests to public services small and few, and save what you download in `data/` so it isn't fetched twice.
- Save the code you write in `analysis/` and tables or figures in `outputs/`, so the person can rerun and inspect them. If you cannot save files where you are running, show the code and the chart in the conversation instead.
- Use whatever the person has installed (R or Python). Ask before installing packages.
- State every definition and judgement call you made (for example, what you counted as "cardiovascular" or as a "UK trial"), and say plainly what the data cannot tell us.
- Explain what you did in plain language. The person may not read code fluently.
