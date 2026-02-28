# Lesson 5: What is Google ADK?

> **Course:** Google ADK & Agno — From Zero to Production
> **Part:** 2 — Google ADK
> **Difficulty:** Beginner
> **Previous:** [Lesson 4](lesson-04-what-are-llms-and-apis.md)

---

## 5.1 — Let's Start With a Story

Imagine you want to build a house.

You COULD go to the forest, chop down trees, make your own bricks, forge your own nails, and build everything from raw materials.

OR you could go to a hardware store, buy pre-made bricks, nails, doors, windows, and plumbing kits. Now you just focus on DESIGNING your house instead of making every single piece yourself.

**Google ADK is like that hardware store — but for AI agents.**

Instead of building everything from scratch (connecting to AI models, writing the agent loop, building tool systems, handling memory), ADK gives you all these parts **pre-built and ready to use**.

You just focus on what YOUR agent should do.

---

## 5.2 — What Does ADK Stand For?

> **ADK = Agent Development Kit**

Let's break that name down:

| Word           | Meaning                                                         |
|----------------|----------------------------------------------------------------|
| **Agent**      | The AI programs that can think, decide, and act (Lesson 1!)    |
| **Development**| The process of BUILDING software                               |
| **Kit**        | A collection of tools and parts that come together in a box     |

So ADK is literally a **kit for developing agents**. A box of tools, parts, and helpers that Google made to help you build AI agents quickly.

### Who Made It?

Google. The same company that makes:
- **Gemini** (their AI model — the "brain")
- **Google Cloud** (servers and services)
- **Google Search**, Gmail, YouTube, etc.

ADK is **open-source**, which means:
- The code is FREE and publicly available
- Anyone can use it, modify it, or contribute to it
- You can see exactly how it works inside

---

## 5.3 — What Can You Build With ADK?

Here are real things you can build with Google ADK:

| Agent Type                  | What It Does                                                    |
|-----------------------------|-----------------------------------------------------------------|
| **Customer Support Agent**  | Answers customer questions, looks up orders, processes refunds  |
| **Research Agent**          | Searches the web, reads articles, writes summaries              |
| **Code Helper Agent**       | Reads your code, finds bugs, suggests fixes                    |
| **Data Analysis Agent**     | Takes a question, queries databases, creates charts             |
| **Personal Assistant**      | Manages your calendar, sends emails, sets reminders            |
| **Multi-Agent System**      | Multiple agents working TOGETHER — one researches, one writes, one reviews |

And the best part? Each of these can be built in **just a few lines of code** with ADK.

---

## 5.4 — Key Features of Google ADK

ADK comes packed with features. Let's look at each one and understand WHY it matters.

### Feature 1: Built-in Agent Loop

Remember the agent loop from Lesson 1? (Think -> Act -> Observe -> Think again)

**Without ADK**, you'd have to code this entire loop yourself — handling when the agent should call a tool, when it should stop, what happens if a tool fails, etc.

**With ADK**, this loop is already built in. You just create an agent, give it tools, and the loop runs automatically.

```
Why this matters:
You don't reinvent the wheel. ADK handles the hard looping logic for you.
```

### Feature 2: Tool System

ADK makes it SUPER easy to give your agent abilities. There are three types of tools:

**a) Function Tools — Your own Python functions**
```python
# You write a normal Python function
def get_weather(city: str) -> str:
    """Get the current weather for a city."""
    return f"The weather in {city} is 32 degrees and sunny."

# ADK automatically turns this into a tool the agent can use!
```

**b) Built-in Tools — Ready-made tools from Google**
- `google_search` — Agent can search the internet using Google
- `code_execution` — Agent can write and run Python code on the fly

**c) Third-party Tools — Connecting to other services**
- APIs, databases, other services

```
Why this matters:
Adding abilities to your agent is as simple as writing a Python function.
ADK handles all the complicated stuff (describing the tool to the AI,
parsing its response, calling the function, returning the result).
```

### Feature 3: Memory and Session Management

ADK keeps track of conversations automatically.

- **Session**: One conversation between a user and the agent (like one chat thread)
- **State**: Data the agent needs to remember (like the user's name or preferences)

```
Why this matters:
Without this, your agent would forget everything after each message.
ADK handles remembering things so your agent feels natural to talk to.
```

### Feature 4: Multi-Agent Orchestration

This is where things get REALLY powerful. You can have **multiple agents working together**, like a team:

```
+------------------+
|  MANAGER AGENT   |  <-- Receives the user's request, decides who to assign it to
+--------+---------+
         |
    +----+----+
    |         |
    v         v
+--------+ +--------+
|RESEARCH| | WRITER |  <-- Specialist agents that each do one thing well
| AGENT  | | AGENT  |
+--------+ +--------+
```

- The **Manager Agent** gets the request: "Write a blog post about AI trends"
- It sends the research part to the **Research Agent**
- It sends the writing part to the **Writer Agent**
- The Manager combines everything and returns the final result

```
Why this matters:
Just like in a real company, specialized team members are better than
one person doing everything. Same with agents!
```

### Feature 5: Built-in Web UI for Testing

ADK comes with a ready-made web interface. You run one command and get a chat window in your browser where you can talk to your agent and test it.

No need to build a frontend. No need to set up a server. It's included.

```
Why this matters:
You can test your agent in seconds without writing any UI code.
```

### Feature 6: Easy Deployment to Google Cloud

When your agent is ready for the real world, ADK makes it easy to deploy to:

- **Vertex AI Agent Engine** — Google's managed platform for running agents
- **Cloud Run** — Google's container service
- **Any server** — You can also run it anywhere else

```
Why this matters:
Going from "works on my laptop" to "works for real users" is the
hardest part of building software. ADK makes this step much easier.
```

---

## 5.5 — How ADK Works Internally

This is the most important section. Let's see what happens INSIDE ADK when you talk to an agent.

### The Journey of a Message

When you type "What's the weather in Chennai?" — here's what happens step by step:

```
+--------+     +--------+     +-------+     +---------+     +-------+
|  YOU   | --> | RUNNER | --> | AGENT | --> |   LLM   | --> | TOOLS |
| (User) |     |        |     |       |     | (Gemini)|     |       |
+--------+     +--------+     +-------+     +---------+     +-------+
                   |              |              |              |
                   |              |              |              |
                   v              v              v              v
               Manages        Has the        Thinks &       Actually
               the whole      prompts &      decides        DO things
               process        tools list     what to do     (get weather,
                                                            search, etc.)
```

Now let's walk through each step:

```
Step 1: USER sends message
   "What's the weather in Chennai?"
        |
        v
Step 2: RUNNER receives the message
   The Runner is like a "manager" that coordinates everything.
   It creates a Session (conversation record) and passes
   the message to the Agent.
        |
        v
Step 3: AGENT gets the message
   The Agent holds:
   - The system prompt ("You are a helpful weather assistant")
   - The list of available tools (get_weather, search_google, etc.)
   - The conversation history
   It packages all of this and sends it to the LLM.
        |
        v
Step 4: LLM (Gemini) thinks about the message
   Gemini sees:
   - The system prompt
   - The user's question
   - The available tools and their descriptions
   Gemini DECIDES: "I should call the get_weather tool with city=Chennai"
        |
        v
Step 5: TOOL gets called
   ADK sees that the LLM wants to call a tool.
   ADK calls YOUR Python function: get_weather("Chennai")
   The function returns: "32 degrees, sunny"
        |
        v
Step 6: Result goes BACK to the LLM
   Gemini sees the tool result: "32 degrees, sunny"
   Gemini DECIDES: "I now have enough info to answer the user."
   Gemini generates: "The weather in Chennai is 32 degrees and sunny!"
        |
        v
Step 7: RESPONSE goes back to YOU
   The Runner sends the final answer to you.
   You see: "The weather in Chennai is 32 degrees and sunny!"
```

### The Key Insight: It's a LOOP

Notice that Steps 4-6 can repeat. If the LLM decides it needs ANOTHER tool call (maybe it wants to search for a restaurant too), it goes back through the loop:

```
         +------------------------------------+
         |                                    |
         v                                    |
   LLM thinks --> Calls a tool --> Gets result --> LLM thinks again
                                                     |
                                              Need more info? --YES--> (loop back)
                                                     |
                                                    NO
                                                     |
                                                     v
                                              Give final answer
```

This is the **agent loop** we learned in Lesson 1, and ADK handles it ALL automatically.

---

## 5.6 — The ADK Architecture (Complete Picture)

Here's a complete picture of all the parts in ADK and how they connect:

```
+-----------------------------------------------------------------------+
|                          GOOGLE ADK                                    |
|                                                                        |
|  +-------------------+         +-----------------------------------+  |
|  |     RUNNER         |         |             AGENT                 |  |
|  |                     |         |                                   |  |
|  |  - Manages sessions |  -----> |  - Name: "weather_agent"         |  |
|  |  - Runs the loop    |         |  - Model: "gemini-2.0-flash"     |  |
|  |  - Handles input/   |         |  - Instructions: "You are a      |  |
|  |    output           |         |    helpful weather assistant"     |  |
|  +-------------------+         |  - Tools: [get_weather, ...]      |  |
|                                  +----------------+------------------+  |
|                                                   |                    |
|  +-------------------+                           |                    |
|  |     SESSION        |                           v                    |
|  |                     |         +-----------------------------------+  |
|  |  - User ID          |         |          LLM (Gemini)             |  |
|  |  - Conversation     |         |                                   |  |
|  |    history          |         |  Thinks, reasons, decides         |  |
|  |  - State (memory)   |         |  which tools to call              |  |
|  +-------------------+         +-----------------------------------+  |
|                                                   |                    |
|                                                   v                    |
|                                  +-----------------------------------+  |
|                                  |           TOOLS                    |  |
|                                  |                                   |  |
|                                  |  - Your functions (get_weather)   |  |
|                                  |  - Built-in (google_search)       |  |
|                                  |  - Code execution                 |  |
|                                  +-----------------------------------+  |
|                                                                        |
+-----------------------------------------------------------------------+
```

### Let's understand each component:

### 1. Runner
- **What it is**: The "orchestrator" — it runs the whole show
- **Analogy**: Think of the Runner as the STAGE MANAGER at a theater. They don't act, but they make sure everything happens at the right time.
- **What it does**: Takes user input, creates/manages sessions, calls the agent, and returns the final response

### 2. Agent
- **What it is**: The "character" — it has a name, personality, and abilities
- **Analogy**: The ACTOR on stage. They have a role (instructions/prompt), skills (tools), and a brain (LLM) to improvise.
- **What it does**: Holds the configuration — which LLM to use, what prompt to follow, what tools are available

### 3. LLM (Large Language Model)
- **What it is**: The "brain" — in ADK, this is usually Google Gemini
- **Analogy**: The actor's INTELLIGENCE. It understands the script, reads the audience, and improvises when needed.
- **What it does**: Understands the user's message, reasons about what to do, decides which tools to call, and generates responses
- **ADK supports**: Gemini (default), but you can also use other models

### 4. Tools
- **What it is**: The "hands" — functions the agent can call
- **Analogy**: PROPS on stage. The actor uses them to interact with the world (a phone, a map, a computer).
- **What it does**: Performs real actions — searches the web, gets data, sends emails, runs code

### 5. Session
- **What it is**: The "conversation record" — one chat thread between user and agent
- **Analogy**: A NOTEBOOK where the conversation is written down so both sides remember what was said.
- **What it does**: Stores the conversation history and any state (data the agent needs to remember)

### 6. State
- **What it is**: Key-value data stored within a session
- **Analogy**: STICKY NOTES on the notebook — quick facts the agent should remember ("User's name is Raj", "Preferred language is Tamil")
- **What it does**: Lets the agent remember things between messages without re-asking the user

---

## 5.7 — ADK vs Raw Google Gemini API

You might ask:

> "Google already has the Gemini API. I can just call it directly. Why do I need ADK?"

Great question. Let's compare:

### Using the Gemini API directly (the hard way):

```python
# Without ADK — you do EVERYTHING manually

import google.generativeai as genai

# Step 1: Set up the model
genai.configure(api_key="your-key")
model = genai.GenerativeModel("gemini-2.0-flash")

# Step 2: Define your tools as dictionaries (complicated format!)
tools = [{
    "function_declarations": [{
        "name": "get_weather",
        "description": "Gets weather for a city",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "City name"}
            },
            "required": ["city"]
        }
    }]
}]

# Step 3: Start a chat
chat = model.start_chat()

# Step 4: Send message
response = chat.send_message("What's the weather in Chennai?")

# Step 5: Check if the model wants to call a tool
# YOU have to manually check for tool calls
for part in response.candidates[0].content.parts:
    if part.function_call:
        # Step 6: YOU manually call the function
        name = part.function_call.name
        args = part.function_call.args
        if name == "get_weather":
            result = get_weather(args["city"])

        # Step 7: YOU send the result back to the model
        response = chat.send_message(
            {"function_response": {"name": name, "response": {"result": result}}}
        )

# Step 8: Get the final answer
print(response.text)

# And you STILL haven't handled:
# - What if the model wants to call MULTIPLE tools?
# - What if it needs to loop (call tools multiple times)?
# - Memory across conversations?
# - Error handling?
# - Multiple agents?
# - Deployment?
```

That's a LOT of manual work, and it doesn't even handle loops, errors, or memory!

### Using ADK (the easy way):

```python
# With ADK — clean, simple, and powerful

from google.adk.agents import Agent

def get_weather(city: str) -> str:
    """Gets weather for a city."""
    return f"32 degrees and sunny in {city}"

# That's it! Create the agent in 5 lines:
agent = Agent(
    name="weather_agent",
    model="gemini-2.0-flash",
    instruction="You are a helpful weather assistant.",
    tools=[get_weather],
)

# ADK handles EVERYTHING else:
# - The agent loop (think -> call tool -> observe -> repeat)
# - Parsing tool calls from the LLM
# - Calling your functions automatically
# - Sending results back to the LLM
# - Managing conversation history
# - Error handling
# - And much more!
```

### Side-by-Side Comparison

| Feature                         | Gemini API (Raw)        | Google ADK               |
|---------------------------------|-------------------------|--------------------------|
| Lines of code for basic agent   | 50-100+                 | 10-15                    |
| Agent loop                      | You build it yourself   | Built-in                 |
| Tool calling                    | Manual parsing & calling| Automatic                |
| Memory/sessions                 | You build it yourself   | Built-in                 |
| Multi-agent support             | You build it yourself   | Built-in                 |
| Web UI for testing              | You build it yourself   | Built-in (one command)   |
| Error handling                  | You handle everything   | Built-in with retries    |
| Deployment to cloud             | You set up everything   | Built-in helpers         |
| Learning curve                  | Steep                   | Gentle                   |

### The Analogy

- **Gemini API** = You get a car ENGINE. You still need to build the car body, wheels, steering, seats, dashboard, etc.
- **ADK** = You get a COMPLETE CAR. Just get in and drive.

Both use the same engine (Gemini), but ADK wraps it in a ready-to-use vehicle.

---

## 5.8 — What Models Can ADK Use?

ADK is primarily built for Google Gemini, but it's flexible:

| Model                | Support Level  | Notes                                    |
|----------------------|---------------|------------------------------------------|
| **Gemini 2.0 Flash** | Full support  | Fast, cheap, great for most tasks        |
| **Gemini 2.0 Pro**   | Full support  | More powerful, for complex tasks         |
| **Gemini 1.5 Pro**   | Full support  | Previous generation, still capable       |
| **Other models**      | Via LiteLLM   | Can connect to GPT, Claude, etc.         |

For this course, we'll use **Gemini 2.0 Flash** — it's fast, capable, and has a generous free tier.

---

## 5.9 — When to Use ADK

### Use ADK when:

- You want to build agents powered by **Google Gemini**
- You need **built-in tools** like Google Search or code execution
- You want **easy deployment** to Google Cloud
- You're building **multi-agent systems** (agents working together)
- You want a **web UI** for testing without extra work
- You're already in the **Google ecosystem** (Google Cloud, Vertex AI)

### Consider alternatives when:

- You need to use ONLY non-Google models (though ADK can connect to others)
- You want the lightest possible framework with minimal setup
- You need maximum customization of the agent loop internals

---

## 5.10 — Quick Vocabulary Recap

New terms from this lesson:

| Term                    | Simple Meaning                                                     |
|-------------------------|--------------------------------------------------------------------|
| **ADK**                 | Agent Development Kit — Google's framework for building AI agents  |
| **Runner**              | The part of ADK that manages the whole conversation process        |
| **Session**             | One conversation thread between a user and an agent                |
| **State**               | Key-value data stored in a session (like sticky notes for memory)  |
| **Function Tool**       | A Python function that the agent can call                          |
| **Built-in Tool**       | Pre-made tools included with ADK (Google Search, code execution)   |
| **Multi-Agent**         | Multiple agents working together as a team                         |
| **Orchestration**       | Coordinating how multiple agents communicate and share work        |
| **Open-source**         | Software whose code is publicly available and free to use          |

---

## 5.11 — What's Coming Next?

In **Lesson 6**, we will:
- Install Google ADK on your computer
- Get your Google API key
- Set up the project folder structure
- Verify everything works

After that, in Lesson 7, you'll build your FIRST working agent!

---

## 5.12 — Lesson 5 Summary

```
+-----------------------------------------------------+
|              LESSON 5 -- KEY TAKEAWAYS               |
|                                                      |
|  1. Google ADK = Agent Development Kit.              |
|     An open-source framework by Google for           |
|     building AI agents.                              |
|                                                      |
|  2. Key features: built-in agent loop, tools,        |
|     memory, multi-agent support, web UI,             |
|     and easy cloud deployment.                       |
|                                                      |
|  3. How it works:                                    |
|     User -> Runner -> Agent -> LLM (Gemini)          |
|     -> Tools -> back to LLM -> Response              |
|                                                      |
|  4. Main components: Runner, Agent, LLM,             |
|     Tools, Session, and State.                       |
|                                                      |
|  5. ADK vs raw Gemini API:                           |
|     ADK saves you hundreds of lines of code          |
|     by handling the agent loop, tool calling,        |
|     memory, and more -- automatically.               |
|                                                      |
+-----------------------------------------------------+
```

---

> **Type NEXT to continue to Lesson 6: Installing Google ADK and Project Setup**
