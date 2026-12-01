# Round 4: with a skill

In Round 2 your agent worked out for itself how to use ClinicalTrials.gov. Some of its choices were good, some were lucky, and another agent would probably have made different ones.

A **skill** is a short set of written instructions that an agent reads before it starts, so it does a job the same careful way every time. This repository has one, kept on a [separate branch](https://github.com/camwolford/trial-detective/tree/round-4/skills/clinicaltrials-gov/SKILL.md) so that your agent could not read it before now. It explains how to query the registry properly, what each field means, and what the data can't tell you. Open it and read it: it is plain text.

## What to do

Stay in the same conversation, so your agent can compare with what it did in Round 2.

1. Ask it:

   > Fetch the Round 4 skill, read it, and use it to answer the same question again. Then show me what changed from Round 2, and why.

   Your agent knows where the skill is. If it does not, give it this link: `https://github.com/camwolford/trial-detective/tree/round-4/skills/clinicaltrials-gov`

2. Compare the two results.

## What to look for

- Did the numbers change? Why?
- Did the agent tell you things it didn't mention before, such as trials with no country recorded, or the other registries that UK and Chinese trials use?
- Was it quicker, or more careful, or both?
- If a colleague runs the same thing, do you now get the same answer?

## Going further

- **Make the skill automatic.** Download the `clinicaltrials-gov` folder from that branch and copy it into your agent's skills folder (for example `.claude/skills/` for Claude Code, or `.agents/skills/` for Codex and Copilot) and it will be picked up whenever a task needs it, without you asking.
- **Write your own.** Think of a task in your own work where the method matters and is easy to get wrong: how your group defines an outcome, cleans a dataset, or lays out a table. Ask your agent to help you write that down as a skill. It is a methods section, written for the agent.
