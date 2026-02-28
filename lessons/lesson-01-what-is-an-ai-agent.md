# Lesson 1: What is an AI Agent?

> **Course:** Google ADK & Agno — From Zero to Production
> **Part:** 1 — Foundations
> **Difficulty:** Beginner (No prior knowledge needed)

---

## 1.1 — Let's Start With a Real-Life Example

Imagine you walk into a **travel agency**.

You tell the person at the desk:

> "I want to go to Goa next weekend. Find me the cheapest flight, book a hotel near the beach, and plan a 2-day itinerary."

What does the travel agent do?

1. **Understands** your request (Goa, cheap flight, beach hotel, 2 days)
2. **Thinks** about what steps to take
3. **Uses tools** — opens a flight booking website, checks hotel apps, reads travel blogs
4. **Makes decisions** — "This flight is cheapest", "This hotel has the best reviews"
5. **Takes action** — books the flight, reserves the hotel
6. **Gives you the result** — "Here's your complete plan!"

**This is EXACTLY what an AI Agent does — but with code instead of a human.**

---

## 1.2 — So What is an AI Agent? (Simple Definition)

> **An AI Agent is a program that can THINK, DECIDE, and ACT on its own to complete a task.**

Let's break that down:

| Word       | What it means                                                              |
|------------|---------------------------------------------------------------------------|
| **Think**  | It uses an AI model (like Gemini or GPT) to understand what you want      |
| **Decide** | It figures out WHAT steps to take and in WHAT order                        |
| **Act**    | It actually DOES things — calls APIs, searches the web, writes files, etc.|

### The Key Difference

- A **normal program** does exactly what you tell it, step by step. It follows a script.
- An **AI agent** figures out the steps BY ITSELF. You just tell it the goal.

---

## 1.3 — An Even Simpler Analogy

Think of these three things:

### A Calculator (Normal Program)
- You press `5 + 3`, it gives `8`
- It does ONE specific thing you told it to do
- No thinking. No decisions. Just follows instructions.

### A Chatbot (AI Model like ChatGPT/Gemini)
- You ask "What's the weather in Chennai?"
- It TRIES to answer from its memory (training data)
- But it **cannot actually check** the real weather right now
- It can only TALK. It cannot DO things.

### An AI Agent (The Smart One)
- You ask "What's the weather in Chennai?"
- It THINKS: "I need to check the real weather. Let me use a weather tool."
- It ACTS: Calls a weather API (a service that gives real-time weather data)
- It RESPONDS: "It's 32 degrees C and sunny in Chennai right now."
- It actually **went and got real information** — it didn't just guess!

---

## 1.4 — The 4 Core Parts of an AI Agent

Every AI agent has these 4 parts. Think of them as body parts:

```
+---------------------------------------------------+
|                   AI AGENT                         |
|                                                    |
|  +-----------+    This is the "brain".             |
|  |   BRAIN   |    An AI model like Google          |
|  |  (Model)  |    Gemini or OpenAI GPT.            |
|  +-----------+    It understands language           |
|                   and can reason/think.             |
|                                                    |
|  +-----------+    These are "instructions".        |
|  |  PROMPTS  |    You tell the agent WHO it is     |
|  |           |    and HOW it should behave.         |
|  +-----------+    Example: "You are a helpful       |
|                   travel assistant."                |
|                                                    |
|  +-----------+    These are the "hands".           |
|  |   TOOLS   |    Things the agent can USE          |
|  |           |    to interact with the world.       |
|  +-----------+    Example: Search Google,           |
|                   send email, read a file.          |
|                                                    |
|  +-----------+    This is the "memory".            |
|  |  MEMORY   |    The agent remembers what          |
|  |           |    happened before in the            |
|  +-----------+    conversation or past tasks.       |
|                                                    |
+---------------------------------------------------+
```

### Let's understand each one:

### 1. Brain (The AI Model)
- This is the core intelligence
- Examples: Google Gemini, OpenAI GPT-4, Claude
- It understands human language
- It can reason, plan, and generate responses
- **Without the brain, the agent is just a dumb script**

### 2. Prompts (The Instructions)
- These tell the agent WHO it is and WHAT to do
- Think of it like a job description for the agent
- Example prompt: *"You are a customer support agent for a shoe store. Be polite. Help customers track their orders."*
- **Without prompts, the agent doesn't know its role**

### 3. Tools (The Hands)
- These let the agent interact with the real world
- A tool is just a function (piece of code) the agent can call
- Examples:
  - `search_google(query)` — searches the internet
  - `send_email(to, subject, body)` — sends an email
  - `get_weather(city)` — gets current weather
  - `read_database(query)` — reads data from a database
- **Without tools, the agent can only talk — it can't DO anything**

### 4. Memory (The Notebook)
- Helps the agent remember things
- Two types:
  - **Short-term memory**: Remembers the current conversation (what you said 2 minutes ago)
  - **Long-term memory**: Remembers things from past conversations (what you said last week)
- **Without memory, the agent forgets everything after each message**

---

## 1.5 — How Does an AI Agent Work? (Step by Step)

Let's say you have a "Research Agent" and you ask it:

> "Find me the latest news about electric cars in India and summarize it."

Here's what happens inside:

```
Step 1: RECEIVE
   +-- Agent receives your message: "Find me the latest news about..."

Step 2: THINK (Brain/Model)
   +-- Agent thinks: "I need to search for news about electric cars in India.
       Then I need to read the articles. Then I need to summarize them."

Step 3: PLAN
   +-- Agent creates a plan:
       1. Use the "search_news" tool
       2. Read the top 3 results
       3. Summarize them

Step 4: ACT (Use Tools)
   +-- Agent calls: search_news("electric cars India 2026")
   +-- Gets back 3 news articles

Step 5: THINK AGAIN
   +-- Agent reads the articles and thinks:
       "Let me now summarize the key points."

Step 6: RESPOND
   +-- Agent gives you a clean summary:
       "Here are the top 3 updates on EVs in India:
        1. Tata launches new EV at 10 lakh...
        2. Government increases EV subsidies...
        3. Charging stations double in 2026..."
```

**Notice something important?** The agent went through a **LOOP** of:
> Think -> Act -> Observe -> Think Again -> Act Again -> ... -> Final Answer

This loop is called the **"Agent Loop"** or **"ReAct Loop"** (Reason + Act).

This is the **most important concept** in AI agents.

---

## 1.6 — The Agent Loop (The Heart of Every Agent)

```
         +----------+
         |  START   |
         |  (User   |
         |  Input)  |
         +----+-----+
              |
              v
         +----------+
    +--->|  THINK   | <-- The AI model reasons about what to do
    |    +----+-----+
    |         |
    |         v
    |    +----------+
    |    |  DECIDE  | <-- Should I use a tool? Or give the final answer?
    |    +----+-----+
    |         |
    |    +----+----+
    |    |         |
    |    v         v
    |  +-----+  +--------+
    |  | ACT |  | ANSWER | --> Done! Return result to user.
    |  |(Tool)|  +--------+
    |  +--+--+
    |     |
    |     v
    |  +----------+
    |  | OBSERVE  | <-- Look at the tool's result
    |  +----+-----+
    |       |
    +-------+  (Go back to THINK with new information)
```

### Why is this a loop?

Because sometimes one tool call isn't enough.

**Example:**
1. You ask: "Book me a flight to Goa under 5000 rupees"
2. Agent searches flights -> finds one for 4500 rupees
3. Agent tries to book -> **ERROR: Seat unavailable!**
4. Agent THINKS again: "Let me find another flight"
5. Agent searches again -> finds one for 4800 rupees
6. Agent books it -> **SUCCESS!**
7. Agent responds: "Booked! Flight at 4800 rupees, departing 6 AM."

The agent **adapted** when something went wrong. A normal program would just crash.

---

## 1.7 — Why Should You Care About AI Agents?

Here's why agents are a BIG deal:

| Before Agents (Old Way)             | With Agents (New Way)                      |
|-------------------------------------|--------------------------------------------|
| You write step-by-step code         | Agent figures out the steps itself          |
| Program crashes if something changes| Agent adapts and tries another way          |
| One program does ONE thing           | One agent can do MANY things               |
| User must know exactly what to type | User just says what they want in English    |
| Hard to connect multiple services   | Agent connects tools automatically          |

### Real-World Examples of AI Agents Today:

1. **Customer Support**: Agent reads customer message -> checks order database -> finds the issue -> replies with solution
2. **Code Assistant**: Agent reads your code -> finds bugs -> suggests fixes -> even applies them
3. **Research Assistant**: Agent takes a topic -> searches papers -> reads them -> writes a summary
4. **Personal Assistant**: Agent reads your emails -> identifies important ones -> drafts replies -> schedules meetings
5. **Data Analyst**: Agent gets a question -> writes SQL query -> runs it -> creates charts -> explains results

---

## 1.8 — Quick Vocabulary List

Here are terms you'll see again and again. Save this table!

| Term              | Simple Meaning                                                        |
|-------------------|----------------------------------------------------------------------|
| **Agent**         | A program that can think, decide, and act on its own                 |
| **LLM**           | Large Language Model — the AI brain (Gemini, GPT, Claude)            |
| **Tool**          | A function the agent can call (search, email, database, etc.)        |
| **Prompt**        | Instructions you give to the agent (its "job description")           |
| **Memory**        | How the agent remembers past conversations                           |
| **Agent Loop**    | The think -> act -> observe cycle the agent goes through             |
| **ReAct**         | Short for "Reason + Act" — a pattern agents follow                   |
| **API**           | Application Programming Interface — a way for programs to talk to each other |
| **Framework**     | A toolkit/library that makes building agents easier                  |
| **Orchestration** | Managing how multiple agents work together                           |

---

## 1.9 — What's Coming Next?

In **Lesson 2**, we will learn:
- What problems do AI agents solve?
- When should you use an agent vs. a normal script?
- Real examples of problems that NEED agents

---

## 1.10 — Lesson 1 Summary

```
+-----------------------------------------------------+
|              LESSON 1 — KEY TAKEAWAYS               |
|                                                     |
|  1. An AI Agent = Program that can THINK,           |
|     DECIDE, and ACT on its own.                     |
|                                                     |
|  2. Four parts: Brain (LLM) + Prompts +             |
|     Tools + Memory                                  |
|                                                     |
|  3. Agents work in a LOOP:                          |
|     Think -> Act -> Observe -> Repeat               |
|                                                     |
|  4. Unlike normal programs, agents can ADAPT        |
|     when things go wrong.                           |
|                                                     |
|  5. Agents are used everywhere: support,            |
|     research, coding, business automation.          |
|                                                     |
+-----------------------------------------------------+
```

---

> **Type NEXT to continue to Lesson 2: What Problems Do Agents Solve?**
