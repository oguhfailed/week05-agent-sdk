# Week 5: Claude Agent SDK

Three small agents built with the Claude Agent SDK, compared with the hand-written agent from Week 4.

## What's here
- `first_agent.py`: a read-only agent (Read, Glob, Grep) that describes the Python files in a folder
- `fix_agent.py`: an agent that can also edit files; it found and fixed a planted bug in `practice/expenses.py`
- `report_agent.py`: reads sales CSVs and writes a report (see below)
- `practice/`: a safe copy of my Week 4 expense assistant for the agents to work on

## Mini project: sales report agent
`report_agent.py` reads four weeks of sales CSVs in `sales_report/sales/` and writes `sales_report/report.md` with:
- revenue per week
- best and worst product
- a paragraph on the unusual week (week 3), without claiming to know the cause

I checked every number against my own calculations; all were correct.
The agent also flagged dates in the future, which I hadn't asked it to check. Useful, but a reminder that agents act beyond the prompt.

## What the SDK did for me
- Ran the whole agent loop: no `for turn in range(10)`, no checking `stop_reason`, no sending tool results back.
- Gave me built-in tools for reading, searching, editing and writing files, so I wrote zero tool functions.
- Found the right file, function and bug on its own from a one-sentence description.

## What I gave up
- Less control: I didn't decide which file it opened or exactly what it changed.
- It did more than I asked (it changed the rounding in the bug fix), so I had to review everything.
- Harder to see exactly what is sent to the model at each step.

## When I'd use each
- **Hand-written tools (Week 4):** small, fixed jobs with clear actions, where I want full control.
- **Agent SDK:** open-ended work on files and code, where I don't know the steps in advance. Always on a copy, and always reviewing the changes.

## How to run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
Create a `.env` file containing `ANTHROPIC_API_KEY=your-key`, then:
```bash
python first_agent.py
python fix_agent.py
python report_agent.py
```