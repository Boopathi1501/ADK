# Lesson 12: Your First Agno Agent

> **Course:** Google ADK & Agno — From Zero to Production
> **Part:** 3 — Agno Framework
> **Difficulty:** Beginner
> **Previous:** [Lesson 11 — Installing Agno and Core Concepts](lesson-11-installing-agno-and-core-concepts.md)

---

## 12.1 — What We're Building Today

In this lesson, we're going to build FOUR agents, each one adding a new capability:

```
+------------------+     +------------------+     +------------------+     +------------------+
| Agent 1          |     | Agent 2          |     | Agent 3          |     | Agent 4          |
| Basic Agent      |---->| Agent + Web      |---->| Agent + Memory   |---->| Agent + Custom   |
| (just talks)     |     | Search Tool      |     | (remembers you)  |     | Tool             |
+------------------+     +------------------+     +------------------+     +------------------+
```

By the end, you'll understand how to create agents, add tools, enable memory, and build your own custom tools. Let's go!

---

## 12.2 — Agent 1: The Basic Agent (No Tools)

Let's start with the simplest possible agent — one that just answers questions using its AI brain. No tools, no memory, no extras.

Create a file called `basic_agent.py`:

```python
from agno.agent import Agent
from agno.models.google import Gemini

agent = Agent(
    model=Gemini(id="gemini-2.0-flash"),
    description="You are a helpful assistant.",
    instructions=["Be concise.", "Be friendly."],
    markdown=True,
)

agent.print_response("What is the capital of France?")
```

### Let's Understand Every Single Line:

**Line 1: `from agno.agent import Agent`**

This imports the `Agent` class from Agno. The Agent is the "chef" from our kitchen analogy in Lesson 11. It's the central piece that coordinates everything.

**Line 2: `from agno.models.google import Gemini`**

This imports the Google Gemini model. Remember, Agno is model-agnostic — we're choosing Gemini here, but we could just as easily use OpenAI or Claude. We import the specific model class for the provider we want.

**Line 4: `agent = Agent(`**

This creates a new Agent instance. Think of it as "hiring a new chef." Everything inside the parentheses tells the agent how to behave.

**Line 5: `model=Gemini(id="gemini-2.0-flash"),`**

This sets the AI brain. We're using `gemini-2.0-flash` — Google's fast, capable model. The `id` parameter specifies which exact model to use.

Why "flash"? Because it's fast and cheap. For production, you might use `gemini-2.5-pro` (smarter but slower and more expensive). For learning, flash is perfect.

**Line 6: `description="You are a helpful assistant.",`**

This tells the agent WHO it is. It's like a job title and description. The AI model reads this to understand its role. You could change this to "You are a pirate who speaks in pirate language" and the agent would respond accordingly!

**Line 7: `instructions=["Be concise.", "Be friendly."],`**

This is a list of RULES the agent should follow. Each instruction is a string. The agent will try to follow ALL of them. Think of it as the employee handbook:
- "Be concise" = don't write essays when a short answer will do
- "Be friendly" = be warm and approachable

**Line 8: `markdown=True,`**

This tells the agent to format its output as Markdown. Markdown means the output will have **bold text**, `code blocks`, bullet points, etc. This makes the output look nice in the terminal.

**Line 11: `agent.print_response("What is the capital of France?")`**

This sends a message to the agent and prints the response directly to the terminal. It's the simplest way to interact with an agent — send a message, get a response, done.

---

### Running It

Open your terminal and run:

```bash
python basic_agent.py
```

### Expected Output

```
+----------------------------------------------------+
| Response from Agent                                 |
+----------------------------------------------------+
| The capital of France is **Paris**.                 |
|                                                     |
| Paris is also the largest city in France and is     |
| known for the Eiffel Tower, the Louvre Museum, and  |
| its rich history and culture.                       |
+----------------------------------------------------+
```

The exact wording may vary (AI responses aren't always identical), but you'll get a concise, friendly answer about Paris.

---

### What Happened Under the Hood?

```
+-------+        +--------+        +---------+        +----------+
| You   |------->| Agent  |------->| Gemini  |------->| Response |
| asked |        | (chef) |        | (brain) |        | "Paris"  |
| about |        |        |<-------|         |<-------|          |
| France|        +--------+        +---------+        +----------+
+-------+

Step 1: You sent "What is the capital of France?" to the agent.
Step 2: The agent passed this to the Gemini model.
Step 3: Gemini thought about it and generated a response.
Step 4: The agent received the response and printed it.
```

No tools were needed here because Gemini already knows the capital of France from its training data. But what about questions that need CURRENT information? That's where tools come in.

---

## 12.3 — Agent 2: Adding Web Search (DuckDuckGo Tool)

Now let's build an agent that can actually search the internet. This is where things get exciting — the agent goes from "just talking" to "actually doing things."

Create a file called `search_agent.py`:

```python
from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools

agent = Agent(
    model=Gemini(id="gemini-2.0-flash"),
    description="You are a research assistant.",
    instructions=["Search the web for current information.", "Cite your sources."],
    tools=[DuckDuckGoTools()],
    show_tool_calls=True,
    markdown=True,
)

agent.print_response("What are the latest news about AI agents in 2026?")
```

### New Lines Explained:

**Line 3: `from agno.tools.duckduckgo import DuckDuckGoTools`**

This imports the DuckDuckGo web search tool. DuckDuckGo is a search engine (like Google). Agno has a built-in wrapper for it so your agent can search the web.

**Why DuckDuckGo and not Google?** Because DuckDuckGo doesn't require an API key! You can search the web for free, immediately. No signup, no payment, no hassle. Perfect for learning.

**Line 9: `tools=[DuckDuckGoTools()],`**

This gives the agent a TOOL. Notice it's a list `[]` — you can give the agent multiple tools. Here we're giving it one: the DuckDuckGo search tool.

Remember our kitchen analogy? This is like giving the chef a knife. Without it, the chef can only use their hands. WITH it, they can cut, chop, and slice.

The important thing: **the agent DECIDES when to use the tool.** You don't tell the agent "search the web now." The agent reads your question, thinks "I need current information, let me search the web," and calls the tool automatically.

**Line 10: `show_tool_calls=True,`**

This makes the agent SHOW you when it's using a tool. Without this, you'd just see the final answer. With this, you also see something like:

```
[Tool Call] duckduckgo_search(query="AI agents news 2026")
```

This is incredibly useful for debugging and understanding what your agent is doing behind the scenes.

---

### Running It

```bash
python search_agent.py
```

### Expected Output (Example)

```
+----------------------------------------------------+
| Tool Call: duckduckgo_search                        |
| Arguments: {"query": "AI agents news 2026"}         |
+----------------------------------------------------+
| Response from Agent                                 |
+----------------------------------------------------+
| Here are the latest developments in AI agents       |
| (2026):                                             |
|                                                     |
| 1. **Google released ADK 2.0** - A major update     |
|    to the Agent Development Kit with improved        |
|    multi-agent support.                              |
|                                                     |
| 2. **OpenAI launched Agent SDK** - A new framework   |
|    for building autonomous agents.                   |
|                                                     |
| 3. **Agno surpassed 50K GitHub stars** - The open-   |
|    source framework continues rapid growth.          |
|                                                     |
| Sources: TechCrunch, The Verge, ArXiv               |
+----------------------------------------------------+
```

The exact results depend on what's actually in the news when you run this!

---

### What Happened Under the Hood?

```
+-------+     +--------+     +---------+     +------------+
| You   |---->| Agent  |---->| Gemini  |---->| "I need    |
| asked |     |        |     | (brain) |     | current    |
| about |     |        |     |         |     | info..."   |
| 2026  |     |        |     +---------+     +-----+------+
| news  |     |        |                           |
+-------+     |        |     +------------+        |
              |        |<----| DuckDuckGo |<-------+
              |        |     | (tool)     | Agent decides to search
              |        |     +------------+
              |        |
              |        |---->+---------+
              |        |     | Gemini  | Reads search results
              |        |<----| (brain) | and writes summary
              |        |     +---------+
              +---+----+
                  |
                  v
            +----------+
            | Response |
            | with     |
            | sources  |
            +----------+
```

**Notice the Agent Loop in action:**
1. Agent receives your question
2. Gemini thinks: "This asks about 2026 — I need current info"
3. Gemini decides to call the DuckDuckGo tool
4. Agent executes the search and gets results
5. Gemini reads the results and writes a nice summary
6. Agent prints the response

This is the Think -> Act -> Observe -> Respond loop from Lesson 1!

---

## 12.4 — Agent 3: Adding Memory (Storage)

So far, our agents have amnesia — they forget everything after each run. Let's fix that by adding Storage.

Create a file called `memory_agent.py`:

```python
from agno.agent import Agent
from agno.models.google import Gemini
from agno.storage.sqlite import SqliteStorage

agent = Agent(
    model=Gemini(id="gemini-2.0-flash"),
    description="You are a helpful assistant with memory.",
    storage=SqliteStorage(table_name="agent_sessions", db_file="agent_data.db"),
    add_history_to_messages=True,
)

agent.print_response("My name is Boopathi.")
agent.print_response("What is my name?")
```

### New Lines Explained:

**Line 3: `from agno.storage.sqlite import SqliteStorage`**

This imports the SQLite storage backend. SQLite is a lightweight database that stores data in a single file on your computer. No server needed, no setup — just a file.

**Why SQLite?** Because it's the simplest database that works great for development and learning. For production, you might use PostgreSQL, but SQLite is perfect for now.

**Line 8: `storage=SqliteStorage(table_name="agent_sessions", db_file="agent_data.db"),`**

This tells the agent WHERE to store its memory. Let's break down the parameters:

- `table_name="agent_sessions"` — The name of the database table. Think of it as a folder name inside the database.
- `db_file="agent_data.db"` — The database file name. Agno will create this file automatically in your project folder. This is where ALL conversation data gets saved.

**Line 9: `add_history_to_messages=True,`**

This is the KEY setting. It tells the agent to include previous messages in the conversation when sending a new message to the model. Without this, each message would be treated as a brand new conversation.

**How it works:**
- When you send "My name is Boopathi" — the agent stores this in the database
- When you send "What is my name?" — the agent loads the previous messages from the database and includes them, so Gemini can see the full conversation history

---

### Running It

```bash
python memory_agent.py
```

### Expected Output

```
+----------------------------------------------------+
| Response from Agent                                 |
+----------------------------------------------------+
| Nice to meet you, Boopathi! How can I help you      |
| today?                                              |
+----------------------------------------------------+

+----------------------------------------------------+
| Response from Agent                                 |
+----------------------------------------------------+
| Your name is Boopathi! You just told me a moment    |
| ago.                                                |
+----------------------------------------------------+
```

The agent remembered your name! Without `add_history_to_messages=True`, the second response would have been something like "I don't know your name, you haven't told me."

---

### What Happened Under the Hood?

```
Message 1: "My name is Boopathi."

+-------+     +--------+     +---------+     +----------+
| You   |---->| Agent  |---->| Gemini  |---->| "Nice to |
|       |     |        |     |         |     |  meet    |
|       |     |   +----+--+  +---------+     |  you!"   |
|       |     |   |Storage|                   +----------+
|       |     |   |  SAVE |
|       |     |   |(name= |
|       |     |   |Boopathi)|
|       |     |   +-------+
+-------+     +--------+


Message 2: "What is my name?"

+-------+     +--------+     +---------+     +----------+
| You   |---->| Agent  |---->| Gemini  |---->| "Your    |
|       |     |        |     | + full  |     |  name is |
|       |     |   +----+--+  | history |     |Boopathi!"|
|       |     |   |Storage|  +---------+     +----------+
|       |     |   |  LOAD |
|       |     |   |(gets  |
|       |     |   | prev. |
|       |     |   | msgs) |
|       |     |   +-------+
+-------+     +--------+
```

**What file was created?** After running this script, you'll find a new file called `agent_data.db` in your project folder. That's the SQLite database! It contains the conversation history. Even if you restart the script tomorrow, the agent can potentially recall past conversations (depending on session configuration).

---

## 12.5 — Agent 4: Adding a Custom Tool

This is the most powerful feature of Agno — creating your own tools. A custom tool is just a **Python function** that the agent can call.

Create a file called `calculator_agent.py`:

```python
import json

from agno.agent import Agent
from agno.models.google import Gemini


def calculate(operation: str, a: float, b: float) -> str:
    """Performs basic math operations. Operations: add, subtract, multiply, divide."""
    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        result = a / b if b != 0 else "Error: division by zero"
    else:
        result = "Unknown operation"
    return json.dumps({"operation": operation, "a": a, "b": b, "result": result})


agent = Agent(
    model=Gemini(id="gemini-2.0-flash"),
    tools=[calculate],
    show_tool_calls=True,
)

agent.print_response("What is 42 multiplied by 17?")
```

### Let's Understand Every Part:

**Line 1: `import json`**

We import `json` because our custom tool returns data in JSON format. JSON is a way to structure data that both humans and computers can read easily.

**Lines 7-19: The `calculate` function**

This is our custom tool. Let's examine it piece by piece:

```python
def calculate(operation: str, a: float, b: float) -> str:
```

- `operation: str` — The type of math operation (add, subtract, multiply, divide). The `: str` part is a **type hint** that tells the AI model this parameter should be a string.
- `a: float` — The first number. `: float` means it's a decimal number.
- `b: float` — The second number.
- `-> str` — This function returns a string.

**Why type hints matter:** Agno reads these type hints and tells the AI model what parameters the tool expects. The AI model uses this information to call the tool correctly. Without type hints, the model wouldn't know what to pass!

```python
    """Performs basic math operations. Operations: add, subtract, multiply, divide."""
```

This is the **docstring** — a description of what the tool does. This is CRITICAL. The AI model reads this docstring to understand WHEN and HOW to use the tool.

Think of it like the label on a kitchen utensil. If a knife is labeled "for slicing bread," the chef knows when to use it. If it has no label, the chef might use it wrong or not at all.

**Rule: Always write clear, descriptive docstrings for custom tools.**

```python
    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        result = a / b if b != 0 else "Error: division by zero"
    else:
        result = "Unknown operation"
```

This is the actual logic — plain Python. Nothing fancy. It checks which operation was requested and does the math. For division, it also checks if `b` is zero (because dividing by zero is not possible).

```python
    return json.dumps({"operation": operation, "a": a, "b": b, "result": result})
```

The function returns a JSON string with all the details. We return a structured response so the AI model can easily understand what happened.

**Lines 22-26: Creating the Agent with the Custom Tool**

```python
agent = Agent(
    model=Gemini(id="gemini-2.0-flash"),
    tools=[calculate],
    show_tool_calls=True,
)
```

Notice `tools=[calculate]` — we pass the function ITSELF (not a call to the function). We don't write `calculate()` — we write `calculate`. This tells Agno: "Here's a tool the agent CAN use. The agent will decide IF and WHEN to use it."

---

### Running It

```bash
python calculator_agent.py
```

### Expected Output

```
+----------------------------------------------------+
| Tool Call: calculate                                |
| Arguments: {                                        |
|   "operation": "multiply",                          |
|   "a": 42,                                         |
|   "b": 17                                          |
| }                                                   |
+----------------------------------------------------+
| Response from Agent                                 |
+----------------------------------------------------+
| 42 multiplied by 17 is **714**.                     |
+----------------------------------------------------+
```

---

### What Happened Under the Hood?

```
+-------+     +--------+     +---------+     +-------------+
| You   |---->| Agent  |---->| Gemini  |---->| "I need to  |
| asked |     |        |     | (brain) |     | calculate   |
| 42x17 |     |        |     |         |     | 42 * 17"    |
+-------+     |        |     +---------+     +------+------+
              |        |                            |
              |        |     +------------+         |
              |        |<----| calculate  |<--------+
              |        |     | tool       | Called with:
              |        |     | result:714 | operation="multiply"
              |        |     +------------+ a=42, b=17
              |        |
              |        |---->+---------+
              |        |     | Gemini  | "The answer is 714"
              |        |<----| (brain) |
              |        |     +---------+
              +---+----+
                  |
                  v
            +----------+
            | "42 x 17 |
            |  = 714"  |
            +----------+
```

**The magic:** You asked in plain English — "What is 42 multiplied by 17?" The AI model:
1. Read your question
2. Looked at available tools (it saw `calculate`)
3. Read the docstring: "Performs basic math operations. Operations: add, subtract, multiply, divide."
4. Decided: "I should use the calculate tool with operation=multiply, a=42, b=17"
5. Called the tool
6. Got the result (714)
7. Wrote a human-friendly response

**You didn't have to parse the user's question or figure out the operation — the AI model did it all automatically!**

---

## 12.6 — Key Takeaway: Custom Tools Are Just Python Functions

This is one of the most important things to understand about Agno:

```
+-----------------------------------------------------+
|                                                      |
|  A custom tool = A Python function + A docstring     |
|                                                      |
|  That's it. Nothing more.                            |
|                                                      |
|  The function MUST have:                             |
|   1. Type hints (so the model knows the parameters)  |
|   2. A docstring (so the model knows when to use it) |
|   3. A return value (so the model gets the result)   |
|                                                      |
+-----------------------------------------------------+
```

Here are more examples of custom tools to spark your imagination:

```python
# Tool to check if a number is prime
def is_prime(n: int) -> str:
    """Checks if a number is a prime number. Returns true or false."""
    if n < 2:
        return json.dumps({"number": n, "is_prime": False})
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return json.dumps({"number": n, "is_prime": False})
    return json.dumps({"number": n, "is_prime": True})


# Tool to reverse a string
def reverse_text(text: str) -> str:
    """Reverses the given text. Example: 'hello' becomes 'olleh'."""
    return json.dumps({"original": text, "reversed": text[::-1]})


# Tool to get the current date and time
import datetime

def get_current_time() -> str:
    """Gets the current date and time."""
    now = datetime.datetime.now()
    return json.dumps({"datetime": now.strftime("%Y-%m-%d %H:%M:%S")})
```

You can give the agent ALL of these tools at once:

```python
agent = Agent(
    model=Gemini(id="gemini-2.0-flash"),
    tools=[calculate, is_prime, reverse_text, get_current_time],
    show_tool_calls=True,
)
```

The agent will figure out WHICH tool to use based on your question. Ask "Is 97 a prime number?" and it'll use `is_prime`. Ask "Reverse the word 'Python'" and it'll use `reverse_text`. Smart, right?

---

## 12.7 — Putting It All Together: The Complete Agent

Let's create one final agent that combines EVERYTHING we learned — model, tools, memory, and instructions.

Create a file called `complete_agent.py`:

```python
import json

from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.storage.sqlite import SqliteStorage


def calculate(operation: str, a: float, b: float) -> str:
    """Performs basic math operations. Operations: add, subtract, multiply, divide."""
    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        result = a / b if b != 0 else "Error: division by zero"
    else:
        result = "Unknown operation"
    return json.dumps({"operation": operation, "a": a, "b": b, "result": result})


agent = Agent(
    model=Gemini(id="gemini-2.0-flash"),
    description="You are a smart assistant named Jarvis.",
    instructions=[
        "Be concise and friendly.",
        "Use tools when needed.",
        "For math questions, use the calculate tool.",
        "For current events, search the web.",
        "Always address the user by name if they told you their name.",
    ],
    tools=[DuckDuckGoTools(), calculate],
    storage=SqliteStorage(table_name="jarvis_sessions", db_file="jarvis.db"),
    add_history_to_messages=True,
    show_tool_calls=True,
    markdown=True,
)

# Conversation with Jarvis
agent.print_response("Hi! My name is Boopathi.")
agent.print_response("What is 128 divided by 8?")
agent.print_response("Search the web for the latest Python version in 2026.")
agent.print_response("Do you remember my name?")
```

### What This Agent Can Do:

| Capability | How It Works |
|-----------|-------------|
| **Answer questions** | Uses Gemini to reason and respond |
| **Do math** | Uses the `calculate` custom tool |
| **Search the web** | Uses `DuckDuckGoTools` |
| **Remember your name** | Uses `SqliteStorage` + `add_history_to_messages` |
| **Follow rules** | Reads the `instructions` list |
| **Show its work** | `show_tool_calls=True` makes tool usage visible |

---

### Running It

```bash
python complete_agent.py
```

### Expected Output (Simplified)

```
+----------------------------------------------------+
| Response from Agent                                 |
+----------------------------------------------------+
| Hi Boopathi! I'm Jarvis, your smart assistant.      |
| How can I help you today?                           |
+----------------------------------------------------+

+----------------------------------------------------+
| Tool Call: calculate                                |
| Arguments: {"operation":"divide","a":128,"b":8}     |
+----------------------------------------------------+
| Response from Agent                                 |
+----------------------------------------------------+
| 128 divided by 8 is **16**, Boopathi!               |
+----------------------------------------------------+

+----------------------------------------------------+
| Tool Call: duckduckgo_search                        |
| Arguments: {"query":"latest Python version 2026"}   |
+----------------------------------------------------+
| Response from Agent                                 |
+----------------------------------------------------+
| Based on my search, the latest Python version in    |
| 2026 is **Python 3.14**, released in October 2025.  |
+----------------------------------------------------+

+----------------------------------------------------+
| Response from Agent                                 |
+----------------------------------------------------+
| Of course! Your name is **Boopathi**. You told me   |
| at the beginning of our conversation.               |
+----------------------------------------------------+
```

---

## 12.8 — Common Mistakes and How to Fix Them

Here are mistakes beginners often make, and how to avoid them:

### Mistake 1: Forgetting the API Key

```
Error: google.api_core.exceptions.PermissionDenied
```

**Fix:** Make sure your `GOOGLE_API_KEY` environment variable is set. Check with:
```bash
# Mac/Linux
echo $GOOGLE_API_KEY

# Windows PowerShell
echo $env:GOOGLE_API_KEY
```

### Mistake 2: Forgetting to Install the Model Provider

```
Error: ModuleNotFoundError: No module named 'google.generativeai'
```

**Fix:** Install the Google provider:
```bash
pip install 'agno[google]'
```

### Mistake 3: Custom Tool Without a Docstring

```python
# BAD - no docstring!
def calculate(operation: str, a: float, b: float) -> str:
    return str(a + b)
```

The agent won't know WHEN or HOW to use this tool. Always add a docstring.

**Fix:**
```python
# GOOD - clear docstring!
def calculate(operation: str, a: float, b: float) -> str:
    """Performs basic math operations. Operations: add, subtract, multiply, divide."""
    return str(a + b)
```

### Mistake 4: Custom Tool Without Type Hints

```python
# BAD - no type hints!
def calculate(operation, a, b):
    """Performs math."""
    return str(a + b)
```

The AI model won't know what types of values to pass.

**Fix:**
```python
# GOOD - clear type hints!
def calculate(operation: str, a: float, b: float) -> str:
    """Performs math."""
    return str(a + b)
```

---

## 12.9 — Comparing Agent Approaches: Agno vs Google ADK

Now that you've built Agno agents, let's see how the same basic agent looks in Agno vs Google ADK. This helps you understand the differences.

```
+----------------------------------+----------------------------------+
|            AGNO                   |          GOOGLE ADK              |
+----------------------------------+----------------------------------+
|                                  |                                  |
| from agno.agent import Agent     | from google.adk.agents import    |
| from agno.models.google          |     Agent                        |
|     import Gemini                |                                  |
|                                  |                                  |
| agent = Agent(                   | agent = Agent(                   |
|   model=Gemini(                  |   name="assistant",              |
|     id="gemini-2.0-flash"),      |   model="gemini-2.0-flash",     |
|   description="You are a        |   instruction="You are a        |
|     helpful assistant.",         |     helpful assistant.",         |
| )                                | )                                |
|                                  |                                  |
| agent.print_response("Hello")   | # Needs a Runner to execute     |
|                                  |                                  |
+----------------------------------+----------------------------------+
```

**Key differences:**
- Agno: Model is a separate object you pass to the agent
- ADK: Model is specified as a string parameter
- Agno: `print_response()` runs immediately
- ADK: Typically uses a Runner for execution
- Both: Create agents in just a few lines of code

---

## 12.10 — Lesson 12 Summary

```
+-----------------------------------------------------+
|            LESSON 12 -- KEY TAKEAWAYS                |
|                                                      |
|  1. Basic Agent: Agent + Model + Description +       |
|     Instructions = a working AI assistant.           |
|                                                      |
|  2. Web Search: Add tools=[DuckDuckGoTools()]        |
|     to let the agent search the internet.            |
|                                                      |
|  3. Memory: Add SqliteStorage + add_history_to_      |
|     messages=True so the agent remembers you.        |
|                                                      |
|  4. Custom Tools: Any Python function with type      |
|     hints and a docstring becomes a tool.            |
|                                                      |
|  5. The agent DECIDES which tool to use -- you       |
|     just provide the tools, the AI does the rest.    |
|                                                      |
|  6. show_tool_calls=True lets you SEE what the       |
|     agent is doing behind the scenes.                |
|                                                      |
|  7. Always include: type hints, docstrings, and      |
|     a return value in custom tools.                  |
|                                                      |
+-----------------------------------------------------+
```

---

> **Type NEXT to continue to Lesson 13: Agno Tools Deep Dive**
