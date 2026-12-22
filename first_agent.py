import asyncio
from dotenv import load_dotenv
from claude_agent_sdk import query, ClaudeAgentOptions, AssistantMessage, ResultMessage

load_dotenv()   # the SDK doesn't read .env by itself, so we load it first


async def main():
    options = ClaudeAgentOptions(
        model="claude-haiku-5-5",            # cheap model for learning
        allowed_tools=["Read", "Glob", "Grep"],  # read-only tools: look, don't change
        cwd="practice",                      # work inside the practice folder only
    )
    async for message in query(
        prompt="List the Python files in this folder and describe what each one does in 2-3 sentences.",
        options=options,
    ):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if hasattr(block, "text"):
                    print(block.text)                 # Claude's words
                elif hasattr(block, "name"):
                    print(f"  [tool: {block.name}]")  # a tool it used
        elif isinstance(message, ResultMessage):
            print(f"\nDone: {message.subtype}")


asyncio.run(main())