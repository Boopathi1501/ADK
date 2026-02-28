# Lesson 7: Your First Google ADK Agent

> **Course:** Google ADK & Agno — From Zero to Production
> **Part:** 2 — Building with Google ADK
> **Difficulty:** Beginner
> **Previous:** Lesson 6

---

## 7.1 — What Are We Building?

In this lesson, you will build your very first AI agent using Google ADK.

It's a **greeting agent** — a simple, friendly assistant that can:
- Say hello to you
- Answer basic questions
- Have a conversation

Think of it like building your first "Hello World" program, but instead of printing text, you're creating an AI that can actually TALK to you.

> **Why start simple?** Because every complex agent starts as a simple one. You learn the basics first, then add more features. It's like learning to cook — you start with boiling an egg, not a 5-course meal.

By the end of this lesson, you will have a **working AI agent** running on your computer. Let's go!

---

## 7.2 — Project Setup (Folder Structure)

Every ADK agent needs a specific folder structure. ADK looks for this structure when you run your agent, so it's important to get it right.

Here's what we need to create:

```
first_agent/              <-- Your project folder (can be named anything)
  greeting_agent/         <-- Your agent's package (this name matters!)
    __init__.py           <-- Tells Python this folder is a package
    agent.py              <-- Your agent's code lives here
    .env                  <-- Your secret API key goes here
```

### Why this structure?

```
+-------------------------------------------------------+
|  first_agent/          (Project folder)               |
|                                                        |
|    +------------------------------------------------+ |
|    | greeting_agent/   (Agent package)               | |
|    |                                                  | |
|    |   __init__.py  -- "Hey Python, I'm a package!"  | |
|    |                                                  | |
|    |   agent.py     -- The actual agent code          | |
|    |                                                  | |
|    |   .env         -- Secret keys (never share!)     | |
|    +------------------------------------------------+ |
+-------------------------------------------------------+
```

- **`first_agent/`** — This is your project's root folder. You'll run commands from HERE.
- **`greeting_agent/`** — This is a Python "package" (a folder with code in it). ADK will look for an agent INSIDE this folder. The name of this folder becomes the name ADK uses to find your agent.
- **`__init__.py`** — This tiny file tells Python "this folder contains code". Without it, Python won't recognize the folder as a package.
- **`agent.py`** — This is where your agent's brain lives — the actual code.
- **`.env`** — This file holds your secret API key. We keep it separate so we never accidentally share our key.

### Let's create it!

Open your terminal and run:

```bash
# Create the project folder
mkdir first_agent

# Go into it
cd first_agent

# Create the agent package folder
mkdir greeting_agent

# Create the files (empty for now, we'll fill them in next steps)
# On Windows:
type nul > greeting_agent/__init__.py
type nul > greeting_agent/agent.py
type nul > greeting_agent/.env

# On Mac/Linux:
touch greeting_agent/__init__.py
touch greeting_agent/agent.py
touch greeting_agent/.env
```

---

## 7.3 — Writing agent.py (Step by Step)

Now let's write the actual agent code. Open `greeting_agent/agent.py` in your code editor.

Here's the complete code:

```python
from google.adk.agents import Agent

root_agent = Agent(
    name="greeting_agent",
    model="gemini-2.0-flash",
    description="A friendly greeting agent",
    instruction="You are a friendly assistant. Greet users warmly and help them with simple questions.",
)
```

That's it. Seriously. **Five lines of actual code** and you have a working AI agent.

But let's understand EVERY single line, because each one is important.

---

## 7.4 — Line-by-Line Explanation

### Line 1: The Import

```python
from google.adk.agents import Agent
```

**What this does:** It brings the `Agent` class from the Google ADK library into your code.

**Real-life analogy:** Think of this like ordering a toolkit from a store. You're saying: "Go to the google.adk.agents shelf and bring me the `Agent` blueprint."

- `google.adk` — This is the Google ADK library (you installed it earlier with `pip install google-adk`)
- `.agents` — This is the specific module inside ADK that contains agent-related code
- `Agent` — This is the class (blueprint) you'll use to create your agent

> **Why do we import?** Because Python doesn't load everything into memory at once. You only import what you need. It's like only bringing the tools you need for a job, not the entire toolbox.

---

### Line 2-7: Creating the Agent

```python
root_agent = Agent(
    name="greeting_agent",
    model="gemini-2.0-flash",
    description="A friendly greeting agent",
    instruction="You are a friendly assistant. Greet users warmly and help them with simple questions.",
)
```

This creates an actual agent object. Let's break down each parameter:

---

### The variable name: `root_agent`

```python
root_agent = Agent(...)
```

**What this is:** The variable name MUST be `root_agent`. This is not a random choice — ADK specifically looks for a variable called `root_agent` when it runs your agent.

**Real-life analogy:** It's like how a school register has a specific format. The teacher looks for the "Name" column. If you write the name in the "Roll Number" column, the teacher won't find it. ADK looks for `root_agent` — if you name it something else, ADK won't find your agent.

> **Important:** Always name your main agent variable `root_agent`. If you use a different name, ADK will not be able to find and run your agent.

---

### Parameter 1: `name`

```python
name="greeting_agent",
```

**What this is:** A unique identifier for your agent. Think of it as the agent's "username".

**Why it matters:**
- ADK uses this name internally to identify your agent
- When you have multiple agents, each one needs a different name
- It shows up in logs and the web UI

**Rules:**
- Use lowercase letters
- Use underscores instead of spaces (no `greeting agent`, yes `greeting_agent`)
- Make it descriptive — `greeting_agent` is better than `agent1`

---

### Parameter 2: `model`

```python
model="gemini-2.0-flash",
```

**What this is:** Which AI brain your agent should use for thinking.

**Real-life analogy:** If the agent is an employee, the `model` is like choosing WHICH employee to hire. Each model has different strengths:

| Model | Speed | Intelligence | Cost | Best For |
|-------|-------|-------------|------|----------|
| `gemini-2.0-flash` | Very fast | Good | Low | Most tasks, quick responses |
| `gemini-2.5-pro` | Slower | Very high | Higher | Complex reasoning, hard tasks |
| `gemini-2.5-flash` | Fast | High | Medium | Balance of speed and quality |

**Why we chose `gemini-2.0-flash`:** For a simple greeting agent, we don't need the most powerful brain. `gemini-2.0-flash` is fast, cheap, and good enough. It's like hiring an intern for reception work — you don't need a PhD scientist to say hello.

---

### Parameter 3: `description`

```python
description="A friendly greeting agent",
```

**What this is:** A short summary of what this agent does.

**Who reads this?** Not humans (well, humans too) — **other agents and systems** read this description. When you have multiple agents working together, an "orchestrator" agent reads each agent's description to decide which one should handle a task.

**Real-life analogy:** It's like the job title on a name badge. If you have a team of agents, the description helps route the right task to the right agent:
- "A friendly greeting agent" -> gets the "say hello" tasks
- "A math expert agent" -> gets the calculation tasks
- "A database query agent" -> gets the data lookup tasks

**Tip:** Write descriptions that clearly explain the agent's capability. Other agents will use this to decide when to call your agent.

---

### Parameter 4: `instruction`

```python
instruction="You are a friendly assistant. Greet users warmly and help them with simple questions.",
```

**What this is:** The system prompt — the most important part of your agent. This is your agent's "job description" and "personality guide" combined.

**Real-life analogy:** When you hire someone, you give them a job description:
- "You are a receptionist. Be friendly. Help visitors find the right department. If you don't know the answer, ask a manager."

The `instruction` is EXACTLY that — but for an AI agent.

**What the instruction controls:**
- **Personality** — "Be friendly" makes the agent warm and polite
- **Behavior** — "Greet users warmly" tells it what to do
- **Scope** — "Help them with simple questions" tells it what NOT to do (don't try to solve complex math problems)

> **This is the most powerful parameter.** A well-written instruction makes a great agent. A vague instruction makes a confused agent. We'll learn more about writing good instructions in the next lesson.

---

### Visual Summary of the Agent

```
+----------------------------------------------------------+
|                  YOUR AGENT OBJECT                        |
|                                                           |
|   name: "greeting_agent"                                  |
|         ^-- Its ID badge                                  |
|                                                           |
|   model: "gemini-2.0-flash"                               |
|          ^-- Its brain (which AI to use)                   |
|                                                           |
|   description: "A friendly greeting agent"                |
|                ^-- Its job title (for other agents)        |
|                                                           |
|   instruction: "You are a friendly assistant..."          |
|                ^-- Its job description (how to behave)     |
|                                                           |
+----------------------------------------------------------+
```

---

## 7.5 — Writing __init__.py

Open `greeting_agent/__init__.py` and add this one line:

```python
from . import agent
```

### What does this line do?

- `from .` — "From the current folder (greeting_agent/)"
- `import agent` — "Load the agent.py file"

### Why is this needed?

When ADK starts, it looks inside your agent's package folder (`greeting_agent/`). The first file it reads is `__init__.py`. This file says: "Hey, the agent code is in `agent.py` — go load it."

**Real-life analogy:** Imagine `__init__.py` is like the front desk at an office. When a visitor (ADK) walks in, the front desk says: "The person you're looking for is in room `agent.py`. Let me take you there."

Without `__init__.py`, ADK walks in and sees an empty front desk — it doesn't know where to find your agent.

```
ADK starts
    |
    v
Looks for greeting_agent/ folder
    |
    v
Opens __init__.py  <-- "Go load agent.py!"
    |
    v
Loads agent.py
    |
    v
Finds root_agent variable
    |
    v
Agent is ready!
```

---

## 7.6 — Writing the .env File

Open `greeting_agent/.env` and add your API key:

```
GOOGLE_API_KEY=your_actual_api_key_here
```

### What is this?

- `GOOGLE_API_KEY` — This is the name of the environment variable ADK looks for
- The value after `=` is your actual Gemini API key (you got this from Google AI Studio in a previous lesson)

### Why use a .env file?

```
+----------------------------------------------+
|            BAD (Never do this!)               |
|                                               |
|   agent.py:                                   |
|     api_key = "AIzaSy123abc..."               |
|     ^-- Key is IN your code!                  |
|     ^-- If you share code, key gets leaked!   |
+----------------------------------------------+

+----------------------------------------------+
|            GOOD (Always do this!)             |
|                                               |
|   .env:                                       |
|     GOOGLE_API_KEY=AIzaSy123abc...            |
|     ^-- Key is in a SEPARATE file             |
|                                               |
|   agent.py:                                   |
|     (no key here, ADK reads .env auto)        |
|     ^-- Safe to share your code!              |
+----------------------------------------------+
```

**Rules for .env files:**
1. NEVER commit `.env` to Git (add it to `.gitignore`)
2. NEVER share your `.env` file with anyone
3. Each team member creates their OWN `.env` with their OWN key

> **How does ADK know to read the .env file?** ADK automatically looks for a `.env` file in your agent's folder and loads all the keys from it. You don't need to write any code to read it — ADK handles this for you.

---

## 7.7 — Running Your Agent

Now the exciting part — let's run it! Make sure you're in the `first_agent/` folder (the parent folder, not inside `greeting_agent/`).

### Method 1: Web UI (Recommended for Beginners)

```bash
adk web
```

**What happens:**
1. ADK starts a local web server on your computer
2. It finds your `greeting_agent/` package
3. It loads `__init__.py` -> `agent.py` -> `root_agent`
4. It opens a chat interface in your browser (usually at `http://localhost:8000`)

```
Terminal:
  $ adk web
  INFO: Starting ADK Web Server...
  INFO: Found agent: greeting_agent
  INFO: Server running at http://localhost:8000

  (Open this URL in your browser)
```

In the web UI you will see:
- A dropdown to select your agent (choose `greeting_agent`)
- A chat box where you can type messages
- The agent's responses will appear in the chat

**Why use the web UI?** It's visual and easy. You can see the agent's responses, check if tools were called, and debug problems. Perfect for beginners.

---

### Method 2: Terminal (Quick and Simple)

```bash
adk run greeting_agent
```

**What happens:**
1. ADK finds your `greeting_agent/` package
2. It loads the agent (same as above)
3. It starts a text-based chat in your terminal

```
Terminal:
  $ adk run greeting_agent
  Agent: greeting_agent loaded successfully.

  You: Hello there!
  Agent: Hello! Welcome! How can I help you today?

  You: What's your name?
  Agent: I'm your friendly greeting agent! I'm here to help you
         with simple questions and have a nice chat. What would
         you like to know?

  You: exit
  (Agent session ends)
```

**When to use this?** When you want a quick test without opening a browser. Good for fast checks.

---

### What's Happening Behind the Scenes?

When you type a message and press Enter, here's what happens:

```
+------------------+
|  You type:       |
|  "Hello there!"  |
+--------+---------+
         |
         v
+------------------+
|  ADK receives    |
|  your message    |
+--------+---------+
         |
         v
+------------------+
|  ADK sends your  |
|  message + the   |
|  instruction to  |
|  Gemini API      |
+--------+---------+
         |
         v
+-------------------+
|  Gemini thinks:   |
|  "The instruction |
|  says be friendly |
|  and greet users. |
|  Let me say       |
|  hello warmly."   |
+--------+----------+
         |
         v
+-------------------+
|  Gemini sends     |
|  response back    |
|  to ADK           |
+--------+----------+
         |
         v
+-------------------+
|  ADK shows the    |
|  response to you  |
|  in the chat      |
+-------------------+
```

---

## 7.8 — Example Conversation

Here's a real conversation with our greeting agent to show you what to expect:

```
You:    Hi!
Agent:  Hello there! Welcome! It's great to have you here.
        How can I help you today?

You:    What can you do?
Agent:  I'm a friendly assistant! I can:
        - Chat with you and answer simple questions
        - Help you with general knowledge topics
        - Have a friendly conversation

        Just ask me anything, and I'll do my best to help!

You:    What's the capital of France?
Agent:  The capital of France is Paris! It's known for the
        Eiffel Tower, amazing food, and beautiful architecture.
        Would you like to know anything else?

You:    Tell me a joke
Agent:  Sure! Here's one for you:

        Why don't scientists trust atoms?
        Because they make up everything!

        Hope that made you smile! Anything else?
```

**Notice how the agent:**
- Is friendly and warm (because of our instruction)
- Answers simple questions (within its ability)
- Keeps the conversation going (asks follow-up questions)
- Stays within its scope (greeting and simple questions)

---

## 7.9 — Troubleshooting Common Issues

If something goes wrong, check these:

| Problem | Cause | Fix |
|---------|-------|-----|
| `ModuleNotFoundError: google.adk` | ADK not installed | Run `pip install google-adk` |
| `API key not found` | Missing or wrong `.env` file | Check `.env` is in `greeting_agent/` folder and has the right key |
| `Model not found` | Wrong model name | Make sure it's `gemini-2.0-flash` (check spelling) |
| `No agent found` | Wrong folder structure | Make sure `root_agent` variable exists in `agent.py` |
| `adk: command not found` | ADK CLI not installed | Run `pip install google-adk` and restart your terminal |
| Agent gives strange responses | Bad instruction | Rewrite the instruction to be clearer |

---

## 7.10 — Lesson 7 Summary

```
+-----------------------------------------------------+
|              LESSON 7 — KEY TAKEAWAYS               |
|                                                      |
|  1. An ADK agent needs 3 files:                      |
|     __init__.py, agent.py, and .env                  |
|                                                      |
|  2. The Agent class takes 4 key parameters:          |
|     name, model, description, instruction            |
|                                                      |
|  3. The variable MUST be called root_agent            |
|     (ADK looks for this exact name)                  |
|                                                      |
|  4. The instruction is the most important part       |
|     — it controls your agent's behavior              |
|                                                      |
|  5. Use "adk web" for visual UI, or                  |
|     "adk run" for terminal-based chat                |
|                                                      |
|  6. Keep API keys in .env files, NEVER in code       |
|                                                      |
|  7. Start simple! You can always add tools,          |
|     memory, and more features later.                 |
|                                                      |
+-----------------------------------------------------+
```

---

> **Type NEXT to continue to Lesson 8: Google ADK — Tools, Memory, and Prompts**
