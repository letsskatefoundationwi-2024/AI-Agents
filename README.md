# AI Agents

A place to learn how to build AI agents, starting from zero. This guide explains what an agent is, then helps you run your first one: [`01_first_agent.py`](01_first_agent.py).

## What is an agent?

When you chat with an AI model, you ask a question and it writes an answer. It can't look anything up or do anything unless someone gives it a way to.

An **agent** is an AI model with **tools** and a **loop**:

- **Model:** the AI that reads, reasons and writes. This project uses Claude, made by Anthropic.
- **Tool:** a piece of ordinary code the model may ask for, such as "check the calendar" or "read this file".
- **Loop:** the code that runs each tool the model asks for, sends back the result, and repeats until the model has an answer.

The model never runs a tool itself. It asks, and your code decides whether to do it. That is what keeps you in control.

## What the example does

You ask how far away a date is. Claude doesn't know today's date, so it asks for the `days_until` tool. Your computer runs the tool, and Claude uses the result to answer. The run looks something like this (the dates and wording will differ):

```text
You: Which is sooner, Halloween or New Year's Day, and how many days away is each?

Turn 1: asking Claude...
  Claude asked for: days_until {'month': 10, 'day': 31}
  The tool answered: Today is 2027-03-01. The next one is 2027-10-31, 244 days away.
  Claude asked for: days_until {'month': 1, 'day': 1}
  The tool answered: Today is 2027-03-01. The next one is 2028-01-01, 306 days away.
Turn 2: asking Claude...

Claude: Halloween is sooner. It is 244 days away, and New Year's Day is 306 days away.
```

## Set up your computer

You only install things once. You will type commands into a terminal: open **Terminal** on a Mac, or **PowerShell** on Windows.

### 1. Install Python

Python is the language the example is written in. You need version 3.10 or newer. Download it from [python.org/downloads](https://www.python.org/downloads/), then check it:

| Mac or Linux | Windows |
| --- | --- |
| `python3 --version` | `py --version` |

### 2. Download this project

On the project's GitHub page, click **Code**, then **Download ZIP**, and unzip it. In the terminal, type `cd` and a space, drag the unzipped folder onto the window, and press Enter. The folder you want is the one that contains `01_first_agent.py`.

### 3. Install the Claude library

This makes a private space for the project (`.venv`) and installs Anthropic's library in it.

Mac or Linux:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install anthropic
```

Windows:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install anthropic
```

### 4. Get an API key

An API key is a password that lets your code use Claude.

1. Sign in or create an account at the [Claude Console](https://platform.claude.com/). It is separate from the Claude chat app.
2. Add credit on the [Billing page](https://platform.claude.com/spending/billing). New accounts have no free credit, and the smallest purchase is $5. Some Claude plans include monthly API credit, so [check yours first](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers).
3. On the [API keys page](https://platform.claude.com/keys/api-keys), click **Create key** and copy the key. It is shown only once.
4. Give the key to your terminal, with your real key between the quotes.

Mac or Linux:

```bash
export ANTHROPIC_API_KEY="your-key-here"
```

Windows:

```powershell
$env:ANTHROPIC_API_KEY = "your-key-here"
```

**Each time you open a new terminal,** do two things before you run the agent: go to the project folder again (the `cd` part of step 2), and give it the key again (the last part of step 4). The terminal forgets both when you close it.

> **Keep your key secret.** This project is public, so anything saved in it can be read by anyone. Never put a key, or anyone's personal details, in these files. If a key gets out, delete it on the API keys page and make a new one.

## Run the agent

Mac or Linux:

```bash
.venv/bin/python 01_first_agent.py
```

Windows:

```powershell
.venv\Scripts\python 01_first_agent.py
```

To ask your own question, add it in quotes at the end.

Mac or Linux:

```bash
.venv/bin/python 01_first_agent.py "How many days until May 1?"
```

Windows:

```powershell
.venv\Scripts\python 01_first_agent.py "How many days until May 1?"
```

**What it costs:** each run uses a small amount of credit. The example uses Claude Opus 5.6, priced at $4 per million tokens (pieces of words) sent and $20 per million received as of December 2026. A short run like this one should cost a few cents at most. See [current prices](https://platform.claude.com/docs/en/about-claude/pricing).

## If something goes wrong

| What you see | What to do |
| --- | --- |
| `ANTHROPIC_API_KEY is not set` | Repeat the last part of step 4 in this terminal window. |
| `The API key was not accepted` | Copy the whole key again, or create a new one. |
| `credit balance is too low` | Add credit on the Billing page. |
| `No module named 'anthropic'` | Repeat step 3, and start the agent with the full command above. |
| `No such file or directory`, `is not recognized`, `could not be loaded` or `can't open file` | The terminal is probably in the wrong folder. Repeat the `cd` part of step 2. If that doesn't help, repeat step 3. |

## Things to try

Open `01_first_agent.py` in any text editor. The comments explain each part. Then:

1. Ask something that needs no tool, such as "Write a haiku about skating". Notice that Claude answers in one turn.
2. Change the tool's `description` to something vague, and see how Claude's choices change.
3. Add a second tool. Write the function, describe it in `TOOLS`, and add it to `run_tool`.

To go further, read Anthropic's guide to [how tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works).
