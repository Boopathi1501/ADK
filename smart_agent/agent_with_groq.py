"""
AGNO AGENT -- Using Groq (FREE + Super Fast!)
===============================================
Groq runs Llama models on special hardware that makes them VERY fast.
Free tier: 30 requests/minute, 14,400 requests/day.

This is the SAME agent, just with a different model.
See how easy it is to swap models in Agno!
"""

# --------------------------------------------------
# STEP 1: Import everything we need
# --------------------------------------------------
from datetime import datetime
from agno.agent import Agent
from agno.models.groq import Groq    # <-- Groq model wrapper
from dotenv import load_dotenv

# Load API keys from .env file
load_dotenv()


# --------------------------------------------------
# STEP 2: Tools (same as before - no changes needed!)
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
        query: What to search for
    """
    return f"Search results for '{query}': [This is a demo. In production, connect a real search API.]"


# --------------------------------------------------
# STEP 3: Create the AGENT with Groq
# --------------------------------------------------
agent = Agent(
    # Groq runs open-source models VERY fast
    # "llama-3.3-70b-versatile" = Meta's Llama 3.3, 70 billion parameters, free!
    model=Groq(id="llama-3.3-70b-versatile"),

    # Other Groq models you can try:
    #   "llama-3.1-8b-instant"    -> Smaller, even faster
    #   "mixtral-8x7b-32768"      -> Good for long conversations
    #   "gemma2-9b-it"            -> Google's open model on Groq

    description="You are a smart assistant with tools.",

    instructions=[
        "You are a helpful assistant named Buddy.",
        "You have 3 tools: get_current_time, calculate, and search_web.",
        "ALWAYS use the right tool when needed:",
        "- If the user asks about time or date, use get_current_time",
        "- If the user asks to calculate something, use calculate",
        "- If the user asks about news or facts, use search_web",
        "Be friendly, clear, and concise in your answers.",
    ],

    tools=[get_current_time, calculate, search_web],
    markdown=True,
    debug_mode=False,
)


# --------------------------------------------------
# STEP 4: Chat loop
# --------------------------------------------------
if __name__ == "__main__":
    print("=" * 50)
    print("  SMART ASSISTANT (Groq - Llama 3.3 70B)")
    print("  FREE + Super Fast!")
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
