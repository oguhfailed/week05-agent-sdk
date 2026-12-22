import asyncio
from dotenv import load_dotenv
from claude_agent_sdk import query, ClaudeAgentOptions, AssistantMessage, ResultMessage

load_dotenv()


async def main():
    options = ClaudeAgentOptions(
        model="claude-haiku-5-5",
        allowed_tools=["Read", "Glob", "Grep", "Edit"],  # now it may edit files too
        permission_mode="acceptEdits",                   # auto-approve file edits
        cwd="practice",                                  # only inside the practice copy
    )
    async for message in query(
        prompt=("Users say the totals from total_by_category in expenses.py are wrong: "
                "they look too low. Find the bug, fix it, and explain the fix in plain words."),
        options=options,
    ):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if hasattr(block, "text"):
                    print(block.text)
                elif hasattr(block, "name"):
                    print(f"  [tool: {block.name}]")
        elif isinstance(message, ResultMessage):
            print(f"\nDone: {message.subtype}")


asyncio.run(main())