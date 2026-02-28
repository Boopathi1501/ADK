# Lesson 11: Installing Agno and Core Concepts

> **Course:** Google ADK & Agno — From Zero to Production
> **Part:** 3 — Agno Framework
> **Difficulty:** Beginner
> **Previous:** [Lesson 10 — What is Agno?](lesson-10-what-is-agno.md)

---

## PART A — INSTALLATION

---

## 11.1 — Prerequisites: What You Need Before Starting

Before installing Agno, make sure you have these two things:

### 1. Python 3.9 or Higher

Agno requires Python 3.9 or newer. To check your version, open your terminal and run:

```bash
python --version
```

You should see something like:

```
Python 3.11.5
```

If the number is 3.9 or higher, you're good! If not, download the latest Python from [python.org](https://www.python.org/downloads/).

### 2. pip (Python Package Manager)

pip is the tool that installs Python packages. It comes with Python automatically. To check:

```bash
pip --version
```

You should see something like:

```
pip 23.2.1 from /usr/lib/python3.11/site-packages/pip (python 3.11)
```

If both are ready, let's install Agno!

---

## 11.2 — Installing Agno (The Base Package)

Open your terminal and run:

```bash
pip install agno
```

**What this does:** This installs the core Agno framework. It gives you the Agent, Tool system, Memory, Storage, and Team features. But it does NOT install any specific model provider (like Google Gemini or OpenAI). You install those separately based on what you want to use.

**Why is it separate?** Because Agno is model-agnostic. It doesn't want to force you to install packages for models you'll never use. If you only use Google Gemini, why install OpenAI packages? This keeps things lightweight.

---

## 11.3 — Installing Model Providers (Choose What You Need)

Now you need to install the provider for the AI model you want to use. Think of it like this: Agno is the car, and the model provider is the engine.

```bash
# For Google Gemini (recommended for this course)
pip install 'agno[google]'

# For OpenAI (GPT-4o, GPT-4o-mini, etc.)
pip install 'agno[openai]'

# For Anthropic Claude
pip install 'agno[anthropic]'

# For Groq (very fast inference, great free tier)
pip install 'agno[groq]'

# For Ollama (run models locally on your computer, completely free)
pip install 'agno[ollama]'
```

**Let's understand each one:**

| Command | What It Installs | When to Use It |
|---------|-----------------|----------------|
| `agno[google]` | Google Gemini support | You want to use Gemini (our primary model in this course) |
| `agno[openai]` | OpenAI GPT support | You want to use GPT-4o or other OpenAI models |
| `agno[anthropic]` | Anthropic Claude support | You want to use Claude models |
| `agno[groq]` | Groq support | You want super-fast inference (Groq runs models very quickly) |
| `agno[ollama]` | Ollama support | You want to run models locally on your own computer (no internet needed, completely free) |

**You can install multiple providers:**

```bash
# Install Agno with Google AND OpenAI support
pip install 'agno[google,openai]'
```

**For this course, we recommend:**

```bash
pip install 'agno[google]'
```

This gives you Google Gemini support, which we'll use in our examples. But remember: the beauty of Agno is that you can switch to any other model later by changing just ONE line of code!

---

## 11.4 — Installing Tools (Optional but Useful)

Agno also has optional tool packages. For example, if you want web search:

```bash
# For DuckDuckGo web search (no API key needed!)
pip install duckduckgo-search

# For Yahoo Finance stock data
pip install yfinance

# For working with PDFs
pip install pypdf
```

We'll install specific tools as we need them in later lessons. For now, let's install the web search tool since we'll use it soon:

```bash
pip install duckduckgo-search
```

---

## 11.5 — Getting API Keys

To use cloud-based AI models, you need an API key. An API key is like a **password** that lets your code talk to the AI service.

### For Google Gemini (Recommended)

1. Go to: **https://aistudio.google.com/apikey**
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the key (it looks like: `AIzaSyD...something...long`)

### For OpenAI (Optional)

1. Go to: **https://platform.openai.com/api-keys**
2. Sign in or create an account
3. Click "Create new secret key"
4. Copy the key (it looks like: `sk-proj-...something...long`)

### For Anthropic Claude (Optional)

1. Go to: **https://console.anthropic.com/settings/keys**
2. Sign in or create an account
3. Click "Create Key"
4. Copy the key

### The Beauty of Agno

Here's the great thing: **you only need ONE API key to get started.** Pick whichever provider you prefer (we recommend Google Gemini for the free tier), and you're ready. If you ever want to try another model, just get that provider's key and change one line of code.

---

## 11.6 — Setting Up Environment Variables

Now you need to tell your code WHERE to find the API key. There are two common ways:

### Method 1: Using a .env File (Recommended)

Create a file called `.env` in your project folder:

```
# .env file
GOOGLE_API_KEY=your-google-api-key-here
```

Then install the python-dotenv package:

```bash
pip install python-dotenv
```

And load it in your Python code:

```python
from dotenv import load_dotenv
load_dotenv()  # This reads the .env file and loads the keys
```

**Why use .env files?** Because you NEVER want to put API keys directly in your code. If you share your code on GitHub, everyone will see your key! The .env file stays on your computer and should be added to `.gitignore`.

### Method 2: Using Export in Terminal

```bash
# On Mac/Linux:
export GOOGLE_API_KEY="your-google-api-key-here"

# On Windows (Command Prompt):
set GOOGLE_API_KEY=your-google-api-key-here

# On Windows (PowerShell):
$env:GOOGLE_API_KEY="your-google-api-key-here"
```

**Note:** This method only lasts for the current terminal session. When you close the terminal, the key is gone. The .env method is more permanent and reliable.

### For Other Providers:

```
# .env file with multiple providers
GOOGLE_API_KEY=your-google-key
OPENAI_API_KEY=your-openai-key
ANTHROPIC_API_KEY=your-anthropic-key
GROQ_API_KEY=your-groq-key
```

---

## 11.7 — Verifying the Installation

Let's make sure everything is installed correctly. Run this in your terminal:

```bash
python -c "import agno; print('Agno installed successfully!')"
```

You should see:

```
Agno installed successfully!
```

If you installed the Google provider, also test:

```bash
python -c "from agno.models.google import Gemini; print('Google Gemini provider ready!')"
```

You should see:

```
Google Gemini provider ready!
```

If you see any errors, the most common fixes are:
- Make sure you used `pip install 'agno[google]'` (with the quotes and brackets)
- Make sure your Python version is 3.9 or higher
- Try `pip install --upgrade agno` to get the latest version

---

## PART B — CORE CONCEPTS

---

## 11.8 — The 8 Core Concepts of Agno

Agno has 8 main building blocks. Before we write any code, let's understand each one. We'll use a **restaurant kitchen** as our analogy to make it easy to remember.

```
+-------------------------------------------------------+
|                THE AGNO KITCHEN                        |
|                                                        |
|  +--------+   The Chef. Takes orders, decides          |
|  | Agent  |   what to cook, uses tools, serves food.   |
|  +--------+                                            |
|                                                        |
|  +--------+   The Chef's brain and training.           |
|  | Model  |   A culinary school graduate who           |
|  +--------+   knows how to cook.                       |
|                                                        |
|  +--------+   Kitchen utensils. Knives, pans,          |
|  | Tool   |   ovens -- things the chef USES            |
|  +--------+   to actually make the food.               |
|                                                        |
|  +-----------+  Recipe books. The chef looks up         |
|  | Knowledge |  recipes when they don't know            |
|  +-----------+  something by heart.                     |
|                                                        |
|  +---------+  The chef's diary. Writes down             |
|  | Storage |  what happened today so they               |
|  +---------+  remember it tomorrow.                     |
|                                                        |
|  +--------+   The chef remembering that you             |
|  | Memory |   are allergic to peanuts (from             |
|  +--------+   earlier in the conversation).             |
|                                                        |
|  +--------+   Multiple chefs working together.          |
|  | Team   |   One preps, one cooks, one plates.         |
|  +--------+                                            |
|                                                        |
|  +----------+  A recipe -- a step-by-step               |
|  | Workflow |  sequence that defines exactly             |
|  +----------+  what happens and in what order.           |
|                                                        |
+-------------------------------------------------------+
```

Now let's dig into each one in detail.

---

## 11.9 — Concept 1: Agent (The Chef)

The **Agent** is the central piece of Agno. It's the main "brain" that:
- Takes your input (your question or task)
- Decides what to do (think, use a tool, or respond)
- Coordinates everything (model, tools, memory, knowledge)
- Returns the final response

**Kitchen Analogy:** The Agent is like the **head chef** in a restaurant. You tell the chef "I want pasta," and the chef decides which recipe to use, which utensils to grab, and how to plate the dish. The chef MANAGES the entire process.

```python
from agno.agent import Agent

agent = Agent(
    description="You are a helpful assistant.",  # Who the agent is
    instructions=["Be concise.", "Be friendly."],  # Rules to follow
)
```

**Key point:** The Agent doesn't do the "thinking" itself — it uses a Model for that. The Agent is the organizer, the coordinator, the project manager.

---

## 11.10 — Concept 2: Model (The Chef's Brain)

The **Model** is the AI brain that powers the agent. It's the part that actually understands language, reasons, and generates responses.

**Kitchen Analogy:** The Model is like the chef's **training and experience**. A chef trained at a French culinary school (GPT-4o) might be different from one trained at an Italian school (Gemini), but both can cook great food. The kitchen (Agno) works with any chef.

```python
from agno.models.google import Gemini
from agno.models.openai import OpenAIChat
from agno.models.anthropic import Claude

# Use Google Gemini
model = Gemini(id="gemini-2.0-flash")

# OR use OpenAI GPT
model = OpenAIChat(id="gpt-4o")

# OR use Anthropic Claude
model = Claude(id="claude-sonnet-4-20250514")
```

**Key point:** Switching models is as easy as changing ONE line. Your agent code stays the same. This is the power of being "model-agnostic."

---

## 11.11 — Concept 3: Tool (Kitchen Utensils)

A **Tool** is something the agent can USE to interact with the real world. Without tools, the agent can only talk — it can't DO anything.

**Kitchen Analogy:** Tools are like **kitchen utensils**. A chef without a knife, pan, or oven can't cook anything. But give them the right tools, and they can make anything.

In Agno, tools can be:
1. **Built-in tools** (come with Agno): DuckDuckGoTools, PythonTools, FileTools
2. **Custom tools** (you create them): Any Python function with a docstring

```python
from agno.tools.duckduckgo import DuckDuckGoTools

# Built-in tool: web search
agent = Agent(tools=[DuckDuckGoTools()])

# Custom tool: just a regular Python function!
def get_weather(city: str) -> str:
    """Gets the current weather for a city."""
    return f"The weather in {city} is 32 degrees and sunny."

agent = Agent(tools=[get_weather])
```

**Key point:** The agent DECIDES when and which tool to use. You just give it the tools — the AI figures out when to use them.

---

## 11.12 — Concept 4: Knowledge (Recipe Books)

**Knowledge** is external data that the agent can search through to find relevant information. This is the foundation of **RAG (Retrieval-Augmented Generation)**.

**Kitchen Analogy:** Knowledge is like a **shelf of recipe books**. When a customer asks for a dish the chef hasn't memorized, the chef pulls out a recipe book, looks it up, and follows the recipe. The chef doesn't need to memorize every recipe in the world — they just need access to the right books.

```python
from agno.knowledge.pdf import PDFKnowledgeBase
from agno.vectordb.pgvector import PgVector

# Give the agent access to your company's documents
knowledge = PDFKnowledgeBase(
    path="docs/company-policies/",
    vector_db=PgVector(table_name="policies"),
)

agent = Agent(knowledge=knowledge)
```

**Why this matters:** AI models have a knowledge cutoff — they don't know about YOUR company, YOUR documents, or YOUR data. Knowledge bases let you give the agent access to YOUR specific information.

---

## 11.13 — Concept 5: Storage (The Chef's Diary)

**Storage** is persistent memory — it saves data to a database so the agent remembers things even after you restart the program.

**Kitchen Analogy:** Storage is like the chef's **diary**. At the end of each day, the chef writes down: "Table 5 had a birthday celebration, they liked the chocolate cake." Next time that customer comes, the chef can check the diary and suggest the chocolate cake again.

```python
from agno.storage.sqlite import SqliteStorage

agent = Agent(
    storage=SqliteStorage(
        table_name="agent_sessions",
        db_file="agent_data.db",
    ),
)
```

**Key point:** Without Storage, the agent forgets everything when you restart the program. With Storage, conversations and state are saved to a database file.

---

## 11.14 — Concept 6: Memory (Remembering Allergies)

**Memory** handles the agent's ability to maintain context within a conversation. It keeps track of what was said earlier so the agent doesn't ask the same question twice.

**Kitchen Analogy:** Memory is like the chef **remembering that you said you're allergic to peanuts** at the start of the meal. Without memory, the chef might serve you a peanut dessert — disaster! With memory, every dish is peanut-free.

```python
agent = Agent(
    add_history_to_messages=True,  # Remember conversation history
)
```

**How Memory is different from Storage:**

```
+---------------------------------------------------+
|                                                    |
|  Memory = SHORT-TERM (during a conversation)       |
|           "You told me your name 2 messages ago"   |
|                                                    |
|  Storage = LONG-TERM (across conversations)        |
|            "You visited last week and liked pasta"  |
|                                                    |
+---------------------------------------------------+
```

---

## 11.15 — Concept 7: Team (Multiple Chefs)

A **Team** is a group of agents working together, each with a specific role. One agent handles research, another handles writing, another handles review.

**Kitchen Analogy:** A Team is like having **multiple chefs in a kitchen**. One chef handles appetizers, another handles main courses, another handles desserts. They each specialize, and the head chef coordinates them.

```python
from agno.agent import Agent
from agno.team import Team

researcher = Agent(name="Researcher", role="Find information")
writer = Agent(name="Writer", role="Write content")
editor = Agent(name="Editor", role="Review and improve")

team = Team(
    agents=[researcher, writer, editor],
    mode="coordinate",
)
```

**Key point:** Multi-agent teams can solve problems that are too complex for a single agent. Just like how a restaurant needs multiple specialists to handle a busy dinner service.

---

## 11.16 — Concept 8: Workflow (A Recipe)

A **Workflow** is a defined sequence of steps that agents follow. Unlike a Team (which is more flexible), a Workflow is a strict, step-by-step process.

**Kitchen Analogy:** A Workflow is like a **recipe**. It says: "First, chop the onions. Then, heat the oil. Then, fry the onions. Then, add the spices." Each step happens in order, and the next step depends on the previous one.

```python
# Pseudocode to illustrate the concept:
# Step 1: Research agent gathers data
# Step 2: Analysis agent processes data
# Step 3: Report agent creates the final report
```

**When to use Teams vs Workflows:**

| Use a Team When... | Use a Workflow When... |
|--------------------|----------------------|
| Agents need to collaborate flexibly | Steps must happen in a strict order |
| The order of work might change | Each step depends on the previous one |
| Agents decide among themselves who does what | You want precise control over the process |

---

## 11.17 — The Complete Picture

Here's how all 8 concepts fit together:

```
                    +-------------------+
                    |     WORKFLOW      |
                    | (defines the      |
                    |  step-by-step     |
                    |  process)         |
                    +--------+----------+
                             |
                             v
                    +-------------------+
                    |      TEAM         |
                    | (multiple agents  |
                    |  working together)|
                    +--------+----------+
                             |
                             v
+----------+        +-------------------+        +----------+
| Knowledge|------->|      AGENT       |<-------| Storage  |
| (recipe  |        | (the chef)       |        | (diary)  |
|  books)  |        +--------+----------+        +----------+
+----------+                 |
                             |
                    +--------+----------+
                    |      MODEL       |
                    | (the chef's      |
                    |  brain)          |
                    +--------+----------+
                             |
                    +--------+----------+
                    |      TOOLS       |
                    | (utensils)       |
                    +--------+----------+
                             |
                    +--------+----------+
                    |     MEMORY       |
                    | (remembering     |
                    |  allergies)      |
                    +-------------------+
```

---

## 11.18 — Quick Reference Card

Save this table! You'll need it throughout the course.

| Concept | What It Is | Analogy | One-Line Summary |
|---------|-----------|---------|-----------------|
| **Agent** | Central orchestrator | Chef | Takes input, uses tools, returns output |
| **Model** | AI brain (LLM) | Chef's training | Understands language and reasons |
| **Tool** | Action the agent can take | Kitchen utensils | Search, calculate, call APIs |
| **Knowledge** | External data to search | Recipe books | PDFs, docs, databases for RAG |
| **Storage** | Persistent database | Chef's diary | Saves conversations across sessions |
| **Memory** | Conversation context | Remembering allergies | Tracks what was said earlier |
| **Team** | Multiple agents together | Multiple chefs | Agents with different roles collaborate |
| **Workflow** | Step-by-step process | A recipe | Defined sequence of agent actions |

---

## 11.19 — Lesson 11 Summary

```
+-----------------------------------------------------+
|            LESSON 11 -- KEY TAKEAWAYS                |
|                                                      |
|  INSTALLATION:                                       |
|  1. Install base: pip install agno                   |
|  2. Install provider: pip install 'agno[google]'     |
|  3. Get API key from aistudio.google.com/apikey      |
|  4. Store key in .env file (NEVER in code)           |
|  5. Verify: python -c "import agno"                  |
|                                                      |
|  CORE CONCEPTS:                                      |
|  1. Agent = The Chef (orchestrator)                  |
|  2. Model = Chef's Brain (any LLM)                   |
|  3. Tool = Kitchen Utensils (actions)                |
|  4. Knowledge = Recipe Books (RAG data)              |
|  5. Storage = Chef's Diary (persistent memory)       |
|  6. Memory = Remembering Allergies (context)         |
|  7. Team = Multiple Chefs (collaboration)            |
|  8. Workflow = A Recipe (step-by-step process)        |
|                                                      |
+-----------------------------------------------------+
```

---

> **Type NEXT to continue to Lesson 12: Your First Agno Agent**
