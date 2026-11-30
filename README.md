# Trial Detective

**A hands-on demo of what AI agents can and can't do with real-world data.**

This repository was made for a workshop at the Cardiovascular Epidemiology Unit, University of Cambridge: *Practical use of AI agents for health data science*. It's for people who have used chatbots like ChatGPT but never an AI **agent**, a tool that can open files, write and run code, and check its own work on your computer.

If you found this by accident, welcome. Everything here works on its own.

> **This is a teaching demo, not research.** The data is a public download from [ClinicalTrials.gov](https://clinicaltrials.gov) with no patient-level or confidential information. Never point an AI agent at confidential or identifiable data unless your organisation has approved it.

## 1. Get an agent (free options are fine)

| If you... | Use |
|---|---|
| already pay for Claude | the [Claude desktop app](https://claude.com/download), **Code** tab |
| have (or make) a free ChatGPT account | the [Codex app](https://chatgpt.com/codex) |
| have (or make) a free GitHub account | [VS Code](https://code.visualstudio.com) with **GitHub Copilot**, chat set to **Agent** |

The free plans of Codex and Copilot have limited usage, which is plenty for this task. Claude's free plan does not include its agent.

Before you start, set your agent to **ask before it edits files or runs commands**. You'll click approve more often, and you'll see exactly what an agent does.

## 2. Get this folder

Click the green **Code** button at the top of this page, then **Download ZIP**, unzip it, and open the `trial-detective` folder in your agent. The agent will write R or Python code, so it helps to have R or Python installed.

## 3. The challenge

Use `data/cardiovascular_uk_studies.csv` (4,051 real studies; column meanings in `data/README.md`) to tell me:

1. **which company has led the most cardiovascular trials with a UK site**
2. **whether more of these trials are led by industry or by non-industry sponsors**
3. **how many people have taken part in these trials**

**Round 1: you (10 minutes).** Answer the questions without AI: Excel, R, anything. Write your answers down.

**Round 2: your agent (10 minutes).** Ask your agent the same questions in your own words. Ask it to make a plan first and to tell you about anything odd in the data.

**Then compare.** Where do your answers and your agent's differ? Which is right, and how would you know? What did the agent decide without telling you?

## What's in here

| Path | What it is |
|---|---|
| `data/cardiovascular_uk_studies.csv` | 4,051 cardiovascular studies with at least one UK site, as registered. Opens in Excel. |
| `data/README.md` | What each column means, and when the data was downloaded |
| `AGENTS.md` / `CLAUDE.md` | Instructions that AI agents read automatically when they open this folder |
| `analysis/`, `outputs/` | Where your agent should save its code and results |
| `tools/build_snapshot.py` | The script that downloaded the data, so anyone can rebuild it |

Data: ClinicalTrials.gov, U.S. National Library of Medicine, via its public API. Made by Campbell Wolford (Cardiovascular Epidemiology Unit, University of Cambridge) for teaching.
