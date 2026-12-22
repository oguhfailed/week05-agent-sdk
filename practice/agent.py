from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

# --- 1. The real Python functions (Claude can ask us to run these) ---
def get_weather(city):
    fake = {"Tallinn": "-3°C, snow", "Tartu": "-5°C, cloudy"}
    return fake.get(city, "No data for that city")

def save_note(text):
    with open("notes.txt", "a", encoding="utf-8") as f:
        f.write(text + "\n")
    return "Saved."

FUNCTIONS = {"get_weather": get_weather, "save_note": save_note}

# --- 2. Descriptions Claude reads to decide when to use each tool ---
TOOLS = [
    {
        "name": "get_weather",
        "description": "Get the current weather for a city in Estonia. Use when the user asks about weather.",
        "input_schema": {
            "type": "object",
            "properties": {"city": {"type": "string", "description": "City name, e.g. Tallinn"}},
            "required": ["city"],
        },
    },
    {
        "name": "save_note",
        "description": "Save a short note to the user's notes file. Use only when the user asks to remember or save something.",
        "input_schema": {
            "type": "object",
            "properties": {"text": {"type": "string", "description": "The note to save"}},
            "required": ["text"],
        },
    },
]

# --- 3. The agent loop ---
messages = [{"role": "user", "content": input("You: ")}]

for turn in range(10):                          # hard cap: never loop forever
    response = client.messages.create(
        model=MODEL, max_tokens=2000, tools=TOOLS, messages=messages
    )
    # Add Claude's whole reply (including any tool requests) to the history
    messages.append({"role": "assistant", "content": response.content})

    if response.stop_reason != "tool_use":      # Claude is done, no tools needed
        answer = "".join(b.text for b in response.content if b.type == "text")
        print("Claude:", answer)
        break

    # Claude asked for one or more tools: run each one
    results = []
    for block in response.content:
        if block.type == "tool_use":
            print(f"  [calling {block.name} with {block.input}]")
            output = FUNCTIONS[block.name](**block.input)
            results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": str(output),
            })
    # Send the results back to Claude
    messages.append({"role": "user", "content": results})
else:
    print("Stopped: hit the 10-turn limit.")