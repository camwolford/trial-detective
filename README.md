# Trial Detective

**A hands-on demo of what AI agents can do with a real research question and best practices.**

This repository was made for a workshop at the Cardiovascular Epidemiology Unit, University of Cambridge: *Practical use of AI agents for health data science*.

If you found this by accident, welcome. It works on its own.

> **This is a teaching demo, not research.**

## How this works

You try a research task yourself, then give the same task to an AI agent, then compare the two. The agent guides you through it:

1. Open one of the recommended agents below.
2. Paste in this message: `Go to https://github.com/camwolford/trial-detective and guide me through it.`
3. Follow its lead. It takes you through the rounds below one at a time, waits for you between them, and suggests what to look at next.

## The task

> **How has the UK compared with the United States, Germany, France and China in running cardiovascular clinical trials over the last 20 years? Show me in a chart, and tell me what the data suggests about any trends.**

There is no data in this repository. Finding it is part of the task.

## The rounds

**Round 1: you (10 minutes).** Answer the question without AI. Search, download, use Excel, code, etc. Note how far you got.

**Round 2: your agent (10 minutes).** Ask your agent the same question. Ask it to make a plan first, and approve it going online when it asks.

**Round 3: compare.** How far did each of you get? Does your agent agree with your result? Where do they differ, which is right, and how would you know? Did the agent decide anything without telling you? There is a checklist for this in [`tasks/3-compare.md`](tasks/3-compare.md).

**Round 4: with a skill.** In the same conversation, ask your agent to answer the question again using a written method, and see what changes. Do it if there is time, or at home. See [`tasks/4-with-a-skill.md`](tasks/4-with-a-skill.md).

## Recommended agents

A free account is enough for any of these.

- **Claude desktop app (recommended).** In Settings, then Capabilities, switch on code execution and file creation, and allow it to use the internet. Without that it cannot fetch the data. **Claude Code** also works if you have it.
- **GitHub Copilot.** Install the VS Code desktop app and the GitHub Copilot extension, and set the chat to **Agent**.
- **ChatGPT desktop app.** If it suggests switching to its work or coding mode (**Codex**), accept.

If a setting is not where this says, ask the tool itself, for example "How do I let you run code and use the internet?".

Whichever you use, set it to ask before it edits files, runs commands or goes online. You'll click approve more often, and you'll see exactly what it does.

## What's in here

| Path | What it is |
|---|---|
| `tasks/` | The rounds, one file each |
| `AGENTS.md` / `CLAUDE.md` | Instructions that tell an AI agent how to guide you through this |
| `data/`, `analysis/`, `outputs/` | Empty. Your agent saves what it downloads, the code it writes, and its results here. |

The Round 4 skill (written instructions that teach an agent to query ClinicalTrials.gov properly) is kept on a [separate branch](https://github.com/camwolford/trial-detective/tree/round-4/skills/clinicaltrials-gov), so that your agent does not read it before Round 4.

Made by Campbell Wolford (Cardiovascular Epidemiology Unit, University of Cambridge) to show what working with an AI agent is like.
