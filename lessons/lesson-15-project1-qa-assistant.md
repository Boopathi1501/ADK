# Lesson 15: Project 1 -- AI Question-Answering Assistant (Beginner)

> **Course:** Google ADK & Agno -- From Zero to Production
> **Part:** 3 -- Hands-On Projects
> **Difficulty:** Beginner
> **Type:** HANDS-ON PROJECT (You will write real code!)
> **Previous:** [Lesson 14](lesson-14.md)

---

## What You Will Build in This Lesson

This is your **FIRST real project**. No more theory -- we are building something that actually works.

You will build an **AI Question-Answering Assistant** that can:

1. **Search the web** for real-time information
2. **Do math calculations** for you
3. **Tell you the current date and time**

And the best part? You will build it **TWICE** -- once with **Google ADK** and once with **Agno** -- so you can see how both frameworks solve the same problem.

Think of it like learning to cook the same dish in two different kitchens. The recipe is the same, but the tools and setup are a bit different.

---

## 15.1 -- Project Overview

### What is a QA Assistant?

Think about when you ask a friend a question:

> "Hey, what time is it? Also, what's 15% tip on a $47 bill? Oh, and what's the latest news about Mars?"

A good friend would:
- Look at their watch (tool: clock)
- Pull out a calculator (tool: math)
- Google it on their phone (tool: web search)

That is **exactly** what our AI assistant will do. It has a **brain** (the AI model) and **three tools** it can use to answer your questions.

### Why These Three Tools?

| Tool | Why We Need It | Example Question |
|------|---------------|-----------------|
| **Web Search** | AI models have a knowledge cutoff -- they don't know today's news | "What happened in the world today?" |
| **Calculator** | AI models are surprisingly bad at math -- they guess instead of computing | "What is 347 * 28 + 156?" |
| **Current Time** | AI models don't know what time it is right now | "What day of the week is it today?" |

These three tools cover the most common weaknesses of AI models. By giving the agent these tools, we turn a "smart guesser" into a "smart doer."

---

## 15.2 -- Architecture

Here is what our system looks like:

```
+-----------------------------------------------+
|              USER ASKS A QUESTION              |
|   "What is 25% of 340, and what time is it?"  |
+----------------------+------------------------+
                       |
                       v
+-----------------------------------------------+
|                  AI AGENT                      |
|                                                |
|   Brain: Gemini 2.0 Flash (thinks + decides)  |
|                                                |
|   Instructions: "You are a helpful assistant.  |
|   Use your tools to give accurate answers."    |
+-----------------------------------------------+
         |              |              |
         v              v              v
  +-----------+  +------------+  +-----------+
  | Tool 1:   |  | Tool 2:    |  | Tool 3:   |
  | Web Search|  | Calculator |  | Current   |
  | (find     |  | (do math)  |  | Time      |
  | real-time |  |            |  | (get      |
  | info)     |  |            |  | date/time)|
  +-----------+  +------------+  +-----------+
         |              |              |
         v              v              v
+-----------------------------------------------+
|              COMBINED ANSWER                   |
|  "25% of 340 is 85. The current time is       |
|   3:45 PM on Thursday, February 13, 2026."    |
+-----------------------------------------------+
```

### How the Agent Decides Which Tool to Use

The agent does NOT use all three tools every time. It **reads your question**, **thinks** about what it needs, and **picks the right tool(s)**.

```
Question: "What is 5 + 3?"
   Agent thinks: "This is math. I'll use the Calculator tool."
   --> Uses: Calculator only

Question: "What time is it?"
   Agent thinks: "They want the current time. I'll use the Time tool."
   --> Uses: Current Time only

Question: "Who won the cricket match yesterday?"
   Agent thinks: "I need recent info. I'll search the web."
   --> Uses: Web Search only

Question: "What is 15% tip on a $50 bill, and what's today's date?"
   Agent thinks: "Math AND time. I'll use BOTH tools."
   --> Uses: Calculator + Current Time
```

This is the **magic of agents** -- they decide which tools to use based on the question!

---

## 15.3 -- VERSION A: Build With Google ADK

### Step 1: Create the Folder Structure

Google ADK needs a very specific folder layout. Think of it like a filing cabinet -- everything has to go in the right drawer.

```
project1_adk/                  <-- Main project folder
  |
  +-- qa_agent/                <-- Agent package folder (this is the "agent")
  |     |
  |     +-- __init__.py        <-- Tells Python "this folder is a package"
  |     +-- agent.py           <-- The actual agent code lives here
  |
  +-- .env                     <-- Secret keys go here (API keys)
```

**Why this structure?**

- Google ADK looks for a **folder** that contains your agent
- Inside that folder, it looks for `agent.py` with a variable called `root_agent`
- The `__init__.py` file tells Python to treat `qa_agent/` as a package
- The `.env` file keeps your API key secret (never share this file!)

### Step 2: Create the .env File

Create a file called `.env` in the `project1_adk/` folder:

```env
# .env file -- stores your secret API key for Google Gemini
# Replace the value below with YOUR actual API key from Google AI Studio
GOOGLE_API_KEY=your_actual_api_key_here
```

**Where do you get this key?**
1. Go to https://aistudio.google.com/
2. Sign in with your Google account
3. Click "Get API Key"
4. Copy the key and paste it in place of `your_actual_api_key_here`

**IMPORTANT:** Never share your API key. Never upload `.env` to GitHub. Treat it like a password.

### Step 3: Create __init__.py

Create the file `qa_agent/__init__.py`:

```python
# qa_agent/__init__.py
# This file can be empty, OR you can import the agent here.
# We import the agent so ADK can find it easily.
from . import agent
```

**Why do we need this file?**

In Python, a folder is just a folder. But when you add `__init__.py`, Python treats it as a **package** -- a collection of related code. Google ADK needs this to discover your agent.

Think of `__init__.py` like a label on a drawer that says "this drawer has important stuff."

### Step 4: Create agent.py (The Main Code!)

This is where the magic happens. Let's build it piece by piece.

Create the file `qa_agent/agent.py`:

```python
# qa_agent/agent.py
# This is our AI Question-Answering Assistant built with Google ADK.
# It has three tools: web search, calculator, and current time.

# ----- STEP 1: Import what we need -----
import datetime                      # Python's built-in library for dates and times
from google.adk.agents import Agent  # The main Agent class from Google ADK

# ----- STEP 2: Define our tools -----
# In ADK, a "tool" is just a Python function.
# The agent reads the function name and docstring to understand what the tool does.
# This is why DOCSTRINGS ARE CRITICAL -- they are the tool's instruction manual.

def get_current_time() -> dict:
    """
    Get the current date and time.

    Use this tool when the user asks about the current time, today's date,
    what day of the week it is, or anything related to the current moment.

    Returns:
        dict: A dictionary containing the current date and time information.
    """
    # datetime.now() gets the current date and time from the computer's clock
    now = datetime.datetime.now()

    # strftime() converts a datetime object into a formatted string
    # %Y = year (2026), %m = month (02), %d = day (13)
    # %H = hour (14), %M = minute (30), %S = second (45)
    # %A = day name (Thursday)
    formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
    day_name = now.strftime("%A")

    return {
        "status": "success",
        "current_time": formatted_time,
        "day_of_week": day_name,
        "message": f"The current date and time is {formatted_time} ({day_name})."
    }


def calculate(expression: str) -> dict:
    """
    Perform a mathematical calculation.

    Use this tool when the user asks you to do any math, including:
    - Basic arithmetic: addition, subtraction, multiplication, division
    - Percentages: "What is 15% of 200?"
    - Complex expressions: "What is (45 + 30) * 2?"

    Args:
        expression: A mathematical expression as a string, like "25 * 4 + 10"
                    or "340 * 0.25" for percentages.

    Returns:
        dict: A dictionary containing the calculation result.
    """
    try:
        # eval() takes a string like "25 * 4 + 10" and computes the result
        # NOTE: In production, use a safer math parser. eval() works for learning.
        result = eval(expression)
        return {
            "status": "success",
            "expression": expression,
            "result": result,
            "message": f"The result of {expression} is {result}"
        }
    except Exception as e:
        # If the math expression is invalid, we catch the error
        return {
            "status": "error",
            "expression": expression,
            "message": f"Could not calculate '{expression}'. Error: {str(e)}"
        }


def search_web(query: str) -> dict:
    """
    Search the web for real-time information.

    Use this tool when the user asks about:
    - Current events or news
    - Recent information that you don't know
    - Facts you are not sure about
    - Anything that requires up-to-date information

    Args:
        query: The search query string, like "latest news about Mars".

    Returns:
        dict: A dictionary containing the search results.
    """
    # NOTE: This is a MOCK (fake) search function for learning purposes.
    # In a real project, you would connect to a real search API like:
    #   - Google Custom Search API
    #   - SerpAPI
    #   - Tavily Search API
    return {
        "status": "success",
        "query": query,
        "results": [
            {
                "title": f"Search result for: {query}",
                "snippet": f"Information about '{query}'. "
                           f"(This is a mock result. Connect a real search "
                           f"API for actual web results.)",
                "url": f"https://example.com/search?q={query}"
            }
        ],
        "message": f"Found results for '{query}'."
    }


# ----- STEP 3: Create the Agent -----
# We create an Agent object and give it a name, brain, instructions, and tools.

root_agent = Agent(
    name="qa_assistant",                 # Unique identifier (lowercase, underscores)
    model="gemini-2.0-flash",            # AI brain -- fast and capable
    description="A helpful QA assistant with web search, calculator, and time tools.",
    instruction="""
    You are a friendly and helpful question-answering assistant.

    You have three tools available to you:

    1. **get_current_time**: Use this when the user asks about the current time,
       today's date, or what day it is. ALWAYS use this tool instead of guessing.

    2. **calculate**: Use this when the user asks you to do any math. ALWAYS use
       this tool -- do NOT try to do math in your head. Convert percentage
       questions to math expressions (e.g., "15% of 200" becomes "200 * 0.15").

    3. **search_web**: Use this when the user asks about current events, recent
       news, or anything you are not 100% sure about.

    RULES:
    - Always be polite and friendly
    - If a question needs a tool, USE the tool -- do not guess
    - If a question is general knowledge you are confident about, answer directly
    - If you are not sure, say so rather than making something up
    - Show your work: explain how you got the answer
    """,
    tools=[get_current_time, calculate, search_web],
)
```

### Understanding the Code -- Key Parts

**The Tool Functions -- the pattern every ADK tool follows:**

```
+------------------------------------------+
|  def tool_name(parameters) -> dict:      |
|      """                                 |
|      DOCSTRING (VERY important!)         |
|      The agent reads this to know        |
|      WHEN and HOW to use the tool.       |
|      """                                 |
|      # ... do some work ...              |
|      return {"status": "success", ...}   |
+------------------------------------------+
```

The **docstring** is the most important part. Without it, the agent has no idea what the tool does. Imagine giving someone a screwdriver with no handle and no label -- they would not know what it is for or how to use it!

**The Agent -- how all the parts connect:**

```
+------------------------------------------+
|  root_agent = Agent(                     |
|      name = "..."        <-- Identity    |
|      model = "..."       <-- Brain       |
|      instruction = "..." <-- Personality |
|      tools = [...]       <-- Abilities   |
|  )                                       |
+------------------------------------------+
```

The variable MUST be called `root_agent` because Google ADK looks for this specific name when it starts up.

### Step 5: Run the Agent

Open your terminal, navigate to the `project1_adk/` folder, and run:

```bash
cd project1_adk
adk web
```

This starts a local web server (usually at http://localhost:8000) with a chat interface in your browser.

**What you should see:**

```
+--------------------------------------------------+
|  ADK Web Interface                               |
|                                                  |
|  Agent: qa_assistant                             |
|                                                  |
|  You: What time is it right now?                 |
|                                                  |
|  Agent: [calls get_current_time()]               |
|         The current time is 2026-02-13           |
|         15:30:45 and today is Thursday.           |
|                                                  |
|  You: What is 18% tip on a $75 bill?            |
|                                                  |
|  Agent: [calls calculate("75 * 0.18")]           |
|         An 18% tip on a $75 bill is $13.50.      |
|         So your total would be $88.50.           |
+--------------------------------------------------+
```

### Example Conversations

**Testing the Calculator:**
```
You: What is 1500 divided by 7?
You: Calculate 20% of 450
You: What is (25 + 30) * 12 - 100?
```

**Testing Current Time:**
```
You: What day is it today?
You: What is the current time?
You: Is it morning or afternoon right now?
```

**Testing Web Search:**
```
You: What happened in the news today?
You: Who won the latest cricket match?
```

**Testing Multiple Tools Together:**
```
You: What time is it, and what is 365 * 24?
You: What is today's date, and what is the latest news about AI?
```

---

## 15.4 -- VERSION B: Build With Agno

Now let's build the **exact same assistant** using the Agno framework.

### Step 1: Folder Structure

Agno is simpler -- you just need one Python file:

```
project1_agno/
  |
  +-- qa_agent.py              <-- Everything in one file
  +-- .env                     <-- API key
```

**Why is Agno simpler?** Google ADK enforces a strict folder structure because it has a built-in web UI and runner system. Agno is more flexible -- you write a script and run it directly. Neither approach is "better" -- they are different design choices.

### Step 2: Install Agno and Dependencies

```bash
pip install agno                  # Install Agno framework
pip install duckduckgo-search     # Install DuckDuckGo search tool
pip install google-generativeai   # Install Gemini support
```

### Step 3: Create .env File

```env
GOOGLE_API_KEY=your_actual_api_key_here
```

### Step 4: Create qa_agent.py

```python
# project1_agno/qa_agent.py
# AI Question-Answering Assistant built with the Agno framework.

# ----- STEP 1: Import everything we need -----
import datetime                          # For getting the current time
from agno.agent import Agent             # Main Agent class from Agno
from agno.models.google import Gemini    # Gemini model wrapper for Agno
from agno.tools.duckduckgo import DuckDuckGoTools  # Real web search!

# ----- STEP 2: Define our custom tools -----
# Agno also has BUILT-IN tools like DuckDuckGoTools, so we don't
# need to write our own web search -- Agno already has one!

def get_current_time() -> str:
    """
    Get the current date and time.

    Use this tool when the user asks about the current time, today's date,
    what day of the week it is, or anything related to the current moment.

    Returns:
        str: A string with the current date, time, and day of the week.
    """
    now = datetime.datetime.now()
    formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
    day_name = now.strftime("%A")
    return f"Current date and time: {formatted_time} ({day_name})"


def calculate(expression: str) -> str:
    """
    Perform a mathematical calculation.

    Use this tool when the user asks you to do any math, including:
    - Basic arithmetic: addition, subtraction, multiplication, division
    - Percentages: like "15% of 200" (convert to "200 * 0.15")
    - Complex expressions: like "(45 + 30) * 2"

    Args:
        expression: A mathematical expression as a string, e.g. "25 * 4 + 10"

    Returns:
        str: The result of the calculation.
    """
    try:
        result = eval(expression)
        return f"The result of {expression} is {result}"
    except Exception as e:
        return f"Error calculating '{expression}': {str(e)}"


# ----- STEP 3: Create the Agent -----
agent = Agent(
    model=Gemini(id="gemini-2.0-flash"),   # AI brain via Agno's wrapper
    tools=[
        DuckDuckGoTools(),   # Built-in Agno tool -- REAL web search!
        get_current_time,    # Our custom function
        calculate,           # Our custom function
    ],
    instructions="""
    You are a friendly and helpful question-answering assistant.

    You have three types of tools:

    1. **DuckDuckGo Search**: Use for current events, recent news, or anything
       you need to look up online. This performs a REAL web search.

    2. **get_current_time**: Use when the user asks about the current time,
       today's date, or what day it is. ALWAYS use this instead of guessing.

    3. **calculate**: Use for ANY math. Do not try to do math in your head.
       Convert percentage questions to math (e.g., "15% of 200" = "200 * 0.15").

    RULES:
    - Always be polite and friendly
    - Use tools when needed -- do not guess
    - Show your work and explain your answers
    - If unsure, say so honestly
    """,
    markdown=True,             # Format responses with markdown
    show_tool_calls=True,      # Show which tools are being used
)

# ----- STEP 4: Run the Agent -----
if __name__ == "__main__":
    print("=" * 60)
    print("  AI Question-Answering Assistant (Agno)")
    print("  Type your questions below. Press Ctrl+C to quit.")
    print("=" * 60)

    while True:
        try:
            user_input = input("\nYou: ")
            if not user_input.strip():
                continue
            if user_input.lower() in ["quit", "exit", "bye"]:
                print("Goodbye!")
                break
            print("\nAssistant:")
            agent.print_response(user_input, stream=True)
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
```

### Step 5: Run the Agno Agent

```bash
cd project1_agno
python qa_agent.py
```

### Example Conversations

```
============================================================
  AI Question-Answering Assistant (Agno)
  Type your questions below. Press Ctrl+C to quit.
============================================================

You: What's the current time?
Assistant: [calls get_current_time()]
The current date and time is 2026-02-13 15:30:45 (Thursday).

You: Search for the latest AI news
Assistant: [calls duckduckgo_search("latest AI news 2026")]
Here are the latest developments in AI...

You: What is 127 * 34?
Assistant: [calls calculate("127 * 34")]
The result of 127 * 34 is 4,318.

You: bye
Goodbye!
```

**Notice the key difference:** The Agno version does **real web searches** using DuckDuckGo, while our ADK version uses a mock search. This is because Agno comes with DuckDuckGoTools built in. You could add a real search API to the ADK version too -- see the exercises below.

---

## 15.5 -- Side-by-Side Comparison: ADK vs Agno

Now that you have built the same project in both frameworks, let's compare them directly.

### Code Structure

```
+---------------------------+---------------------------+
|        GOOGLE ADK         |          AGNO             |
+---------------------------+---------------------------+
| project1_adk/             | project1_agno/            |
|   qa_agent/               |   qa_agent.py  (1 file!) |
|     __init__.py           |   .env                    |
|     agent.py              |                           |
|   .env                    |                           |
+---------------------------+---------------------------+
| Multiple files required   | Single file is enough     |
+---------------------------+---------------------------+
```

### Tool Definition

```
+---------------------------+---------------------------+
|        GOOGLE ADK         |          AGNO             |
+---------------------------+---------------------------+
| def my_tool() -> dict:    | def my_tool() -> str:     |
|     """docstring"""       |     """docstring"""       |
|     return {"key": "val"} |     return "result"       |
+---------------------------+---------------------------+
| Returns dictionaries      | Returns simple strings    |
+---------------------------+---------------------------+
```

### Model Setup

```
+---------------------------+---------------------------+
|        GOOGLE ADK         |          AGNO             |
+---------------------------+---------------------------+
| model="gemini-2.0-flash"  | model=Gemini(             |
|                           |   id="gemini-2.0-flash"   |
|                           | )                         |
+---------------------------+---------------------------+
| String name only          | Model object (supports    |
| (Google models only)      | Google, OpenAI, Claude,   |
|                           | and many more)            |
+---------------------------+---------------------------+
```

### Agent Creation

```
+---------------------------+---------------------------+
|        GOOGLE ADK         |          AGNO             |
+---------------------------+---------------------------+
| root_agent = Agent(       | agent = Agent(            |
|   name="qa_assistant",    |   model=Gemini(...),      |
|   model="gemini-2.0-...", |   tools=[...],            |
|   instruction="...",      |   instructions="...",     |
|   tools=[...],            |   markdown=True,          |
| )                         | )                         |
+---------------------------+---------------------------+
| MUST be called            | Can be called anything    |
| "root_agent"              | you want                  |
+---------------------------+---------------------------+
```

### Running the Agent

```
+---------------------------+---------------------------+
|        GOOGLE ADK         |          AGNO             |
+---------------------------+---------------------------+
| adk web                   | python qa_agent.py        |
| (opens browser UI)        | (runs in terminal)        |
+---------------------------+---------------------------+
| Built-in web interface    | You build the interface   |
| No extra code needed      | (or use Agno's playground)|
+---------------------------+---------------------------+
```

### Built-in Tools

```
+---------------------------+---------------------------+
|        GOOGLE ADK         |          AGNO             |
+---------------------------+---------------------------+
| Google Search (via        | DuckDuckGoTools           |
|   extension)              | YFinanceTools             |
| Code Execution            | ArxivTools               |
| Vertex AI Search          | WikipediaTools            |
|                           | NewspaperTools             |
|                           | And 20+ more!             |
+---------------------------+---------------------------+
| Fewer built-in tools,     | Many built-in tools,      |
| tightly integrated with   | works with any provider   |
| Google Cloud              |                           |
+---------------------------+---------------------------+
```

### When to Use Which?

| Choose ADK When... | Choose Agno When... |
|--------------------|--------------------|
| You are using Google Cloud | You want to use multiple AI providers |
| You want the built-in web UI | You want maximum flexibility |
| You are building for production on Google | You want lots of built-in tools |
| Your team uses Google tools | You are prototyping quickly |

---

## 15.6 -- Common Mistakes and How to Fix Them

Here are the mistakes that almost EVERY beginner makes. Learn from them now so you don't waste hours debugging later!

### Mistake 1: Forgetting Docstrings on Tools

```python
# BAD -- no docstring! The agent won't know what this tool does.
def calculate(expression: str) -> dict:
    result = eval(expression)
    return {"result": result}

# GOOD -- clear docstring tells the agent when and how to use this tool.
def calculate(expression: str) -> dict:
    """
    Perform a mathematical calculation.

    Use this tool when the user asks you to do any math.

    Args:
        expression: A math expression like "25 * 4 + 10"

    Returns:
        dict: The calculation result.
    """
    result = eval(expression)
    return {"result": result}
```

**Why this matters:** The AI model reads the docstring to decide WHEN to use the tool. No docstring means the model has to guess -- and it will guess wrong.

Think of it like a restaurant menu with no descriptions. If the menu just says "Item A, Item B, Item C" with no details, how would you know what to order?

### Mistake 2: Wrong Folder Structure in ADK

```
# WRONG -- agent.py is in the wrong place
project1_adk/
  agent.py           <-- ADK can't find this!
  .env

# WRONG -- missing __init__.py
project1_adk/
  qa_agent/
    agent.py          <-- ADK can't import the package!
  .env

# CORRECT
project1_adk/
  qa_agent/
    __init__.py       <-- This MUST exist
    agent.py          <-- This MUST contain root_agent
  .env
```

**Why this matters:** ADK has a strict discovery system. It expects your agent to be inside a Python package (folder with `__init__.py`), and it specifically looks for a variable called `root_agent` inside `agent.py`.

### Mistake 3: Not Setting API Keys

```
# Error you'll see:
# google.api_core.exceptions.PermissionDenied: API key not valid

# Solution: Make sure your .env file exists and has the correct key
GOOGLE_API_KEY=AIzaSy...your_real_key_here
```

**Checklist:**
- Is the `.env` file in the right location? (In the project root folder)
- Is the key spelled correctly? (`GOOGLE_API_KEY`, not `GOOGLE_KEY` or `API_KEY`)
- Is the key valid? (Go to https://aistudio.google.com/ and verify)
- Did you accidentally add quotes? (Use `GOOGLE_API_KEY=abc123`, NOT `GOOGLE_API_KEY="abc123"`)

### Mistake 4: Naming the Agent Variable Wrong in ADK

```python
# WRONG -- ADK won't find this
agent = Agent(name="qa_assistant", ...)
my_agent = Agent(name="qa_assistant", ...)

# CORRECT -- must be called root_agent
root_agent = Agent(name="qa_assistant", ...)
```

### Mistake 5: Running adk web From the Wrong Folder

```bash
# WRONG -- you are inside the agent package folder
cd project1_adk/qa_agent
adk web              # This will fail or find nothing

# CORRECT -- you must be in the PARENT folder
cd project1_adk
adk web              # Now ADK can find qa_agent/
```

Think of it this way: You need to stand in the hallway to open the door to the room. If you are already inside the room, you can't open the door from there.

---

## 15.7 -- Exercises

Now it is your turn! Try these exercises to deepen your understanding.

### Exercise 1: Add a 4th Tool -- Unit Converter

Add a new tool that converts between units. For example:
- "Convert 5 miles to kilometers"
- "Convert 100 Fahrenheit to Celsius"
- "Convert 2.5 hours to minutes"

**Hints:**

```python
def convert_units(value: float, from_unit: str, to_unit: str) -> dict:
    """
    Convert a value from one unit to another.

    Supports: miles/km, fahrenheit/celsius, hours/minutes, kg/pounds

    Args:
        value: The number to convert (e.g., 5.0)
        from_unit: The unit to convert FROM (e.g., "miles")
        to_unit: The unit to convert TO (e.g., "kilometers")

    Returns:
        dict: The conversion result.
    """
    # Your code here!
    # Hint: Use if/elif to check unit pairs
    # miles to km: multiply by 1.60934
    # fahrenheit to celsius: (value - 32) * 5/9
    # hours to minutes: multiply by 60
    # kg to pounds: multiply by 2.20462
    pass
```

### Exercise 2: Change the Model

Replace `gemini-2.0-flash` with `gemini-2.5-pro` and compare:

```python
# In ADK:
root_agent = Agent(
    model="gemini-2.5-pro",  # Changed from gemini-2.0-flash
    ...
)

# In Agno:
agent = Agent(
    model=Gemini(id="gemini-2.5-pro"),  # Changed
    ...
)
```

**Questions to answer after testing:**
- Is the response quality different?
- Is the response speed different?
- Does the agent use tools more accurately?

### Exercise 3: Add a Smart Greeting Based on Time of Day

Modify the agent's instruction so it greets the user differently based on the time:
- Before 12 PM: "Good morning!"
- 12 PM to 5 PM: "Good afternoon!"
- After 5 PM: "Good evening!"

**Hint:** You can either:
- Modify the `get_current_time` tool to also return a greeting suggestion
- Or add logic in the instruction that tells the agent to check the time first and then greet accordingly

### Exercise 4: Replace Mock Search with Real Search (ADK Version)

Replace the mock `search_web` function in the ADK version with a real search using the `requests` library and the DuckDuckGo API:

```python
import requests

def search_web(query: str) -> dict:
    """Search the web for real-time information. ..."""
    url = "https://api.duckduckgo.com/"
    params = {"q": query, "format": "json", "no_html": 1}
    response = requests.get(url, params=params)
    data = response.json()
    return {
        "status": "success",
        "query": query,
        "abstract": data.get("Abstract", "No summary available."),
        "source": data.get("AbstractSource", "Unknown"),
        "url": data.get("AbstractURL", "")
    }
```

---

## 15.8 -- Lesson 15 Summary

```
+-----------------------------------------------------+
|          LESSON 15 -- KEY TAKEAWAYS                  |
|                                                      |
|  1. We built a QA Assistant with 3 tools:            |
|     Web Search + Calculator + Current Time           |
|                                                      |
|  2. We built it in BOTH Google ADK and Agno          |
|     to see how the same idea works in two            |
|     different frameworks.                            |
|                                                      |
|  3. ADK needs a specific folder structure:           |
|     folder/ > __init__.py + agent.py                 |
|     with a variable called root_agent.               |
|                                                      |
|  4. Agno is more flexible: one Python file           |
|     is enough, and it has many built-in tools        |
|     like DuckDuckGoTools.                            |
|                                                      |
|  5. Tool DOCSTRINGS are critical -- the AI model     |
|     reads them to decide when to use each tool.      |
|                                                      |
|  6. Both frameworks use the same core concept:       |
|     Agent = Brain (model) + Instructions + Tools     |
|                                                      |
+-----------------------------------------------------+
```

---

> **Type NEXT to continue to Lesson 16: Project 2 -- Research Agent (Intermediate)**