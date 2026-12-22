# Week 4: Tool use agents

Two command-line agents where Claude calls my own Python functions.

## 1. agent.py: first agent with two tools
- `get_weather` (fake data) and `save_note` (writes to notes.txt)
- A capped agent loop (max 10 turns) that runs the tools Claude asks for

## 2. expenses.py: personal expense assistant
Log and check spending by chatting:

```
You: I spent 12.50 on lunch and 3 euros on the bus
  [calling add_expense with {'amount': 12.5, 'category': 'food', 'note': 'lunch'}]
  [calling add_expense with {'amount': 3, 'category': 'transport', 'note': 'bus'}]
Claude: Saved both expenses...
```

- **3 tools:** `add_expense`, `list_expenses`, `total_by_category`, backed by a CSV file
- **Fixed categories** using an enum: food, transport, rent, fun, other
- **Safety rule:** expenses over 1000 EUR need the user's confirmation
- **Error handling:** tools return helpful messages instead of crashing
- **Totals are calculated in Python**, never guessed by the model

## How to install
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
Create a `.env` file containing `ANTHROPIC_API_KEY=your-key`.

## How to run
```bash
python agent.py
python expenses.py
```