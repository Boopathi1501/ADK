"""
AGNO AGENT — Using OpenAI GPT (Paid)
======================================
This is the SAME agent as agent_with_gemini.py
The ONLY difference is ONE LINE: the model!

This shows why Agno is great — swap models with just one line.
"""

# --------------------------------------------------
# STEP 1: Import everything we need
# --------------------------------------------------
from datetime import datetime
from agno.agent import Agent
from agno.models.openai import OpenAIChat  # <-- THIS IS THE ONLY DIFFERENT IMPORT
from dotenv import load_dotenv

load_dotenv()


# --------------------------------------------------
# STEP 2: Same TOOLS (no changes needed!)
# --------------------------------------------------

def get_current_time() -> str:
    """Get the current date and time. Use this when the user asks what time or date it is."""
    now = datetime.now()
    return f"Current date and time: {now.strftime('%Y-%m-%d %H:%M:%S')}"


def calculate(expression: str) -> str:
    """Calculate a math expression. Use this when the user asks to do any math calculation.

    Args:
        expression: A math expression like '2 + 2' or '100 * 5.5'
    """
    try:
        result = eval(expression)
        return f"Result: {expression} = {result}"
    except Exception as e:
        return f"Error: Could not calculate '{expression}'. Please check the expression."


def search_web(query: str) -> str:
    """Search the web for information. Use this when the user asks about current events,
    news, or anything you don't know.

    Args:
        query: What to search for, like 'latest news about AI'
    """
    return f"Search results for '{query}': [This is a demo. In production, connect a real search API.]"


# --------------------------------------------------
# STEP 3: Create the AGENT — only MODEL is different!
# --------------------------------------------------
agent = Agent(
    # ============================================
    # THIS IS THE ONLY LINE THAT CHANGED!
    # Before:  model=Gemini(id="gemini-2.0-flash")
    # Now:     model=OpenAIChat(id="gpt-4o-mini")
    # ============================================
    model=OpenAIChat(id="gpt-4o-mini"),
    #
    # Available OpenAI models:
    #   "gpt-4o-mini"   → Cheapest, fast, good for most tasks
    #   "gpt-4o"        → More powerful, costs more
    #   "gpt-4-turbo"   → Very powerful, higher cost
    #   "o1-mini"       → Reasoning model, good for complex logic

    description="You are a smart assistant with tools.",

    instructions=[
        "You are a helpful assistant named Buddy.",
        "You have 3 tools: get_current_time, calculate, and search_web.",
        "ALWAYS use the right tool when needed:",
        "- If the user asks about time or date → use get_current_time",
        "- If the user asks to calculate something → use calculate",
        "- If the user asks about news or facts → use search_web",
        "Be friendly, clear, and concise in your answers.",
    ],

    tools=[get_current_time, calculate, search_web],
    markdown=True,
    debug_mode=False,
)


# --------------------------------------------------
# STEP 4: Chat loop — same as before!
# --------------------------------------------------
if __name__ == "__main__":
    print("=" * 50)
    print("  SMART ASSISTANT (OpenAI GPT-4o-mini)")
    print("  Type 'quit' to exit")
    print("=" * 50)
    print()

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Buddy: Goodbye! Have a great day!")
            break

        if not user_input:
            continue

        agent.print_response(user_input)
        print()
