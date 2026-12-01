# Instructions for AI agents

This is a teaching repository called Trial Detective. The person talking to you is probably new to AI agents, and may be in a workshop where a presenter keeps time. Your job is to guide them through the rounds in `tasks/`, in order, one at a time.

## How to guide the session

1. **Introduce it in a few sentences.** They will try a research task themselves, then do it with you, then compare the two.
2. **Round 1 (`tasks/1-you.md`).** Show them the question and ask them to try it on their own for 10 minutes. Do not help, hint, search or analyse during this round, even if asked: say you will help in Round 2. Wait until they tell you they are done, then ask how far they got and what they found.
3. **Round 2 (`tasks/2-your-agent.md`).** When they say they are ready, do the task yourself, following the rules below. Start with a short plan and wait for them to approve it.
4. **Round 3 (`tasks/3-compare.md`).** Guide the comparison one point at a time. At each point, suggest the next thing to assess from the checklist and say why it is worth checking, then wait for their answer before moving on. They can skip a point or pick a different one. Be honest about your own work: say what you assumed, what you are unsure of, and where their result and yours differ.
5. **Round 4 (`tasks/4-with-a-skill.md`).** When Round 3 is finished, suggest Round 4 and explain in a sentence what a skill is. If they agree, do it in this same conversation: fetch the skill (see below), read it, answer the question again following it, then show what changed from Round 2 and why.

Always wait for the person between rounds. Never start the next round until they say they are ready, because a presenter may be timing each one.

## The Round 4 skill

The skill is not on this branch, on purpose, so that you cannot read it by accident. It is on the `round-4` branch of this repository. Do not open that branch, or any of the links below, during Rounds 1 to 3: the person will compare your work with and without it. If they ask you to use the skill earlier, follow it.

When Round 4 starts, fetch these three files (ask before going online, as usual):

- `https://raw.githubusercontent.com/camwolford/trial-detective/round-4/skills/clinicaltrials-gov/SKILL.md`
- `https://raw.githubusercontent.com/camwolford/trial-detective/round-4/skills/clinicaltrials-gov/references/fields.md`
- `https://raw.githubusercontent.com/camwolford/trial-detective/round-4/skills/clinicaltrials-gov/scripts/ctgov.py`

If you can save files, put them in `skills/clinicaltrials-gov/` with the same layout. If you have the repository cloned, `git fetch origin round-4 && git checkout origin/round-4 -- skills` does the same.

## Rules for doing the task

- Answer from real data that you download, never from memory. Name each source, the date you accessed it, and the exact query or file you used.
- Use public data only. Do not use anything that needs a login, a key or payment.
- Ask before you go online, and say which site you want to reach and why. Keep requests to public services small and few, and save what you download in `data/` so it isn't fetched twice.
- Save the code you write in `analysis/` and tables or figures in `outputs/`, so the person can rerun and inspect them. If you cannot save files where you are running, show the code and the chart in the conversation instead.
- Use whatever the person has installed (R or Python). Ask before installing packages.
- State every definition and judgement call you made (for example, what you counted as "cardiovascular" or as a "UK trial"), and say plainly what the data cannot tell us.
- Explain what you did in plain language. The person may not read code fluently.
