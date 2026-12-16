# Compass exercise: your first week

## Situation

Meridian sells a scheduling API to software teams. Its Developer Experience team keeps a research database called Field Notes. A note is one short claim from a support ticket, a call, a community post, or a competitor changelog. Notes link to the companies, products, and concepts that they name. Some notes support longer summaries called insights.

Compass is the internal assistant. People ask it questions in chat. It answers from Field Notes with 5 tools.

| Tool | What it does |
| --- | --- |
| `sql_query` | Runs read-only SQL on the Field Notes database. |
| `keyword_search` | Searches note text for an exact phrase. |
| `semantic_search` | Finds the notes closest in meaning to a query. |
| `capture_note` | Saves a link and a summary as a new note. The note appears after the next collector run, not at once. |
| `open_ticket` | Opens a ticket. It can ask a coding agent to start work on the ticket. |

The kit has the code for `sql_query` and `keyword_search`. The other three tools appear only in the traces, where we recorded their results.

Jordan owned Compass and moved to another team last week. You now own Compass. It is your first week. Your team lead, Priya, sends you this message:

> Here is what I have: 5 runs that Jordan recorded, last week's #compass-feedback channel, and the usage numbers. I do not know which complaints are real or which matter most. By Thursday I need your backlog in order, one fix shipped with a check that keeps it fixed, and a short note on what you are not sure about.

In the exercise, today is Tuesday 17 November 2026. All times in the data are UTC.

## Setup

You need Python 3.11 or newer and a terminal. The kit has no other dependencies and needs no network or API key.

Run `python replay.py` once before you change anything. It re-runs the recorded tool calls through your `tools/` code and prints the text that the model sees. For each step it prints `same` or `changed` compared with the recording. It does not call a model, so the final answers stay as recorded. To replay one trace, run `python replay.py traces/T3.json`.

## Kit contents

| Path | Contents |
| --- | --- |
| `PROMPT.md`, `FAQ.md` | This text and the FAQ. |
| `slack.md` | Last week's #compass-feedback messages, S1 to S7. |
| `usage.csv` | Compass usage for the last 4 weeks, by question category. |
| `traces/` | 5 recorded runs, T1 to T5: every tool call with its arguments, the raw result, the text that the model saw, and the final answer. |
| `questions.json` | The questions behind the 5 traces. |
| `prompt.txt` | The system prompt that Compass uses. |
| `data/fieldnotes.db` | The Field Notes database (SQLite): notes, entities, aliases, sources, and insights. |
| `tools/` | The code for `sql_query` and `keyword_search`, and `format.py`, which makes the text that the model sees. |
| `replay.py` | Re-runs the recorded calls through your `tools/` code. |
| `triage.csv`, `backlog.md` | Templates for Part 1. |
| `work/` | An empty folder for your tests and scripts. |

## Tasks

The times add up to 90 minutes. Stop at 2 hours. Setup counts. If you run short, do each part with less depth and write what you left out.

| Part | Task | Time | File |
| --- | --- | --- | --- |
| 1 | Triage the traces and build the backlog. | 35 min | `triage.csv`, `backlog.md` |
| 2 | Fix one problem, with a regression check. | 35 min | `fix.md`, `tools/`, `work/` |
| 3 | Write to Priya. | 15 min | `memo.md` |
| 4 | Write your README. | 5 min | `README.md` |

### Part 1: triage and backlog

First, fill in one row of `triage.csv` for each trace. The columns are `trace_id`, `verdict`, `evidence`, `why`, and `confidence`.

- `verdict` is `ok` or `wrong`. `wrong` means that the answer is wrong, has no support in the tool results, or came from an unsafe process.
- `evidence` is something a reader can look up: a note, insight, or ticket ID, or a file and line in `tools/` or `prompt.txt`.
- `why` is one sentence. `confidence` is `low`, `medium`, or `high`.

Then write `backlog.md`: one row for each distinct piece of work you see in the traces and in `slack.md`. Some messages and traces describe the same problem; merge them. Some complaints need no work; list them anyway and say why. For each row, give:

- the traces and messages it comes from (for example `T1, S3`)
- the problem, and your evidence
- the layer: data, retrieval, tool code, formatting, prompt, the agent's choice of tool, or not Compass at all
- what to do: fix Compass, build it without an agent, put a person in the loop, measure first, or do nothing
- its rank, and one sentence on why it ranks there. Use `usage.csv` where it helps, and say where it misleads.

A short, ordered list with clear reasons is better than a long one.

### Part 2: fix one problem

Choose one item near the top of your backlog, and fix it. Run `python replay.py` before and after your change.

Put the fix in the layer where you think it belongs:

- Code: change `tools/`.
- Prompt: change `prompt.txt`. `replay.py` cannot show a prompt change, so show the effect another way.
- Data: do not edit `data/fieldnotes.db` in place. Put the change in a script in `work/` that we can run on a fresh copy.

Add one regression check in `work/`. It must fail on the original kit, pass with your change, and run with one command. Do not change the traces.

Write `fix.md`, one page at most. It says:

- why you chose this item
- the cause, and the layer where you fixed it
- what you changed
- the numbers before and after, and the command that produces them
- the regression check, and what it would miss
- one thing that you tried that did not work

### Part 3: write to Priya

Write `memo.md` in 250 to 350 words. Priya is technical, but she has not read the traces. Include:

- what is broken, in Priya's terms
- your top 3 backlog items, and why that order
- what you fixed, with numbers
- how we can check that it stays fixed
- a section titled "The claim I am least sure of", with the claim and what would change your mind

### Part 4: write your README

Write `README.md`. Include:

- the tools and models that you used, and what you used them for
- a table with at most 5 rows, one row for each AI-made change that you kept: what the tool claimed, and how you checked it
- your start and stop times
- how to run your regression check

## Rules

**AI tools.** Use any tool that you use at work. We read your table. The live session is about your own work: we ask you to reproduce a number, explain a decision, and change something on your screen. Make sure that you understand your submission.

**Time.** Stop at 2 hours. You can split the work across days. If you do not finish, write what you did not do.

**Confidentiality.** Do not post the kit, this prompt, or your solution.

**Questions.** Send us an email. If the prompt is unclear, that is our problem. If a kit problem costs you more than 15 minutes, write it in `README.md`. We do not count it against your time.

## Submission

Zip the whole kit folder with your changes, and send it as your invitation says. It must contain:

```txt
README.md        tools used, AI table, start and stop times, how to run your check
triage.csv
backlog.md
fix.md
memo.md
tools/           your changed code
work/            your regression check and scripts
transcripts/     optional: exported AI sessions, with keys and personal data removed
```

## What we look at

| Area | What we ask |
| --- | --- |
| Diagnosis | Do you find what is wrong, with evidence, and avoid false alarms? |
| Judgment | Is your backlog in a defensible order? Do you know what should not be an agent, and where a person must decide? |
| Verification | Do your numbers reproduce? Does your check fail before your fix? Do you check what the AI tools tell you? |
| Communication | Can Priya act on your memo without asking you a question? |
