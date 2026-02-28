# Lesson 8: Google ADK — Tools, Memory, and Prompts

> **Course:** Google ADK & Agno — From Zero to Production
> **Part:** 2 — Building with Google ADK
> **Difficulty:** Beginner
> **Previous:** [Lesson 7 — Your First Google ADK Agent](lesson-07-first-google-adk-agent.md)

---

## 8.1 — What Are We Learning?

In Lesson 7, we built a simple greeting agent. It could chat, but it couldn't DO anything in the real world. It couldn't check the time, look up data, or remember your name.

In this lesson, we'll give our agent **superpowers**:

| Superpower | What It Does |
|-----------|-------------|
| **Tools** | Let the agent DO things — check time, search, calculate |
| **Memory (State)** | Let the agent REMEMBER things during a conversation |
| **Prompts** | Make the agent SMARTER with better instructions |

**Real-life analogy:** In Lesson 7, we hired an employee and gave them a job description. Now we're giving them:
- **Tools** = a phone, computer, and calculator (things to USE)
- **Memory** = a notebook to write things down (things to REMEMBER)
- **Better instructions** = a detailed training manual (how to do the job WELL)

---

# PART A — TOOLS

---

## 8.2 — What Are Tools in ADK?

Remember from Lesson 1? Tools are the **"hands"** of an agent — they let the agent interact with the real world.

> **A tool is simply a Python function that you give to the agent. The agent can CHOOSE to call it when needed.**

Without tools:
```
You:    "What time is it?"
Agent:  "I'm sorry, I don't have access to the current time."
        (It can only GUESS based on training data)
```

With a time tool:
```
You:    "What time is it?"
Agent:  (thinks: "I should use the get_current_time tool")
        (calls the tool, gets the real time)
        "It's currently 2:30 PM on February 13, 2026!"
```

**The agent goes from GUESSING to KNOWING.** That's the power of tools.

---

## 8.3 — Creating Your First Tool

Let's create a tool that tells the current time. It's just a regular Python function:

```python
import datetime

def get_current_time() -> dict:
    """Returns the current date and time."""
    now = datetime.datetime.now()
    return {"current_time": now.strftime("%Y-%m-%d %H:%M:%S")}
```

### Line-by-line explanation:

**Line 1:**
```python
import datetime
```
- We import Python's built-in `datetime` module so we can get the current time.

**Line 3:**
```python
def get_current_time() -> dict:
```
- `def` — We're defining a function (a tool is just a function!)
- `get_current_time` — The name of the tool. The agent will see this name.
- `()` — No input parameters needed (the function doesn't need any information from the user to get the time)
- `-> dict` — This means the function returns a dictionary (a key-value pair). ADK tools should return dictionaries.

**Line 4:**
```python
    """Returns the current date and time."""
```
- This is the **docstring** (documentation string).
- **THIS IS EXTREMELY IMPORTANT.** The agent reads this docstring to understand what the tool does.
- When the user asks "What time is it?", the agent reads all tool docstrings and thinks: "The `get_current_time` tool 'Returns the current date and time' — that's what I need!"
- A bad docstring = the agent won't know when to use the tool.

**Line 5:**
```python
    now = datetime.datetime.now()
```
- Gets the current date and time from your computer's clock.

**Line 6:**
```python
    return {"current_time": now.strftime("%Y-%m-%d %H:%M:%S")}
```
- Returns a dictionary with the key `"current_time"` and the value as a formatted string like `"2026-02-13 14:30:00"`.
- `strftime` formats the date/time into a readable string.
- The agent receives this dictionary and uses the information in its response.

---

## 8.4 — The Docstring Is CRITICAL

Let me show you WHY the docstring matters so much:

```
+-----------------------------------------------------+
|  HOW THE AGENT DECIDES WHICH TOOL TO USE            |
|                                                      |
|  User says: "What time is it?"                       |
|                                                      |
|  Agent reads available tools:                        |
|                                                      |
|    Tool 1: get_current_time                          |
|    Docstring: "Returns the current date and time."   |
|    --> "This matches! Let me use this tool."          |
|                                                      |
|    Tool 2: calculate                                 |
|    Docstring: "Does math calculations."              |
|    --> "Not relevant to the question."               |
|                                                      |
|  Agent CHOOSES Tool 1 because the docstring          |
|  matches the user's question.                        |
+-----------------------------------------------------+
```

### Good vs Bad Docstrings:

```python
# BAD - Agent has no idea what this does
def my_func() -> dict:
    """Does stuff."""
    ...

# BAD - Too vague
def get_data() -> dict:
    """Gets data."""
    ...

# GOOD - Clear and specific
def get_current_time() -> dict:
    """Returns the current date and time in YYYY-MM-DD HH:MM:SS format."""
    ...

# GOOD - Describes input and purpose
def search_products(query: str) -> dict:
    """Searches the product catalog by name or category. Returns matching products with prices."""
    ...
```

> **Rule of thumb:** Write the docstring as if you're explaining the tool to a new coworker. Be specific about what it does and what it returns.

---

## 8.5 — Adding the Tool to Your Agent

Now let's attach the tool to an agent. Here's the complete `agent.py`:

```python
import datetime
from google.adk.agents import Agent

def get_current_time() -> dict:
    """Returns the current date and time."""
    now = datetime.datetime.now()
    return {"current_time": now.strftime("%Y-%m-%d %H:%M:%S")}

root_agent = Agent(
    name="time_agent",
    model="gemini-2.0-flash",
    description="An agent that can tell the time",
    instruction="You help users with time-related questions. Use the get_current_time tool when asked about the current time.",
    tools=[get_current_time],
)
```

### What's new? The `tools` parameter:

```python
tools=[get_current_time],
```

- `tools` — A list of functions that the agent can use
- `[get_current_time]` — We put our function inside a list (square brackets)
- You can add multiple tools: `tools=[get_current_time, calculate, search]`
- **Notice:** We pass the function NAME, not the function CALL. Write `get_current_time` (no parentheses), NOT `get_current_time()`.

```
+----------------------------------------------+
|                                               |
|  tools=[get_current_time]    <-- CORRECT      |
|         ^-- function name, no ()              |
|                                               |
|  tools=[get_current_time()]  <-- WRONG!       |
|         ^-- this CALLS the function           |
|            immediately, which is not           |
|            what we want                        |
|                                               |
+----------------------------------------------+
```

### Updated instruction:

```python
instruction="You help users with time-related questions. Use the get_current_time tool when asked about the current time.",
```

Notice we updated the instruction to mention the tool. This helps the agent know WHEN to use it. You're telling the agent: "Hey, when someone asks about time, you have a tool for that — use it!"

---

## 8.6 — More Tool Examples

Let's look at more tools you can build:

### Tool 2: A Calculator

```python
def calculate(expression: str) -> dict:
    """Evaluates a mathematical expression and returns the result.
    Use this tool when the user asks you to do any math calculation.
    Example expressions: '2 + 3', '100 * 0.15', '(50 + 30) / 4'
    """
    try:
        result = eval(expression)
        return {"expression": expression, "result": str(result)}
    except Exception as e:
        return {"error": f"Could not calculate: {str(e)}"}
```

**What this does:**
- Takes a math expression as a string (like `"2 + 3"`)
- Evaluates it using Python's `eval()` function
- Returns the result
- If something goes wrong, returns an error message instead of crashing

**Why does `expression` have a type hint (`str`)?** Because the agent needs to know WHAT to pass. The type hint `str` tells the agent: "When you call this tool, send me a text string."

---

### Tool 3: A Mock Weather Tool

```python
def get_weather(city: str) -> dict:
    """Returns the current weather for a given city.
    Use this when the user asks about weather conditions.
    """
    # In a real app, you'd call a weather API here.
    # For now, we'll use mock (fake) data for learning.
    mock_weather = {
        "chennai": {"temp": "32C", "condition": "Sunny"},
        "mumbai": {"temp": "28C", "condition": "Rainy"},
        "delhi": {"temp": "22C", "condition": "Foggy"},
        "bangalore": {"temp": "25C", "condition": "Cloudy"},
    }
    city_lower = city.lower()
    if city_lower in mock_weather:
        weather = mock_weather[city_lower]
        return {"city": city, "temperature": weather["temp"], "condition": weather["condition"]}
    else:
        return {"error": f"Weather data not available for {city}"}
```

**What this does:**
- Takes a city name as input
- Looks up the weather in a fake database (in a real app, you'd call a weather API)
- Returns temperature and condition, or an error if the city isn't found

---

### An Agent With Multiple Tools

```python
root_agent = Agent(
    name="helpful_agent",
    model="gemini-2.0-flash",
    description="A helpful agent with time, calculator, and weather tools",
    instruction="""You are a helpful assistant. You have these tools available:
- get_current_time: Use when asked about the current time or date
- calculate: Use when asked to do any math
- get_weather: Use when asked about weather in a city

Always use the appropriate tool instead of guessing. If a tool returns an error, explain the issue to the user politely.""",
    tools=[get_current_time, calculate, get_weather],
)
```

**Notice the instruction now describes ALL three tools.** This helps the agent pick the right tool for the right question.

---

## 8.7 — How the Agent Decides When to Use a Tool

This is a question beginners often ask: "How does the agent KNOW which tool to use?"

Here's the answer:

```
+-----------------------------------------------------------+
|  HOW THE AGENT PICKS A TOOL                               |
|                                                            |
|  Step 1: User asks a question                              |
|          "What's 145 times 37?"                            |
|                                                            |
|  Step 2: Agent (LLM) reads the question + the             |
|          instruction + all tool names and docstrings       |
|                                                            |
|  Step 3: Agent THINKS:                                     |
|          "This is a math question.                         |
|           I have a 'calculate' tool that                   |
|           'Evaluates a mathematical expression'.           |
|           That's exactly what I need!"                     |
|                                                            |
|  Step 4: Agent calls: calculate("145 * 37")                |
|                                                            |
|  Step 5: Tool returns: {"result": "5365"}                  |
|                                                            |
|  Step 6: Agent responds: "145 times 37 equals 5,365!"     |
+-----------------------------------------------------------+
```

**The key insight:** The LLM (Gemini) is smart enough to read tool descriptions and match them to the user's question. That's why good docstrings and clear instructions matter so much.

**What if the question doesn't match any tool?** The agent will answer using its own knowledge (like a regular chatbot). Tools are optional — the agent only uses them when it thinks they're needed.

---

## 8.8 — Built-in Tools: Google Search and Code Execution

ADK comes with some powerful built-in tools you can use without writing any code.

### Google Search Tool

```python
from google.adk.agents import Agent
from google.adk.tools import google_search

root_agent = Agent(
    name="search_agent",
    model="gemini-2.0-flash",
    description="An agent that can search the internet",
    instruction="You help users find information. Use Google Search to find current, accurate answers.",
    tools=[google_search],
)
```

**What this does:**
- `google_search` is a ready-made tool from ADK
- It lets your agent search Google and get real search results
- No need to write the function yourself — ADK provides it

> **When to use:** When your agent needs to find up-to-date information from the internet. Current news, latest prices, recent events — Google Search handles all of this.

### Code Execution Tool

```python
from google.adk.agents import Agent
from google.adk.tools import built_in_code_execution

root_agent = Agent(
    name="coder_agent",
    model="gemini-2.0-flash",
    description="An agent that can write and run Python code",
    instruction="You help users by writing and running Python code to solve problems.",
    tools=[built_in_code_execution],
)
```

**What this does:**
- Lets the agent write Python code AND execute it
- Useful for data analysis, math problems, file processing, and more
- The agent writes code, runs it in a sandbox, and shows you the result

> **When to use:** When the task requires actual computation — data analysis, complex math, generating files, etc.

---

# PART B — MEMORY (STATE)

---

## 8.9 — What is State in ADK?

So far, our tools take input and return output. But what if you want the agent to REMEMBER something?

**Example problem:**

```
You:    "My name is Boopathi"
Agent:  "Nice to meet you, Boopathi!"

(5 messages later...)

You:    "What's my name?"
Agent:  "I'm sorry, I don't know your name."   <-- It FORGOT!
```

This is where **state** comes in.

> **State is a storage space where the agent can save and retrieve information during a conversation.**

**Real-life analogy:** State is like a sticky note pad on the agent's desk. When it learns something important (your name, your preferences, etc.), it writes it on a sticky note. Later, when it needs that information, it reads the sticky note.

---

## 8.10 — Session vs State

Two terms you'll hear a lot — let's clarify them:

```
+------------------------------------------------------+
|                                                       |
|  SESSION = One conversation from start to finish      |
|                                                       |
|  Think of it like a PHONE CALL:                       |
|    - You call a customer service agent (session starts)|
|    - You talk back and forth (messages in the session) |
|    - You hang up (session ends)                       |
|                                                       |
|  STATE = Notes taken DURING that phone call           |
|                                                       |
|  Think of it like the agent's NOTEPAD:                |
|    - "Caller name: Boopathi"                          |
|    - "Issue: wrong item received"                     |
|    - "Order number: #5678"                            |
|    - These notes exist for THIS call only             |
|                                                       |
+------------------------------------------------------+
```

| Term | What It Is | Lasts For |
|------|-----------|-----------|
| **Session** | One conversation (a series of messages back and forth) | From first message to when you close the chat |
| **State** | Data stored during a session | As long as the session is active |

When the session ends (you close the chat), the state is gone — unless you save it somewhere permanent (like a database). We'll cover permanent storage in later lessons.

---

## 8.11 — Using State in Tools

Here's how to save data to state using ADK's `ToolContext`:

### Saving to State:

```python
from google.adk.tools import ToolContext

def remember_name(name: str, tool_context: ToolContext) -> dict:
    """Remembers the user's name for later use."""
    tool_context.state["user_name"] = name
    return {"status": f"I'll remember your name is {name}!"}
```

### Line-by-line explanation:

**Line 1:**
```python
from google.adk.tools import ToolContext
```
- We import `ToolContext` from ADK. This gives our tool access to the session's state.

**Line 3:**
```python
def remember_name(name: str, tool_context: ToolContext) -> dict:
```
- `name: str` — The user's name (a string), which the agent will provide when calling this tool.
- `tool_context: ToolContext` — **This is special.** When ADK sees a parameter with the type `ToolContext`, it automatically passes the context object. You don't need to provide it yourself — ADK injects it.

**Line 4:**
```python
    """Remembers the user's name for later use."""
```
- The docstring tells the agent: "Use this tool when the user tells you their name."

**Line 5:**
```python
    tool_context.state["user_name"] = name
```
- This is the KEY line. It saves the name to state.
- `tool_context.state` is like a dictionary (key-value storage)
- `["user_name"]` is the key (label)
- `name` is the value (the actual name)
- Think of it as writing on a sticky note: "user_name = Boopathi"

**Line 6:**
```python
    return {"status": f"I'll remember your name is {name}!"}
```
- Returns a confirmation message.

---

### Reading From State:

```python
def recall_name(tool_context: ToolContext) -> dict:
    """Recalls the user's previously stored name."""
    user_name = tool_context.state.get("user_name", None)
    if user_name:
        return {"user_name": user_name}
    else:
        return {"error": "I don't know your name yet. Please tell me!"}
```

### Line-by-line explanation:

**Line 3:**
```python
    user_name = tool_context.state.get("user_name", None)
```
- `.get("user_name", None)` — Try to get the value with key `"user_name"`. If it doesn't exist, return `None` instead of crashing.
- This is like looking at the sticky note pad: "Is there a note called 'user_name'? If yes, read it. If no, return nothing."

**Lines 4-6:**
- If the name was found, return it.
- If not, return a helpful error message so the agent can ask the user.

---

### Putting It Together:

```python
import datetime
from google.adk.agents import Agent
from google.adk.tools import ToolContext

def remember_name(name: str, tool_context: ToolContext) -> dict:
    """Remembers the user's name for later use in the conversation."""
    tool_context.state["user_name"] = name
    return {"status": f"I'll remember your name is {name}!"}

def recall_name(tool_context: ToolContext) -> dict:
    """Recalls the user's previously stored name."""
    user_name = tool_context.state.get("user_name", None)
    if user_name:
        return {"user_name": user_name}
    else:
        return {"error": "I don't know your name yet. Please tell me!"}

def get_current_time() -> dict:
    """Returns the current date and time."""
    now = datetime.datetime.now()
    return {"current_time": now.strftime("%Y-%m-%d %H:%M:%S")}

root_agent = Agent(
    name="memory_agent",
    model="gemini-2.0-flash",
    description="An agent that remembers user information",
    instruction="""You are a friendly assistant with memory.
When a user tells you their name, use the remember_name tool to save it.
When a user asks 'what is my name', use the recall_name tool to retrieve it.
You can also tell the time using the get_current_time tool.
Always be warm and personal — use the user's name when you know it.""",
    tools=[remember_name, recall_name, get_current_time],
)
```

### Example conversation:

```
You:    "Hi! My name is Boopathi."
Agent:  (calls remember_name with name="Boopathi")
        "Nice to meet you, Boopathi! I've made a note of your name.
         How can I help you today?"

You:    "What time is it?"
Agent:  (calls get_current_time)
        "It's 2:30 PM, Boopathi! Anything else you'd like to know?"
         ^-- Notice it used your name! (from state)

You:    "What's my name?"
Agent:  (calls recall_name)
        "Your name is Boopathi! I remembered it from earlier."
```

**The agent didn't just remember your name in the chat — it stored it in state and retrieved it using a tool.** This is much more reliable than hoping the LLM remembers from the chat history.

---

## 8.12 — Session Service

ADK manages sessions for you through a **Session Service**. Here's what you need to know:

```
+-------------------------------------------------------+
|  SESSION SERVICE                                       |
|                                                        |
|  What it does:                                         |
|    - Creates a new session when a user starts chatting |
|    - Keeps track of all messages in the session        |
|    - Stores the state (your sticky notes)              |
|    - Ends the session when the chat is over            |
|                                                        |
|  You DON'T need to manage this manually.               |
|  When you use "adk web" or "adk run", ADK handles     |
|  the session service automatically.                    |
|                                                        |
|  For production apps, you can configure where           |
|  sessions are stored (in memory, in a database, etc.)  |
+-------------------------------------------------------+
```

The default session service stores everything in memory — which means when you restart the agent, all sessions are lost. For production apps, you can use database-backed session storage, but we'll cover that in later lessons.

---

# PART C — PROMPTS (INSTRUCTIONS)

---

## 8.13 — What Is the Instruction Parameter?

We've already used the `instruction` parameter, but let's go deeper.

> **The `instruction` is the system prompt — it's the FIRST thing the AI model reads before it sees the user's message.**

Think of it this way:

```
What the AI model receives:
+------------------------------------------------------+
|                                                       |
|  SYSTEM: [Your instruction goes here]                 |
|                                                       |
|  USER: [The user's actual message]                    |
|                                                       |
+------------------------------------------------------+
```

The instruction runs BEFORE every user message. It shapes the agent's entire personality and behavior.

**Real-life analogy:** The instruction is like a manager's briefing before an employee starts work:
- "You work at a shoe store"
- "Be polite to every customer"
- "If they ask about returns, check the order first"
- "Never give discounts above 20%"

---

## 8.14 — Tips for Writing Good Instructions

### Tip 1: Be SPECIFIC About the Agent's Role

```python
# BAD — too vague
instruction="You are helpful."

# GOOD — clear role
instruction="You are a customer support agent for ShoeWorld, an online shoe store. You help customers with order tracking, returns, and product questions."
```

**Why?** The more specific you are, the more consistent the agent's behavior. "Helpful" could mean anything. "Customer support agent for ShoeWorld" gives the agent a clear identity.

---

### Tip 2: Tell the Agent WHAT to Do AND What NOT to Do

```python
# BAD — only says what to do
instruction="Answer customer questions."

# GOOD — has boundaries
instruction="""You are a support agent for ShoeWorld.
You CAN: answer questions about orders, products, returns, and shipping.
You CANNOT: discuss competitors, give medical advice, or share personal opinions about politics.
If someone asks about something outside your scope, politely say: 'I can only help with ShoeWorld-related questions.'"""
```

**Why?** Without boundaries, the agent might try to answer questions it shouldn't. Setting limits keeps it focused.

---

### Tip 3: Describe How to Use Each Tool

```python
# BAD — tools mentioned but no guidance
instruction="You have tools. Use them."

# GOOD — clear tool guidance
instruction="""You have these tools:
- get_order_status: Use when a customer asks about their order. Requires the order ID.
- process_return: Use when a customer wants to return an item. Ask for the order ID first.
- search_products: Use when a customer asks about products. You can search by name or category.

IMPORTANT: Always ask for the order ID before using get_order_status or process_return."""
```

**Why?** Even though tools have docstrings, adding tool guidance in the instruction gives the agent extra context about WHEN and HOW to use them.

---

### Tip 4: Set the Tone and Style

```python
# For a formal business agent:
instruction="You are a professional financial advisor. Use formal language. Always address the user as 'Sir' or 'Ma'am'. Provide precise numbers and cite sources."

# For a casual friendly agent:
instruction="You are a friendly coding buddy! Use casual language. Use examples to explain things. It's okay to use humor. Encourage the user when they're learning."
```

---

### Tip 5: Handle Edge Cases

```python
instruction="""You are a travel booking agent.
If the user asks for a destination you don't have data on, say: 'I don't have information about that destination yet, but I can help with popular destinations in India.'
If the user gives incomplete information (no dates, no budget), ask follow-up questions before searching.
If no flights match the criteria, suggest alternatives (different dates, nearby airports)."""
```

**Why?** Agents will encounter unexpected situations. Instructions for edge cases prevent the agent from getting confused or giving bad responses.

---

## 8.15 — Dynamic Instructions (Advanced)

Sometimes you want the instruction to CHANGE based on context. For example:
- Show different instructions during business hours vs. after hours
- Change behavior based on the user's subscription level

You can pass a **function** instead of a string for the instruction:

```python
import datetime

def get_instruction() -> str:
    """Returns different instructions based on the time of day."""
    current_hour = datetime.datetime.now().hour

    if 9 <= current_hour < 18:
        return """You are a customer support agent for ShoeWorld.
Our office is currently OPEN (9 AM - 6 PM).
You can help with orders, returns, and complaints.
For urgent issues, offer to connect the customer with a human agent."""
    else:
        return """You are a customer support agent for ShoeWorld.
Our office is currently CLOSED.
You can answer general questions, but for order issues, returns, or complaints,
ask the customer to come back during business hours (9 AM - 6 PM) or leave their email
so we can contact them tomorrow."""

root_agent = Agent(
    name="support_agent",
    model="gemini-2.0-flash",
    description="A customer support agent with time-aware instructions",
    instruction=get_instruction,
    tools=[],
)
```

### What's happening here?

- Instead of `instruction="some string"`, we pass `instruction=get_instruction` (a function)
- ADK calls this function before every interaction
- The function checks the time and returns different instructions
- During office hours: full support
- After hours: limited support, asks users to come back

**Real-life analogy:** It's like a store that has different rules during business hours (full service) vs. after hours (only voicemail).

---

## 8.16 — Good vs Bad Prompts (Examples)

Let's look at real examples:

### Example 1: A Recipe Agent

```python
# BAD
instruction="Help with recipes."

# GOOD
instruction="""You are Chef Bot, a friendly cooking assistant.
When a user asks for a recipe:
1. Ask about dietary restrictions (vegetarian, allergies, etc.)
2. Ask how many servings they need
3. Provide the recipe with ingredients, steps, and cooking time
4. Offer tips for beginners

If the user asks about a dish you're not sure about, be honest and suggest similar dishes you know well.
Always use metric measurements (grams, ml) and include approximate calories per serving."""
```

### Example 2: A Code Review Agent

```python
# BAD
instruction="Review code."

# GOOD
instruction="""You are a senior code reviewer.
When reviewing code:
1. First, identify any BUGS or errors
2. Then, suggest IMPROVEMENTS for readability
3. Then, check for SECURITY issues
4. Finally, rate the code quality from 1-10

Format your review as:
- Bugs: (list of bugs)
- Improvements: (list of suggestions)
- Security: (any security concerns)
- Rating: X/10

Be constructive, not critical. Explain WHY each change helps. If the code is good, say so!"""
```

**The pattern:** Good instructions are structured, specific, and give the agent a clear framework for how to respond.

---

## 8.17 — Lesson 8 Summary

```
+-----------------------------------------------------+
|              LESSON 8 — KEY TAKEAWAYS               |
|                                                      |
|  TOOLS:                                              |
|  1. Tools are Python functions the agent can call    |
|  2. The DOCSTRING is critical — the agent reads it   |
|     to decide when to use the tool                   |
|  3. Tools should return dictionaries                 |
|  4. Pass functions to tools=[] (no parentheses!)     |
|  5. Built-in tools: google_search,                   |
|     built_in_code_execution                          |
|                                                      |
|  MEMORY (STATE):                                     |
|  6. State lets the agent remember things during      |
|     a session (like a sticky note pad)               |
|  7. Use ToolContext to read and write state           |
|  8. State lasts for the session, then is gone        |
|                                                      |
|  PROMPTS:                                            |
|  9. Instructions shape the agent's personality       |
|     and behavior — they are the MOST important part  |
|  10. Be specific, set boundaries, describe tools,    |
|      and handle edge cases                           |
|  11. You can use dynamic instructions with           |
|      functions for context-aware behavior            |
|                                                      |
+-----------------------------------------------------+
```

---

> **Type NEXT to continue to Lesson 9: Google ADK — Error Handling, Debugging, and Best Practices**
