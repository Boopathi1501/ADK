"""
MODEL COMPARISON CHEAT SHEET
==============================
This file shows how to use EVERY popular model in Agno.
Just copy the import + model line you need!
"""

# --------------------------------------------------
# GOOGLE GEMINI (Free tier available)
# Get key: aistudio.google.com/apikey
# Set env: GOOGLE_API_KEY=your-key
# --------------------------------------------------
# from agno.models.google import Gemini
# model = Gemini(id="gemini-2.0-flash")        # Fast, free-tier friendly
# model = Gemini(id="gemini-2.0-flash-lite")   # Even faster, lighter
# model = Gemini(id="gemini-2.5-pro-preview-05-06")  # Most powerful Gemini


# --------------------------------------------------
# OPENAI (Paid, starts at ~$0.15 per 1M tokens)
# Get key: platform.openai.com/api-keys
# Set env: OPENAI_API_KEY=your-key
# --------------------------------------------------
# from agno.models.openai import OpenAIChat
# model = OpenAIChat(id="gpt-4o-mini")         # Cheapest, great for most tasks
# model = OpenAIChat(id="gpt-4o")              # More powerful
# model = OpenAIChat(id="o1-mini")             # Reasoning model


# --------------------------------------------------
# ANTHROPIC CLAUDE (Paid)
# Get key: console.anthropic.com
# Set env: ANTHROPIC_API_KEY=your-key
# --------------------------------------------------
# pip install agno[anthropic]
# from agno.models.anthropic import Claude
# model = Claude(id="claude-sonnet-4-6")       # Fast and capable
# model = Claude(id="claude-opus-4-6")         # Most powerful Claude


# --------------------------------------------------
# GROQ (Free tier available — very fast!)
# Get key: console.groq.com
# Set env: GROQ_API_KEY=your-key
# --------------------------------------------------
# pip install agno[groq]
# from agno.models.groq import Groq
# model = Groq(id="llama-3.3-70b-versatile")   # Free, very fast


# --------------------------------------------------
# OLLAMA (100% FREE — runs locally on your computer!)
# Install: ollama.com
# No API key needed!
# --------------------------------------------------
# pip install agno[ollama]
# from agno.models.ollama import Ollama
# model = Ollama(id="llama3.2")                # Runs on your machine
# model = Ollama(id="mistral")                 # Another good local model


# --------------------------------------------------
# HOW TO USE: Just put your chosen model in Agent()
# --------------------------------------------------
# from agno.agent import Agent
#
# agent = Agent(
#     model=model,          <-- Put your model here
#     tools=[...],
#     instructions=[...],
# )

print("""
+----------------------------------------------------------+
|          MODEL COMPARISON CHEAT SHEET                    |
+----------------------------------------------------------+
|  Provider    | Model              | Cost    | Speed      |
+----------------------------------------------------------+
|  Google      | gemini-2.0-flash   | FREE    | Very Fast  |
|  Google      | gemini-2.5-pro     | Paid    | Medium     |
|  OpenAI      | gpt-4o-mini        | Cheap   | Fast       |
|  OpenAI      | gpt-4o             | Medium  | Medium     |
|  Anthropic   | claude-sonnet-4-6  | Medium  | Fast       |
|  Groq        | llama-3.3-70b      | FREE    | Very Fast  |
|  Ollama      | llama3.2 (local)   | FREE    | Depends    |
+----------------------------------------------------------+

TO SWITCH MODELS: Just change 2 lines in your code:
  1. The import line (from agno.models.XXX import XXX)
  2. The model= line in Agent()

Everything else stays the same!
""")
