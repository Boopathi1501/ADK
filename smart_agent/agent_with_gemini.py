"""
AGNO AGENT — Using Google Gemini (Free)
========================================
This agent uses Google's Gemini model.
It has 3 tools: get time, calculate, search web.
"""

# --------------------------------------------------
# STEP 1: Import everything we need
# --------------------------------------------------
from datetime import datetime       # To get the current time
from agno.agent import Agent        # The Agent class from Agno
from agno.models.google import Gemini  # Gemini model wrapper
from dotenv import load_dotenv      # To read API keys from .env file

# Load the API keys from .env file
# WHY? So we don't hardcode secrets in our code
load_dotenv()


# --------------------------------------------------
# STEP 2: Create TOOLS (functions the agent can call)
# --------------------------------------------------

# TOOL 1: Get current time
# WHY? The AI model doesn't know the current time — it was trained on old data.
# This tool gives it REAL, LIVE information.
def get_current_time() -> str:
    """Get the current date and time. Use this when the user asks what time or date it is."""
    now = datetime.now()
    return f"Current date and time: {now.strftime('%Y-%m-%d %H:%M:%S')}"
    # strftime formats the date nicely: 2026-02-26 14:30:45


# TOOL 2: Calculator
# WHY? AI models are BAD at math. They sometimes get 47 * 83 wrong!
# This tool does the math correctly every time.
def calculate(expression: str) -> str:
    """Calculate a math expression. Use this when the user asks to do any math calculation.

    Args:
        expression: A math expression like '2 + 2' or '100 * 5.5'
    """
    try:
        # eval() runs the math expression as Python code
        # Example: eval("2 + 2") returns 4
        result = eval(expression)
        return f"Result: {expression} = {result}"
    except Exception as e:
        # If the math is invalid (like "2 ++ 2"), return a friendly error
        return f"Error: Could not calculate '{expression}'. Please check the expression."


# TOOL 3: Search web (mock version — returns example data)
# WHY? The AI model can't browse the internet. This tool fetches real info.
# NOTE: This is a simplified version. In a real app, you'd call a real search API.
def search_web(query: str) -> str:
    """Search the web for information. Use this when the user asks about current events,
    news, or anything you don't know.

    Args:
        query: What to search for, like 'latest news about AI'
    """
    # In a real app, this would call Google Search API or DuckDuckGo
    return f"Search results for '{query}': [This is a demo. In production, connect a real search API like DuckDuckGo or Google Search.]"


# --------------------------------------------------
# STEP 3: Create the AGENT
# --------------------------------------------------
agent = Agent(
    # MODEL: Which AI brain to use
    # Gemini is Google's AI model. "gemini-2.0-flash" is fast and free-tier friendly.
    model=Gemini(id="gemini-2.0-flash"),

    # DESCRIPTION: A short summary of what this agent does
    description="You are a smart assistant with tools.",

    # INSTRUCTIONS: The "job description" — tells the agent HOW to behave
    # This is the most important part! Clear instructions = better agent.
    instructions=[
        "You are a helpful assistant named Buddy.",
        "You have 3 tools: get_current_time, calculate, and search_web.",
        "ALWAYS use the right tool when needed:",
        "- If the user asks about time or date → use get_current_time",
        "- If the user asks to calculate something → use calculate",
        "- If the user asks about news or facts → use search_web",
        "Be friendly, clear, and concise in your answers.",
    ],

    # TOOLS: List of functions the agent can call
    # The agent reads each tool's docstring to understand WHEN to use it
    tools=[get_current_time, calculate, search_web],

    # MARKDOWN: Format responses nicely
    markdown=True,

    # DEBUG MODE: Set to True to see which tools the agent uses
    # Note: On Windows, debug_mode can cause display issues with special characters
    debug_mode=False,
)


# --------------------------------------------------
# STEP 4: Chat loop — talk to your agent!
# --------------------------------------------------
if __name__ == "__main__":
    print("=" * 50)
    print("  SMART ASSISTANT (Gemini)")
    print("  Type 'quit' to exit")
    print("=" * 50)
    print()

    # This loop keeps running until you type 'quit'
    while True:
        # Get input from the user
        user_input = input("You: ").strip()

        # If user types 'quit', stop the program
        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Buddy: Goodbye! Have a great day!")
            break

        # If user typed nothing, ask again
        if not user_input:
            continue

        # Send the message to the agent and print the response
        # agent.print_response() sends the message AND prints the reply
        agent.print_response(user_input)
        print()  # Empty line for readability
