# Lesson 3: Scripts vs Agents vs Frameworks

> **Course:** Google ADK & Agno — From Zero to Production
> **Part:** 1 — Foundations
> **Difficulty:** Beginner
> **Previous:** [Lesson 2 — What Problems Do Agents Solve?](lesson-02-what-problems-do-agents-solve.md)

---

## 3.1 — Why This Lesson Matters

Before we start building agents with Google ADK and Agno, you need to clearly understand **three different ways** to solve problems with code:

1. **Normal Python scripts** — you write every step
2. **AI agents** — the AI figures out the steps
3. **Agent frameworks** — toolkits that make building agents easy

If you mix these up, you'll either **overcomplicate simple tasks** or **struggle with complex ones**. This lesson makes the difference crystal clear.

---

## 3.2 — What is a Normal Python Script?

A script is a set of instructions that runs **top to bottom, exactly as you wrote them**. It does not think. It does not decide. It just follows your orders.

Think of it like a **recipe**:

> "Boil water. Add pasta. Wait 10 minutes. Drain. Serve."

The cook (your computer) follows each step in order. If the pasta is already cooked at 7 minutes? Too bad — the recipe says 10 minutes, so it waits 10 minutes. If there's no pasta in the kitchen? The recipe doesn't have a backup plan. It just fails.

### Example: A Script That Fetches Weather

```python
# weather_script.py
# A normal Python script that gets the weather for ONE city

import requests  # A library that lets us talk to websites/APIs

# Step 1: Define the city (HARDCODED — you chose this in advance)
city = "Chennai"

# Step 2: Define the API URL (a web address that gives weather data)
api_key = "your_api_key_here"
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

# Step 3: Call the API (send a request to the weather service)
response = requests.get(url)

# Step 4: Extract the temperature from the response
data = response.json()                # Convert the response to a Python dictionary
temperature = data["main"]["temp"]    # Get the temperature value

# Step 5: Print the result
print(f"The temperature in {city} is {temperature} degrees Celsius.")
```

### Let's break down every line:

| Line | What It Does | Why |
|------|-------------|-----|
| `import requests` | Loads the `requests` library | We need it to make web calls (like opening a website) |
| `city = "Chennai"` | Stores the city name in a variable | This is HARDCODED — it will always be Chennai unless you edit the code |
| `api_key = "your_api_key_here"` | Stores your API key | The weather service needs this to identify you (like a password) |
| `url = f"https://..."` | Builds the web address to call | The `f` string lets us insert variables like `{city}` into the URL |
| `response = requests.get(url)` | Sends a request to the weather API | Like opening a webpage and getting back the data |
| `data = response.json()` | Converts the response to a dictionary | The API sends data in JSON format; `.json()` makes it readable in Python |
| `temperature = data["main"]["temp"]` | Pulls out just the temperature | The response has lots of data; we only want the temperature number |
| `print(f"...")` | Shows the result on screen | This is the final output the user sees |

### What's the problem with this script?

```
+-------------------------------------------+
|     LIMITATIONS OF A NORMAL SCRIPT        |
|                                           |
|  - City is hardcoded (only Chennai)       |
|  - If the API fails, the script CRASHES   |
|  - It can't decide to try a backup API    |
|  - It can't answer follow-up questions    |
|  - Want Mumbai too? Edit the code.        |
|  - Want to also send an email? Rewrite.   |
|  - Every change = changing code           |
+-------------------------------------------+
```

---

## 3.3 — What is an AI Agent?

An agent is a program that has a **brain** (an AI model). Instead of you writing every step, the agent **figures out what steps to take on its own**.

Think of it like a **personal assistant**:

> You say: "Find out the weather wherever my meeting is tomorrow and tell me what to wear."

Your assistant THINKS:
- "First, let me check the calendar to see where the meeting is."
- "Oh, it's in Mumbai. Let me check Mumbai's weather."
- "It's going to rain. I should suggest carrying an umbrella."

**You didn't tell the assistant each step. You gave a GOAL, and the assistant figured out HOW to achieve it.**

### Same Weather Task — But Done by an Agent

Instead of hardcoding "Chennai", imagine saying to an agent:

> "What's the weather like? Should I carry an umbrella?"

The agent:
1. **THINKS**: "The user wants weather info. But for which city? Let me check their location."
2. **ACTS**: Calls a location tool to find the user's city -> gets "Mumbai"
3. **THINKS**: "Now I know the city. Let me get the weather."
4. **ACTS**: Calls the weather API for Mumbai -> gets "28 degrees, heavy rain expected"
5. **THINKS**: "It's going to rain. I should recommend an umbrella."
6. **RESPONDS**: "It's 28 degrees in Mumbai with heavy rain expected. Definitely carry an umbrella!"

**The agent made DECISIONS at every step.** The script could never do this.

---

## 3.4 — What is an Agent Framework?

An agent framework is a **toolkit that gives you pre-built pieces** so you don't have to build everything from scratch.

Think of it like **LEGO bricks**:

> Building an agent from scratch = carving each brick out of wood yourself
> Building with a framework = snapping LEGO bricks together

A framework gives you:

```
+-----------------------------------------------+
|        WHAT A FRAMEWORK PROVIDES              |
|                                               |
|  +-- Connection to AI models (Gemini, GPT)    |
|  +-- The agent loop (think-act-observe)       |
|  +-- Tool management (register, call, handle) |
|  +-- Memory management                       |
|  +-- Error handling and retries               |
|  +-- Multi-agent support                      |
|  +-- Logging and debugging tools              |
|                                               |
|  YOU just write:                              |
|  +-- What your agent should do (instructions) |
|  +-- What tools it can use (your functions)   |
+-----------------------------------------------+
```

**Without a framework**, you write hundreds of lines of plumbing code just to get the basics working. **With a framework**, you write 10-20 lines and have a working agent.

---

## 3.5 — Side-by-Side Comparison

Let's put all three approaches next to each other:

| Feature | Normal Script | AI Agent (No Framework) | Agent + Framework |
|---------|--------------|------------------------|-------------------|
| **Who decides the steps?** | You, the programmer | The AI model | The AI model |
| **Can it handle surprises?** | No — crashes or gives wrong result | Yes — it adapts | Yes — it adapts |
| **How much code do YOU write?** | All of it | A lot (agent loop, tool system, memory, etc.) | Very little (framework handles the hard parts) |
| **Can it use tools?** | Only if you code each one manually | Yes, but you build the tool system yourself | Yes, built-in tool system |
| **Can it remember context?** | No (unless you build it) | Yes, but you build memory yourself | Yes, built-in memory |
| **Speed to build?** | Fast for simple tasks | Slow (lots of plumbing code) | Fast (even for complex agents) |
| **Flexibility** | You control everything | Full control but lots of work | Less control but much faster |
| **Best for** | Simple, predictable tasks | Learning how agents work internally | Building real-world production agents |

---

## 3.6 — Code Example 1: The Normal Script

Let's build a simple task: **Get the weather for a city and give clothing advice.**

### The Script Way (You Decide Everything)

```python
# weather_advice_script.py
# A normal script — every decision is made by YOU, the programmer

import requests  # Library to make web requests

def get_weather(city):
    """Call the weather API and return temperature and condition."""
    api_key = "your_api_key_here"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)        # Send request to weather API
    data = response.json()              # Parse the response
    temp = data["main"]["temp"]         # Get temperature
    condition = data["weather"][0]["main"]  # Get condition (Rain, Clear, etc.)
    return temp, condition

def give_advice(temp, condition):
    """Give clothing advice based on weather — all rules written by YOU."""
    # YOU decided these rules. The program just follows them.
    if temp > 35:
        advice = "It's very hot. Wear light cotton clothes."
    elif temp > 25:
        advice = "It's warm. A t-shirt and shorts should be fine."
    elif temp > 15:
        advice = "It's cool. Bring a light jacket."
    else:
        advice = "It's cold. Wear a warm coat."

    # YOU decided to check for rain. What about snow? Fog? Hail?
    if condition == "Rain":
        advice += " Don't forget an umbrella!"

    return advice

# --- Main program ---
city = "Chennai"                         # HARDCODED city
temp, condition = get_weather(city)      # Get weather data
advice = give_advice(temp, condition)    # Get advice based on rules
print(f"Weather in {city}: {temp} degrees C, {condition}")
print(f"Advice: {advice}")
```

### Line-by-line explanation:

| Line | What It Does | Why It Matters |
|------|-------------|----------------|
| `def get_weather(city):` | Creates a function that takes a city name | Organizes the weather-fetching code into a reusable block |
| `response = requests.get(url)` | Calls the weather API | This is the only "action" the script takes — one fixed API call |
| `data["main"]["temp"]` | Digs into the response to get the temperature | You need to know the exact structure of the API response |
| `data["weather"][0]["main"]` | Gets the weather condition (Rain, Clear, etc.) | The `[0]` means "first item in the list" — APIs often return lists |
| `def give_advice(temp, condition):` | Creates a function with YOUR hardcoded rules | These rules are YOUR decisions, not the program's |
| `if temp > 35:` | Checks if temperature is above 35 | YOU chose 35 as the threshold. Is that right for everyone? Maybe not. |
| `if condition == "Rain":` | Checks if it's raining | What about "Drizzle"? "Thunderstorm"? Those won't match "Rain"! |
| `city = "Chennai"` | Hardcodes the city | Change this = edit code. No flexibility at all. |

### The Problems:

1. What if the user is in Mumbai? You have to change the code.
2. What if the condition is "Thunderstorm"? Your "Rain" check misses it.
3. What if the user asks "What about tomorrow?" The script has no idea what to do.
4. What if the weather API is down? The script crashes.

---

## 3.7 — Code Example 2: A "Manual" Agent (No Framework)

Now let's build the **same weather task as an agent** — but WITHOUT using any framework. This shows you what's happening INSIDE an agent.

**Warning**: This is more code because you're building the agent machinery yourself.

```python
# weather_agent_manual.py
# An AI agent built from scratch — no framework
# This shows what happens INSIDE an agent

import requests
import json

# ============================================================
# PART 1: Define the tools the agent can use
# ============================================================

def get_weather(city):
    """Tool: Get current weather for a city."""
    api_key = "your_api_key_here"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()
    return {
        "city": city,
        "temperature": data["main"]["temp"],
        "condition": data["weather"][0]["main"],
        "humidity": data["main"]["humidity"]
    }

def get_user_location():
    """Tool: Detect the user's city from their IP address."""
    response = requests.get("https://ipapi.co/json/")
    data = response.json()
    return {"city": data["city"], "country": data["country_name"]}

# A dictionary of all available tools
available_tools = {
    "get_weather": get_weather,
    "get_user_location": get_user_location,
}

# ============================================================
# PART 2: The function that talks to the AI model
# ============================================================

def call_llm(messages, tools_description):
    """
    Send messages to an AI model (like Gemini or GPT) and get a response.
    The model can either:
      (a) Reply with text (final answer), OR
      (b) Ask to call a tool (function call)
    """
    # In real code, this would call the Gemini or OpenAI API.
    # Here we show the CONCEPT of what happens.

    api_key = "your_llm_api_key"
    response = requests.post(
        "https://api.openai.com/v1/chat/completions",  # or Gemini endpoint
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": "gpt-4",
            "messages": messages,             # The conversation so far
            "tools": tools_description,       # What tools the model can use
        }
    )
    return response.json()

# ============================================================
# PART 3: The Agent Loop — the HEART of the agent
# ============================================================

def run_agent(user_input):
    """
    The main agent loop.
    This is the think -> act -> observe cycle.
    """

    # Describe our tools so the AI model knows what's available
    tools_description = [
        {
            "type": "function",
            "function": {
                "name": "get_weather",
                "description": "Get current weather for a given city",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "city": {"type": "string", "description": "The city name"}
                    },
                    "required": ["city"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "get_user_location",
                "description": "Get the user's current city based on their IP",
                "parameters": {
                    "type": "object",
                    "properties": {}
                }
            }
        }
    ]

    # Start the conversation with a system prompt (agent's instructions)
    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful weather assistant. "
                "When the user asks about weather, use your tools to get real data. "
                "If the user doesn't mention a city, detect their location first. "
                "Give practical clothing advice based on the weather."
            )
        },
        {
            "role": "user",
            "content": user_input
        }
    ]

    # ---------------------------------------------------
    # THE AGENT LOOP — keep going until we get a final answer
    # ---------------------------------------------------
    max_iterations = 5   # Safety limit so we don't loop forever

    for i in range(max_iterations):
        print(f"\n--- Agent Loop: Iteration {i + 1} ---")

        # STEP 1: THINK — Send everything to the AI model
        response = call_llm(messages, tools_description)
        assistant_message = response["choices"][0]["message"]

        # STEP 2: DECIDE — Did the model want to use a tool, or give a final answer?

        if "tool_calls" not in assistant_message:
            # No tool call — the model is giving its FINAL ANSWER
            final_answer = assistant_message["content"]
            print(f"Agent's Final Answer: {final_answer}")
            return final_answer

        # STEP 3: ACT — The model wants to use a tool. Let's call it!
        for tool_call in assistant_message["tool_calls"]:
            tool_name = tool_call["function"]["name"]           # Which tool?
            tool_args = json.loads(tool_call["function"]["arguments"])  # What input?

            print(f"Agent is calling tool: {tool_name}({tool_args})")

            # Actually call the tool function
            tool_function = available_tools[tool_name]
            tool_result = tool_function(**tool_args)   # Run the tool!

            print(f"Tool returned: {tool_result}")

            # STEP 4: OBSERVE — Add the tool result to the conversation
            messages.append(assistant_message)                # Add model's request
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call["id"],
                "content": json.dumps(tool_result)            # Add tool's result
            })

        # Now we LOOP BACK to Step 1 — the model will think again
        # with the new information from the tool.

    return "Sorry, I couldn't complete the task. Please try again."

# ============================================================
# PART 4: Run the agent
# ============================================================

user_question = "What's the weather like? Should I carry an umbrella?"
run_agent(user_question)
```

### Line-by-line breakdown of the key parts:

**The Tools (Part 1):**

| Line | What It Does |
|------|-------------|
| `def get_weather(city):` | Defines a tool the agent CAN use (not MUST use — the agent decides) |
| `available_tools = {...}` | A dictionary mapping tool names to functions, so we can look them up later |

**The LLM Call (Part 2):**

| Line | What It Does |
|------|-------------|
| `"messages": messages` | Sends the entire conversation history so the model has context |
| `"tools": tools_description` | Tells the model what tools are available (like giving a worker a toolbox) |

**The Agent Loop (Part 3) — This is the most important part:**

| Line | What It Does | Why |
|------|-------------|-----|
| `for i in range(max_iterations):` | Limits the loop to 5 cycles | Safety — prevents infinite loops if something goes wrong |
| `response = call_llm(messages, tools_description)` | **THINK** — asks the AI model what to do next | The model looks at the conversation and decides |
| `if "tool_calls" not in assistant_message:` | **DECIDE** — checks if the model wants to use a tool or give a final answer | If no tool call, the model is done thinking and ready to answer |
| `tool_function = available_tools[tool_name]` | **ACT** — looks up the tool function by name | Connects the model's request to actual code |
| `tool_result = tool_function(**tool_args)` | **ACT** — actually runs the tool | `**tool_args` unpacks the dictionary as function arguments |
| `messages.append({...tool result...})` | **OBSERVE** — adds the tool result back to the conversation | So the model can see what the tool returned and decide what to do next |

### How this plays out:

```
User: "What's the weather like? Should I carry an umbrella?"

--- Agent Loop: Iteration 1 ---
  THINK: "User didn't say a city. Let me detect their location."
  ACT:   Calls get_user_location()
  OBSERVE: Got {"city": "Mumbai", "country": "India"}

--- Agent Loop: Iteration 2 ---
  THINK: "User is in Mumbai. Now let me get Mumbai's weather."
  ACT:   Calls get_weather("Mumbai")
  OBSERVE: Got {"city": "Mumbai", "temperature": 28, "condition": "Rain", "humidity": 85}

--- Agent Loop: Iteration 3 ---
  THINK: "I have all the info. It's rainy. Let me give my final answer."
  ANSWER: "It's 28 degrees C in Mumbai with rain and 85% humidity.
           Definitely carry an umbrella! Wear light, quick-dry clothes
           since it's warm but wet."
```

**Notice**: The agent used TWO tools in the right order, without us telling it to. It DECIDED on its own.

---

## 3.8 — Code Example 3: An Agent Using a Framework

Now let's do the **exact same task** using a framework pattern. Watch how much LESS code you need.

```python
# weather_agent_framework.py
# Same weather agent — but built using a framework
# This example shows a conceptual framework pattern
# (Google ADK and Agno follow very similar patterns — you'll learn them soon!)

from agent_framework import Agent, Tool  # Import from the framework

# ============================================================
# STEP 1: Define your tools (same as before, but simpler)
# ============================================================

@Tool                              # This decorator tells the framework "this is a tool"
def get_weather(city: str) -> dict:
    """Get current weather for a given city."""
    import requests
    api_key = "your_api_key_here"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()
    return {
        "city": city,
        "temperature": data["main"]["temp"],
        "condition": data["weather"][0]["main"],
    }

@Tool
def get_user_location() -> dict:
    """Detect the user's city from their IP address."""
    import requests
    response = requests.get("https://ipapi.co/json/")
    data = response.json()
    return {"city": data["city"]}

# ============================================================
# STEP 2: Create the agent (THIS is where the framework shines)
# ============================================================

weather_agent = Agent(
    name="WeatherAssistant",                 # Give the agent a name
    model="gemini-2.0-flash",                # Which AI model to use as the brain
    instructions=(                           # The agent's job description
        "You are a helpful weather assistant. "
        "When the user asks about weather, use your tools to get real data. "
        "If the user doesn't mention a city, detect their location first. "
        "Give practical clothing advice based on the weather."
    ),
    tools=[get_weather, get_user_location],  # What tools the agent can use
)

# ============================================================
# STEP 3: Run the agent (one line!)
# ============================================================

response = weather_agent.run("What's the weather like? Should I carry an umbrella?")
print(response)
```

### That's it. Seriously.

### Line-by-line explanation:

| Line | What It Does | Why |
|------|-------------|-----|
| `from agent_framework import Agent, Tool` | Imports the framework's building blocks | The framework provides `Agent` and `Tool` classes so you don't build them |
| `@Tool` | Marks a function as a tool the agent can use | The framework automatically creates the tool description (you did this manually in the previous example!) |
| `def get_weather(city: str) -> dict:` | Same tool function, but with **type hints** (`str`, `dict`) | The framework uses these hints to auto-generate the tool schema |
| `Agent(name=..., model=..., instructions=..., tools=...)` | Creates the agent in ONE call | The framework handles the loop, memory, error handling — everything |
| `weather_agent.run(...)` | Runs the agent with user input | The framework runs the entire think-act-observe loop for you |

### What you DIDN'T have to write:

```
+---------------------------------------------------+
|   THINGS THE FRAMEWORK HANDLES FOR YOU            |
|                                                   |
|   - The agent loop (think -> act -> observe)      |
|   - Tool description schemas                      |
|   - Connecting to the AI model                    |
|   - Parsing tool calls from the model             |
|   - Sending tool results back to the model        |
|   - Error handling and retries                    |
|   - Conversation memory                          |
|   - Safety limits (max iterations)                |
|                                                   |
|   You wrote: ~30 lines                            |
|   The framework handles: ~300+ lines behind       |
|   the scenes                                      |
+---------------------------------------------------+
```

---

## 3.9 — The Big Picture: All Three Approaches

Here's how they compare visually:

```
APPROACH 1: Normal Script
+------------------------------------------------------------------+
|  You write EVERY step. The program just follows orders.          |
|                                                                  |
|  YOUR CODE: Step 1 --> Step 2 --> Step 3 --> Step 4 --> Done     |
|                                                                  |
|  No thinking. No decisions. Fixed path.                          |
+------------------------------------------------------------------+

APPROACH 2: Manual Agent (No Framework)
+------------------------------------------------------------------+
|  You build the brain, tools, loop, memory — EVERYTHING.          |
|                                                                  |
|  YOUR CODE:                                                      |
|  +-- Define tools                                                |
|  +-- Build tool descriptions                                     |
|  +-- Write LLM connection code                                   |
|  +-- Write the agent loop          <-- This is the hard part     |
|  +-- Handle tool calls                                           |
|  +-- Manage conversation memory                                  |
|  +-- Handle errors                                               |
|                                                                  |
|  Lots of work, but you understand everything.                    |
+------------------------------------------------------------------+

APPROACH 3: Agent with Framework
+------------------------------------------------------------------+
|  The framework provides the engine. You provide the directions.  |
|                                                                  |
|  YOUR CODE:                                                      |
|  +-- Define tools (your functions)                               |
|  +-- Create agent (name, model, instructions, tools)             |
|  +-- Run it                                                      |
|                                                                  |
|  FRAMEWORK handles everything else automatically.                |
+------------------------------------------------------------------+
```

---

## 3.10 — When to Use Which Approach

This is the practical question: **which approach should you pick for your project?**

### Use a Normal Script when:

- The task is **simple and predictable** (e.g., "fetch data from API every hour")
- The steps **never change** (same input -> same steps -> same output)
- You need **maximum speed** (no AI thinking time)
- You need **100% predictable** results (no variation)
- You're on a **tight budget** (no LLM API costs)

**Examples:** Data backups, file conversions, scheduled reports, CRON jobs.

### Use a Manual Agent (No Framework) when:

- You're **learning** how agents work internally
- You need **total control** over every piece of the agent
- You have **very specific requirements** that no framework supports
- You're building your **own** framework

**Examples:** Research projects, custom AI systems, learning exercises.

### Use an Agent Framework when:

- You're building a **real product** that needs agents
- You want to **ship fast** without reinventing the wheel
- You need **production features** (logging, retries, multi-agent)
- You want to **focus on your business logic**, not plumbing code

**Examples:** Customer support bots, research assistants, automation systems, any production AI agent.

### A Simple Decision Guide:

```
Is the task simple and the same every time?
  |
  +-- YES --> Use a normal script. Don't overcomplicate it.
  |
  +-- NO --> Does the task need thinking/decisions?
              |
              +-- YES --> Do you want to learn how agents work internally?
              |            |
              |            +-- YES --> Build a manual agent (great for learning!)
              |            |
              |            +-- NO --> Use a framework (faster to build, production-ready)
              |
              +-- NO --> Use a normal script with some if-else logic.
```

---

## 3.11 — Key Insight: Frameworks Don't Replace Understanding

Here's something important:

> **Using a framework without understanding agents is like driving a car without knowing what the engine does.**

You CAN do it. But when something breaks, you won't know how to fix it.

That's exactly why we showed you the manual agent (Example 2) before the framework agent (Example 3). In this course, we'll use frameworks (Google ADK and Agno) to build agents, but you'll always understand **what's happening underneath**.

---

## 3.12 — Lesson 3 Summary

```
+-------------------------------------------------------+
|              LESSON 3 — KEY TAKEAWAYS                 |
|                                                       |
|  1. A SCRIPT follows your exact instructions,         |
|     step by step. No thinking. No adapting.           |
|                                                       |
|  2. An AGENT has an AI brain that thinks,             |
|     decides which tools to use, and adapts            |
|     when things go wrong.                             |
|                                                       |
|  3. A FRAMEWORK is a toolkit that handles the         |
|     hard parts (agent loop, tools, memory)            |
|     so you can focus on YOUR logic.                   |
|                                                       |
|  4. Use scripts for simple, fixed tasks.              |
|     Use agents for tasks that need thinking.          |
|     Use frameworks to build agents fast.              |
|                                                       |
|  5. Understanding how agents work INSIDE              |
|     (the manual approach) makes you better            |
|     at using frameworks.                              |
|                                                       |
+-------------------------------------------------------+
```

---

## 3.13 — What's Coming Next?

In **Lesson 4**, we will learn:
- Where Google ADK and Agno fit in the world of AI agent frameworks
- How they compare to other frameworks (LangChain, CrewAI, AutoGen)
- When to use ADK vs. Agno
- What we'll build in this course

---

> **Type NEXT to continue to Lesson 4: Where Google ADK and Agno Fit in the Real World**
