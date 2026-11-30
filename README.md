# Trial Detective

**A hands-on demo of what AI agents can and can't do with a real research question.**

This repository was made for a workshop at the Cardiovascular Epidemiology Unit, University of Cambridge: *Practical use of AI agents for health data science*. It's for people who have used chatbots like ChatGPT but never an AI **agent**, a tool that can search for data, download it, write and run code, and check its own work on your computer.

If you found this by accident, welcome. Everything here works on its own.

> **This is a teaching demo, not research.** It uses public data only. Never point an AI agent at confidential or identifiable data unless your organisation has approved it.

## The question

> **How does the UK compare with the United States, Germany, France and China in running cardiovascular clinical trials over the last 20 years? Show me in a chart, and tell me what the data suggests about why.**

There is no data in this repository. Finding it is part of the job.

## How to play

**Round 1: you (15 minutes).** Answer the question without AI. Search, download, count, chart: whatever you can manage. Note how far you got.

**Round 2: your agent (15 minutes).** Open this folder in your agent and ask it the same question in your own words. Ask it to make a plan first, and approve it going online when it asks.

**Then compare.** How far did each of you get? Does your agent agree with your neighbour's? Where they differ, which is right, and how would you know? What did the agent decide without telling you?

Finished early? Try the stretch question in [`tasks/`](tasks/).

## Get an agent (free options are fine)

| If you... | Use |
|---|---|
| already pay for Claude | the [Claude desktop app](https://claude.com/download), **Code** tab |
| have (or make) a free ChatGPT account | the [Codex app](https://chatgpt.com/codex) |
| have (or make) a free GitHub account | [VS Code](https://code.visualstudio.com) with **GitHub Copilot**, chat set to **Agent** |

The free plans of Codex and Copilot have limited usage, which should be enough for this. Claude's free plan does not include its agent.

Then:

1. Click the green **Code** button at the top of this page, then **Download ZIP**, and unzip it.
2. Open the `trial-detective` folder in your agent.
3. Set the agent to **ask before it edits files, runs commands or goes online**. You'll click approve more often, and you'll see exactly what it does.

The agent will write R or Python code, so it helps to have one of them installed.

## What's in here

| Path | What it is |
|---|---|
| `tasks/` | The main question and a harder stretch question |
| `AGENTS.md` / `CLAUDE.md` | Ground rules that AI agents read automatically when they open this folder |
| `data/`, `analysis/`, `outputs/` | Empty. Your agent saves what it downloads, the code it writes, and its results here. |

Made by Campbell Wolford (Cardiovascular Epidemiology Unit, University of Cambridge) for teaching.
