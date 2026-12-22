import asyncio
from dotenv import load_dotenv
from claude_agent_sdk import query, ClaudeAgentOptions, AssistantMessage, ResultMessage

load_dotenv()

PROMPT = """Read every CSV file in the ./sales folder. Each row is one sale: date, product, quantity, price.
Revenue for a row = quantity x price.

Write a file called report.md with:
1. A table of total revenue per week (week1 to week4), in EUR.
2. The best-selling and worst-selling product over all four weeks, by revenue.
3. One short paragraph about any unusual week: what happened in the numbers, and possible reasons.
   Say clearly that the data alone does not show the real cause.

Be exact with the numbers. Do not create or change any other files."""


async def main():
    options = ClaudeAgentOptions(
        model="claude-haiku-5-5",
        allowed_tools=["Read", "Glob", "Write"],   # read the data, write the report
        permission_mode="acceptEdits",             # auto-approve writing report.md
        cwd="sales_report",                        # only this folder
    )
    async for message in query(prompt=PROMPT, options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if hasattr(block, "text"):
                    print(block.text)
                elif hasattr(block, "name"):
                    print(f"  [tool: {block.name}]")
        elif isinstance(message, ResultMessage):
            print(f"\nDone: {message.subtype}")


asyncio.run(main())