# Round 4: with a skill (take home)

In Round 2 your agent worked out for itself how to use ClinicalTrials.gov. Some of its choices were good, some were lucky, and another agent would probably have made different ones.

A **skill** is a short set of written instructions that an agent reads before it starts, so it does a job the same careful way every time. This repository has one in [`skills/clinicaltrials-gov/`](../skills/clinicaltrials-gov/SKILL.md). It explains how to query the registry properly, what each field means, and what the data can't tell you. Open it and read it: it is plain text.

## What to do

1. Start a new conversation with your agent, so it doesn't remember Round 2.
2. Ask it:

   > Read the skill in `skills/clinicaltrials-gov/` and use it to answer this: How has the UK compared with the United States, Germany, France and China in running cardiovascular clinical trials over the last 20 years? Show me in a chart, and tell me what the data suggests about any trends.

3. Compare the result with Round 2.

## What to look for

- Did the numbers change? Why?
- Did the agent tell you things it didn't mention before, such as trials with no country recorded, or the other registries that UK and Chinese trials use?
- Was it quicker, or more careful, or both?
- If a colleague runs the same thing, do you now get the same answer?

## Going further

- **Make the skill automatic.** Copy the `clinicaltrials-gov` folder into your agent's skills folder (for example `.claude/skills/` for Claude Code, or `.agents/skills/` for Codex and Copilot) and it will be picked up whenever a task needs it, without you asking.
- **Write your own.** Think of a task in your own work where the method matters and is easy to get wrong: how your group defines an outcome, cleans a dataset, or lays out a table. Ask your agent to help you write that down as a skill. It is a methods section, written for the agent.
