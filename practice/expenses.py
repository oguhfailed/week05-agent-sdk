import csv
from datetime import date
from pathlib import Path
from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

CSV_FILE = Path("expenses.csv")
CATEGORIES = ["food", "transport", "rent", "fun", "other"]


# ============================================================
# PART 1: the real functions (they read and write expenses.csv)
# ============================================================

def read_rows():
    """Return all saved expenses as a list of dictionaries."""
    if not CSV_FILE.exists():
        return []
    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def add_expense(amount, category, note="", confirmed=False):
    """Save one expense. Returns a message instead of crashing on bad input."""
    if amount <= 0:
        return "Error: the amount must be more than 0."
    if category not in CATEGORIES:
        return f"Error: category must be one of {CATEGORIES}."
    if amount > 1000 and not confirmed:
        # Safety rule: big amounts need the user's confirmation first
        return ("Not saved: this is a large expense (over 1000 EUR). "
                "Ask the user to confirm, then call again with confirmed=true.")

    new_file = not CSV_FILE.exists()
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["date", "amount", "category", "note"])  # header row
        writer.writerow([date.today().isoformat(), amount, category, note])
    return f"Saved: {amount} EUR for {category}."


def list_expenses(category=None):
    """Return saved expenses, optionally only one category."""
    rows = read_rows()
    if category:
        rows = [r for r in rows if r["category"] == category]
    return rows if rows else "No expenses found."


def total_by_category():
    """Add up the spending in each category."""
    totals = {}
    for r in read_rows():
        cat = r["category"]
        totals[cat] = totals.get(cat, 0) + float(r["amount"])  # add to the running total
    totals = {cat: round(amount, 2) for cat, amount in totals.items()}
    return totals if totals else "No expenses yet."


FUNCTIONS = {
    "add_expense": add_expense,
    "list_expenses": list_expenses,
    "total_by_category": total_by_category,
}


# ============================================================
# PART 2: the tool menu Claude sees
# ============================================================

TOOLS = [
    {
        "name": "add_expense",
        "description": ("Save one expense the user has made. Call once per expense; if the user "
                        "mentions several expenses, call it several times. Amounts are in EUR."),
        "input_schema": {
            "type": "object",
            "properties": {
                "amount": {"type": "number", "description": "Amount in EUR, e.g. 12.50"},
                "category": {"type": "string", "enum": CATEGORIES,
                             "description": "The best-fitting category"},
                "note": {"type": "string", "description": "Short description, e.g. 'lunch'"},
                "confirmed": {"type": "boolean",
                              "description": "Set to true only after the user confirms a large expense"},
            },
            "required": ["amount", "category"],
        },
    },
    {
        "name": "list_expenses",
        "description": "List saved expenses. Use when the user asks what they spent money on.",
        "input_schema": {
            "type": "object",
            "properties": {
                "category": {"type": "string", "enum": CATEGORIES,
                             "description": "Optional: only show this category"},
            },
        },
    },
    {
        "name": "total_by_category",
        "description": ("Get the total spent in each category. Use whenever the user asks how much "
                        "they spent. Never calculate totals yourself."),
        "input_schema": {"type": "object", "properties": {}},
    },
]


# ============================================================
# PART 3: a chat loop (from chat.py) with the agent loop (from agent.py) inside it
# ============================================================

SYSTEM = (f"You are a friendly personal expense assistant. Today is {date.today().isoformat()}. "
          "All amounts are in EUR. Always use the tools to save or look up expenses; never guess.")

history = []
print("Expense assistant. Type 'quit' to stop.")

while True:                                   # outer loop: one round per message you type
    user_text = input("You: ")
    if user_text.lower() in ("quit", "exit"):
        break
    history.append({"role": "user", "content": user_text})

    for turn in range(10):                    # inner loop: tool calls for this message
        response = client.messages.create(
            model=MODEL, max_tokens=2000, system=SYSTEM, tools=TOOLS, messages=history
        )
        history.append({"role": "assistant", "content": response.content})

        if response.stop_reason != "tool_use":
            answer = "".join(b.text for b in response.content if b.type == "text")
            print("Claude:", answer)
            break

        results = []
        for block in response.content:
            if block.type == "tool_use":
                print(f"  [calling {block.name} with {block.input}]")
                try:
                    output = FUNCTIONS[block.name](**block.input)
                except Exception as e:            # any crash becomes a message for Claude
                    output = f"Error: {e}"
                results.append({"type": "tool_result", "tool_use_id": block.id,
                                 "content": str(output)})
        history.append({"role": "user", "content": results})
    else:
        print("Stopped: hit the 10-turn limit.")