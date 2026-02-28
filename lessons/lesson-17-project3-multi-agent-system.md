# Lesson 17: Project 3 — Multi-Agent Content Pipeline (Intermediate)

> **Course:** Google ADK & Agno — From Zero to Production
> **Part:** 4 — Hands-On Projects
> **Difficulty:** Intermediate
> **Previous:** [Lesson 16](lesson-16.md)

---

## 17.1 — What Are We Building?

In this project, we are going to build something really exciting — a **multi-agent system** where THREE agents work together like a team.

Let me explain with a real-life analogy.

### Think of a Magazine

When a magazine publishes an article, one person does NOT do everything. There is a team:

1. The **Editor** (Planner) says: "We need an article about AI in healthcare. Cover these 3 angles."
2. The **Research Assistant** (Researcher) goes out, reads papers, finds data, and brings it all back.
3. The **Writer** takes the research and turns it into a beautiful, polished article.

Each person is an EXPERT at their job. They work together in a PIPELINE — one after another.

**We are going to build this EXACT pipeline, but with AI agents.**

---

## 17.2 — The Three Agents

Let's meet our team:

| Agent | Role | What It Does |
|-------|------|-------------|
| **Planner** | Content Planner | Breaks down the topic into subtopics, creates an outline, lists what research is needed |
| **Researcher** | Research Specialist | Searches the web, gathers data, finds examples and statistics |
| **Writer** | Content Writer | Takes all the research and writes a polished, well-structured article |

### Why THREE agents instead of ONE?

Great question! Here's why:

1. **Specialization** — Each agent has a FOCUSED job. A planner is great at planning. A writer is great at writing. One agent trying to do everything would be mediocre at all of it.
2. **Better results** — When you break a big task into smaller pieces, each piece gets done better.
3. **Reusable** — You can reuse the Researcher agent in OTHER projects too. It's like having building blocks.
4. **Easier to debug** — If the article is poorly structured, you know the Planner needs fixing. If facts are wrong, the Researcher needs fixing. Easy to find the problem.

---

## 17.3 — Architecture (How It Works)

Here is the flow of our system. The user gives a topic, and it flows through all three agents like water through pipes:

```
User: "Write an article about AI in healthcare"
     |
     v
+------------------+
| PLANNER AGENT    |  "I need to cover: 1) Current trends,
|                  |   2) Real-world examples, 3) Statistics,
|                  |   4) Future predictions"
+------------------+
     |
     | (passes the plan)
     v
+------------------+
| RESEARCHER AGENT |  Searches the web, gathers data,
|                  |  finds examples, collects statistics
+------------------+
     |
     | (passes the research)
     v
+------------------+
| WRITER AGENT     |  Takes all research and creates
|                  |  a polished, structured article
+------------------+
     |
     v
Final Article
(with introduction, sections, examples, statistics, conclusion)
```

### Why is this called a "Pipeline"?

Because data flows in ONE direction, from one agent to the next — just like water in a pipe. Each agent adds value before passing it forward.

```
Topic --> [Planner] --> Plan --> [Researcher] --> Research --> [Writer] --> Article
```

This pattern is VERY common in real-world AI systems. Companies like Google, OpenAI, and many startups use multi-agent pipelines for complex tasks.

---

## 17.4 — Version A: Build with Google ADK

Let's build this pipeline using Google's Agent Development Kit (ADK).

### How ADK Handles Multi-Agent Systems

ADK has a powerful feature called **sub-agents**. Here's the idea:

- You create a **root agent** (the boss)
- The root agent has **sub-agents** (the team members)
- Agents can **transfer control** to each other
- When one agent finishes, it can hand off to the next agent

Think of it like a company:

```
+-----------------------------------+
|         ROOT AGENT (Boss)         |
|    "I coordinate everything"      |
|                                   |
|   +----------+  +----------+     |
|   | Planner  |  |Researcher|     |
|   | (sub)    |  | (sub)    |     |
|   +----------+  +----------+     |
|                                   |
|   +----------+                    |
|   |  Writer  |                    |
|   |  (sub)   |                    |
|   +----------+                    |
+-----------------------------------+
```

The root agent is like a project manager. It decides WHICH sub-agent should work next and passes information between them.

### Step 1: Set Up the Project Folder

First, create this folder structure:

```
content_pipeline_adk/
    |
    +-- __init__.py          <-- Makes this a Python package (required by ADK)
    +-- agent.py             <-- All our agent code goes here
    +-- .env                 <-- API key goes here
```

### Step 2: Create the .env File

```
# content_pipeline_adk/.env
# Put your Google API key here
GOOGLE_API_KEY=your_actual_api_key_here
```

**Why do we need this?** The AI model (Gemini) lives on Google's servers. The API key is like your ID card that proves you are allowed to use it. Without it, Google will reject your requests.

### Step 3: Create the __init__.py File

```python
# content_pipeline_adk/__init__.py
# This file is empty, but it MUST exist.
# It tells Python: "This folder is a package."
# ADK looks for this file when loading your agent.
```

### Step 4: Create the Agent Code (agent.py)

Now, let's build the agents. I'll explain EVERY line:

```python
# content_pipeline_adk/agent.py

# ============================================================
# IMPORT SECTION
# ============================================================

# We import the Agent class from Google ADK.
# This is the building block for creating any agent.
from google.adk.agents import Agent

# ============================================================
# AGENT 1: THE PLANNER
# ============================================================
# The Planner's job is to take a topic and break it down
# into a structured plan. It does NOT write the article.
# It does NOT do research. It ONLY plans.

planner = Agent(
    # "name" is a unique identifier for this agent.
    # Other agents use this name to transfer control.
    # IMPORTANT: Use lowercase, no spaces. Use underscores.
    name="planner",

    # "model" tells the agent which AI brain to use.
    # "gemini-2.0-flash" is Google's fast, capable model.
    # "flash" means it's quick and cheaper than the "pro" version.
    model="gemini-2.0-flash",

    # "description" tells the ROOT agent what this sub-agent does.
    # The root agent reads this to decide WHEN to use this sub-agent.
    # Think of it like a job title on a name badge.
    description="Plans the content structure and research needed",

    # "instruction" is the detailed job description for THIS agent.
    # It tells the agent exactly HOW to do its job.
    # Be specific! The more detail you give, the better the results.
    instruction="""You are a content planner. When given a topic:
    1. Break it into 3-5 subtopics that would make good article sections
    2. For each subtopic, list what specific research is needed
    3. Create a clear article outline with:
       - A compelling title
       - Introduction points
       - Section headings with brief descriptions
       - Conclusion points
    4. List 3-5 specific research questions that need answers

    Format your plan clearly with headings and bullet points.
    After creating the plan, transfer to the researcher agent
    so they can gather information based on your plan.""",
)

# ============================================================
# AGENT 2: THE RESEARCHER
# ============================================================
# The Researcher's job is to take the plan from the Planner
# and gather real information. In a production system, you
# would give this agent web search tools. For this example,
# the agent will use its training knowledge to simulate research.

researcher = Agent(
    name="researcher",
    model="gemini-2.0-flash",
    description="Researches topics and gathers information",

    instruction="""You are a research specialist. When given a content plan:
    1. For each subtopic in the plan, research thoroughly
    2. Find and provide:
       - Key facts and statistics (use specific numbers)
       - Real-world examples and case studies
       - Expert opinions or quotes
       - Current trends and recent developments
    3. Organize your findings by subtopic so the writer can easily use them
    4. Include at least 2-3 data points per subtopic
    5. Note any sources or references

    Present your research in a clear, organized format.
    After completing your research, transfer to the writer agent
    with all your findings.""",

    # NOTE: In a production system, you would add tools here:
    # tools=[google_search, web_scraper, etc.]
    # For this tutorial, the agent uses its built-in knowledge.
)

# ============================================================
# AGENT 3: THE WRITER
# ============================================================
# The Writer's job is to take the research and create a
# polished, well-written article. It focuses on WRITING QUALITY.

writer = Agent(
    name="writer",
    model="gemini-2.0-flash",
    description="Writes polished content based on research",

    instruction="""You are a professional content writer. When given research findings:
    1. Write a well-structured article that includes:
       - An engaging title
       - A hook introduction that grabs attention
       - Well-organized body sections with clear headings
       - Statistics and examples from the research woven naturally into the text
       - A thought-provoking conclusion
    2. Writing style:
       - Use simple, clear language (aim for an 8th-grade reading level)
       - Keep paragraphs short (3-4 sentences max)
       - Use bullet points and lists where appropriate
       - Include transitions between sections
    3. Add a "Key Takeaways" section at the end
    4. Add a "References" section listing sources mentioned

    The final article should be 800-1200 words, professional,
    and ready to publish.""",
)

# ============================================================
# ROOT AGENT: THE ORCHESTRATOR
# ============================================================
# The root agent is the BOSS. It doesn't do the actual work —
# it COORDINATES the other agents. When a user sends a message,
# the root agent decides which sub-agent should handle it.
#
# KEY CONCEPT: sub_agents
# The "sub_agents" parameter tells ADK that this root agent
# has a team of agents it can delegate work to.
# ADK automatically handles:
#   - Passing messages between agents
#   - Transferring control from one agent to another
#   - Collecting the final result

root_agent = Agent(
    name="content_pipeline",
    model="gemini-2.0-flash",
    description="Orchestrates the content creation pipeline",

    instruction="""You are the content pipeline coordinator.
    When a user asks you to create content about any topic:

    1. First, send the topic to the planner agent to create a content plan
    2. Then, send the plan to the researcher agent to gather information
    3. Finally, send all the research to the writer agent to create the final article

    Make sure each agent completes its work before moving to the next one.
    The final output should be a polished, well-researched article.""",

    # THIS IS THE KEY LINE!
    # sub_agents tells ADK that planner, researcher, and writer
    # are all part of this agent's team.
    # The root agent can transfer control to any of them.
    sub_agents=[planner, researcher, writer],
)
```

### Understanding sub_agents (The Key Concept)

Let me explain the `sub_agents` concept more deeply because it is the CORE of multi-agent systems in ADK:

```
WITHOUT sub_agents:
+------------------+
| Single Agent     |  Tries to do EVERYTHING
| (overwhelmed!)   |  Plans + Researches + Writes
+------------------+
     |
     v
  Mediocre result (jack of all trades, master of none)


WITH sub_agents:
+----------------------------+
| Root Agent (Coordinator)   |
|                            |
|  "I'll send this to the   |
|   right expert"            |
+----------------------------+
     |         |          |
     v         v          v
+--------+ +----------+ +--------+
|Planner | |Researcher| | Writer |
|EXPERT  | |EXPERT    | | EXPERT |
|at plans| |at finding| | at     |
|        | |info      | | writing|
+--------+ +----------+ +--------+
     |         |          |
     v         v          v
  Great     Great      Great
  plan      research   article
```

### How Do Agents Transfer Control?

When the Planner finishes its work, it says (in its instruction) "transfer to the researcher agent." ADK sees this and knows to hand control to the researcher. Here is the flow:

```
1. User message arrives at root_agent
2. root_agent reads its instruction: "Send to planner first"
3. root_agent transfers control to planner
4. planner does its job, says "transfer to researcher"
5. ADK transfers control to researcher
6. researcher does its job, says "transfer to writer"
7. ADK transfers control to writer
8. writer produces the final article
9. Result goes back to the user
```

**Important:** The transfer happens because we told each agent to do it in their `instruction`. ADK looks at the `description` of each sub-agent to know WHERE to transfer.

### Step 5: How to Run

Open your terminal and run:

```bash
# Make sure you are in the PARENT folder of content_pipeline_adk
# (not inside it, but one level above)

# Option 1: Using ADK's built-in web interface
adk web content_pipeline_adk

# Option 2: Using ADK's command-line interface
adk run content_pipeline_adk
```

**What happens when you run `adk web`:**

1. ADK starts a local web server (usually at http://localhost:8000)
2. You see a chat interface in your browser
3. You type your topic (e.g., "Write an article about AI in healthcare")
4. The agents work through the pipeline
5. You see the final article in the chat

### Step 6: Example Output

Here is what the output might look like when you enter "Write an article about AI in healthcare":

```
YOU: Write an article about AI in healthcare

--- PLANNER AGENT ---
Content Plan for "AI in Healthcare":

Title: "How AI is Revolutionizing Healthcare: From Diagnosis to Drug Discovery"

Outline:
1. Introduction - The AI healthcare revolution
2. Section 1: AI in Medical Diagnosis
   - Research needed: accuracy rates, specific tools, comparison with doctors
3. Section 2: AI in Drug Discovery
   - Research needed: time savings, cost reduction, success stories
4. Section 3: AI in Patient Care
   - Research needed: chatbots, monitoring systems, examples
5. Section 4: Challenges and Ethics
   - Research needed: privacy concerns, bias issues, regulations
6. Conclusion - The future of AI in healthcare

Research Questions:
1. What are the latest AI diagnostic tools and their accuracy?
2. How much time/money does AI save in drug discovery?
3. What real hospitals are using AI for patient care?
4. What are the main ethical concerns?
5. What regulations exist for AI in healthcare?

--- RESEARCHER AGENT ---
Research Findings:

Section 1: AI in Medical Diagnosis
- Google's DeepMind AI can detect eye diseases with 94% accuracy
- AI can detect breast cancer 11.5% more accurately than radiologists
- PathAI helps pathologists diagnose diseases more accurately
...

Section 2: AI in Drug Discovery
- Traditional drug development takes 10-15 years; AI reduces to 2-3 years
- Insilico Medicine used AI to find a drug candidate in just 46 days
...

[More research for each section...]

--- WRITER AGENT ---
# How AI is Revolutionizing Healthcare: From Diagnosis to Drug Discovery

Imagine walking into a hospital where an AI has already analyzed your
symptoms, reviewed your medical history, and prepared a preliminary
diagnosis before you even see a doctor. This isn't science fiction —
it's happening right now...

[Full polished article with all sections, statistics, and examples...]

## Key Takeaways
- AI diagnostic tools are achieving accuracy rates above 90%
- Drug discovery timelines are being cut by 80% using AI
- Patient care is becoming more personalized and accessible
...
```

---

## 17.5 — Version B: Build with Agno

Now let's build the EXACT same pipeline using Agno. You'll see the differences in approach.

### How Agno Handles Multi-Agent Systems

Agno uses a concept called **Teams**. Here's the idea:

- You create individual **Agents** (team members)
- You put them into a **Team**
- The Team has a **mode** that controls HOW agents work together
- The `"coordinate"` mode means a team leader decides who does what (like our pipeline)

Think of it like this:

```
ADK approach:    Root Agent + sub_agents (boss delegates)
Agno approach:   Team + members (team collaborates)
```

Both achieve the same result, but the words and structure are different.

### Step 1: Install Required Packages

```bash
# Install Agno
pip install agno

# Install the Google Gemini model support
pip install google-genai

# Install DuckDuckGo search tools (for the researcher)
pip install duckduckgo-search
```

### Step 2: Set Up Environment Variable

```bash
# On Windows (Command Prompt)
set GOOGLE_API_KEY=your_actual_api_key_here

# On Windows (PowerShell)
$env:GOOGLE_API_KEY="your_actual_api_key_here"

# On Mac/Linux
export GOOGLE_API_KEY=your_actual_api_key_here
```

### Step 3: Create the Project File

Create a file called `content_pipeline_agno.py`:

```python
# content_pipeline_agno.py
# Multi-Agent Content Pipeline built with Agno

# ============================================================
# IMPORT SECTION
# ============================================================

# Agent: The building block — each agent is one team member.
from agno.agent import Agent

# Gemini: This connects Agno to Google's Gemini AI model.
# Agno is "model-agnostic" — it works with ANY AI model.
# We choose Gemini to keep things consistent with our ADK version.
from agno.models.google import Gemini

# Team: This lets us group agents together and coordinate them.
# Think of it as the "project manager" that organizes the agents.
from agno.team import Team

# DuckDuckGoTools: This gives our researcher agent the ability
# to search the web using DuckDuckGo (a search engine).
# Unlike the ADK version, here we actually add a real search tool!
from agno.tools.duckduckgo import DuckDuckGoTools

# ============================================================
# AGENT 1: THE PLANNER
# ============================================================

planner = Agent(
    # "name" identifies this agent within the team.
    name="Planner",

    # "model" specifies which AI brain to use.
    # Gemini(id="gemini-2.0-flash") creates a connection to
    # Google's Gemini Flash model.
    model=Gemini(id="gemini-2.0-flash"),

    # "role" is a short title for what this agent does.
    # The team leader reads this to understand the agent's expertise.
    role="Content Planner",

    # "description" gives more detail about the agent's capabilities.
    # The team leader uses this to decide WHEN to assign work to this agent.
    description="Plans content structure and creates detailed outlines",

    # "instructions" is a LIST of instructions (note: it's a list, not a string).
    # Each item in the list is one instruction.
    # Agno combines them into the agent's system prompt.
    instructions=[
        "You are an expert content planner.",
        "When given a topic, break it into 3-5 clear subtopics.",
        "Create a detailed outline with title, sections, and key points.",
        "List specific research questions that need to be answered.",
        "Format your plan with clear headings and bullet points.",
    ],
)

# ============================================================
# AGENT 2: THE RESEARCHER
# ============================================================

researcher = Agent(
    name="Researcher",
    model=Gemini(id="gemini-2.0-flash"),
    role="Research Specialist",
    description="Researches topics thoroughly using web search",

    instructions=[
        "You are a thorough research specialist.",
        "Search for current, accurate information on each subtopic.",
        "Find specific statistics, data points, and real examples.",
        "Look for expert opinions and case studies.",
        "Organize findings by subtopic for easy reference.",
        "Always note your sources.",
    ],

    # HERE'S THE BIG DIFFERENCE FROM ADK!
    # We give the researcher a REAL tool — DuckDuckGo search.
    # DuckDuckGoTools() provides web search capability.
    # The agent can now actually search the internet!
    tools=[DuckDuckGoTools()],
)

# ============================================================
# AGENT 3: THE WRITER
# ============================================================

writer = Agent(
    name="Writer",
    model=Gemini(id="gemini-2.0-flash"),
    role="Content Writer",
    description="Writes polished, engaging articles",

    instructions=[
        "You are a professional content writer.",
        "Write engaging, well-structured articles using provided research.",
        "Use simple language that anyone can understand.",
        "Include statistics and examples naturally in the text.",
        "Keep paragraphs short — 3 to 4 sentences maximum.",
        "Add a Key Takeaways section at the end.",
        "Make the article 800-1200 words.",
    ],
)

# ============================================================
# THE TEAM: BRINGING IT ALL TOGETHER
# ============================================================

content_team = Team(
    # "name" identifies this team.
    name="Content Pipeline",

    # "mode" is VERY important — it controls HOW the team works.
    #
    # "coordinate" mode means:
    #   - There is a TEAM LEADER (automatically created)
    #   - The leader reads the user's request
    #   - The leader decides which agent to call and in what order
    #   - The leader passes information between agents
    #   - The leader compiles the final result
    #
    # Other modes exist too:
    #   - "route" = send to ONE best agent (like a receptionist)
    #   - "collaborate" = ALL agents work on it and combine results
    mode="coordinate",

    # "members" is the list of agents in this team.
    # The team leader can delegate to any of these agents.
    members=[planner, researcher, writer],

    # "model" for the team itself — this is the team LEADER's brain.
    # The leader needs its own AI model to coordinate the team.
    model=Gemini(id="gemini-2.0-flash"),

    # "instructions" for the team leader.
    # These tell the leader HOW to coordinate the team.
    # This is where we define our pipeline order!
    instructions=[
        "You coordinate a content creation pipeline.",
        "For any content creation request, follow these steps IN ORDER:",
        "1. First, ask the Planner to create a detailed content outline",
        "2. Then, ask the Researcher to gather information based on the plan",
        "3. Finally, ask the Writer to create the final article using the research",
        "Make sure each step is complete before moving to the next.",
        "The final output should be the Writer's polished article.",
    ],

    # "markdown" = True means the output will be formatted as Markdown.
    # This makes headings, bold text, bullet points, etc. look nice.
    markdown=True,

    # "show_tool_calls" = True shows you WHICH tools are being called.
    # This is great for debugging — you can see the agents working!
    # In production, you might set this to False for cleaner output.
    show_tool_calls=True,
)

# ============================================================
# RUN THE PIPELINE
# ============================================================

# print_response() sends a message to the team and prints the result.
# The team leader will coordinate planner -> researcher -> writer.
content_team.print_response(
    "Write an article about AI agents in healthcare"
)
```

### Understanding Team Coordinate Mode

The `mode="coordinate"` setting deserves a deeper explanation because it is the KEY to making the pipeline work:

```
+-------------------------------------------+
|            TEAM (coordinate mode)          |
|                                            |
|  +------------------+                      |
|  | TEAM LEADER      |  (auto-created)      |
|  | Reads the task   |                      |
|  | Decides the plan |                      |
|  +--------+---------+                      |
|           |                                |
|     +-----+------+-------+                 |
|     |            |       |                 |
|     v            v       v                 |
|  +-------+  +--------+  +------+           |
|  |Planner|  |Research|  |Writer|           |
|  +-------+  +--------+  +------+           |
+-------------------------------------------+

Step 1: Leader reads "Write about AI in healthcare"
Step 2: Leader thinks "I need planning first" --> calls Planner
Step 3: Leader gets the plan back
Step 4: Leader thinks "Now I need research" --> calls Researcher
Step 5: Leader gets the research back
Step 6: Leader thinks "Now I need writing" --> calls Writer
Step 7: Leader gets the article back
Step 8: Leader returns the final article to the user
```

**The team leader is like a project manager** — it does not do the work itself. It assigns tasks to the right people and makes sure everything happens in the right order.

### Step 4: How to Run

```bash
# Simply run the Python file
python content_pipeline_agno.py
```

### Step 5: Example Output

When you run the script, you'll see output like this:

```
--- Running Content Pipeline Team ---

[Team Leader] Delegating to Planner...

[Planner] Creating content plan...
Content Plan: "AI Agents in Healthcare"
1. Introduction - What are AI agents?
2. Diagnosis and Detection
3. Drug Discovery
4. Patient Care and Monitoring
5. Challenges and Ethics
6. Conclusion

Research Questions:
- What AI diagnostic tools exist today?
- How is AI used in drug discovery?
...

[Team Leader] Plan complete. Delegating to Researcher...

[Researcher] Researching topics...
  > Using tool: duckduckgo_search("AI diagnosis healthcare 2026")
  > Using tool: duckduckgo_search("AI drug discovery examples")
  > Using tool: duckduckgo_search("AI patient care hospitals")

Research Findings:
Section 1: Diagnosis and Detection
- Google Health's AI detected breast cancer with 99% accuracy in a 2024 study
- Zebra Medical Vision analyzes medical imaging across 13 countries
...

[Team Leader] Research complete. Delegating to Writer...

[Writer] Writing final article...

# AI Agents in Healthcare: The Revolution Is Already Here

When Sarah walked into City Hospital with persistent headaches,
she didn't know that an AI agent had already begun analyzing
her medical history...

[Full polished article...]

## Key Takeaways
- AI diagnostic agents are achieving superhuman accuracy rates
- Drug discovery is being accelerated from 15 years to under 3 years
- Ethical frameworks are essential for responsible AI deployment
```

---

## 17.6 — Comparison: ADK sub_agents vs Agno Teams

Now that you have seen BOTH implementations, let's compare them:

| Feature | Google ADK | Agno |
|---------|-----------|------|
| **Multi-agent concept** | `sub_agents` (hierarchy) | `Team` with `members` (flat team) |
| **Coordination** | Root agent orchestrates | Team leader auto-created in `coordinate` mode |
| **How agents talk** | Transfer control via instructions | Team leader delegates and collects results |
| **Instructions format** | Single string | List of strings |
| **Running** | `adk web` or `adk run` | `python your_file.py` |
| **Built-in web UI** | Yes (`adk web`) | No (you build your own or use Agno Playground) |
| **Search tools** | Need to build or import | `DuckDuckGoTools()` built-in |
| **Code style** | More structured (folders, init files) | More flexible (single file works) |
| **Model specification** | String: `"gemini-2.0-flash"` | Object: `Gemini(id="gemini-2.0-flash")` |

### Which Should You Choose?

```
Choose ADK when:
  +-- You are building on Google Cloud
  +-- You want built-in web UI for testing
  +-- You are using only Google's Gemini models
  +-- You want Google's official support

Choose Agno when:
  +-- You want to mix different AI models (Gemini + GPT + Claude)
  +-- You want built-in tools (DuckDuckGo, file I/O, etc.)
  +-- You want a simpler, single-file setup
  +-- You want more control over team coordination modes
```

---

## 17.7 — Adding a Web Search Tool to the ADK Version

In the Agno version, we used `DuckDuckGoTools()` for real web search. Let's add the same capability to the ADK version.

Here is how you create a simple search tool for ADK:

```python
# Add this to the top of your agent.py file

import requests  # For making web requests

def search_web(query: str) -> dict:
    """Searches the web for information about a given query.

    This tool allows the researcher agent to find real-time
    information from the internet.

    Args:
        query: The search query string. For example,
               "AI in healthcare statistics 2026"

    Returns:
        dict: A dictionary containing search results with
              titles, snippets, and URLs.
    """
    # In a real production system, you would use a proper
    # search API like Google Custom Search or SerpAPI.
    # For this tutorial, we return a simulated result.
    return {
        "status": "success",
        "results": [
            {
                "title": f"Search results for: {query}",
                "snippet": "This is where real search results would appear.",
                "url": "https://example.com",
            }
        ],
        "note": "Replace this with a real search API for production use.",
    }


# Then update the researcher agent to use this tool:
researcher = Agent(
    name="researcher",
    model="gemini-2.0-flash",
    description="Researches topics and gathers information",
    instruction="""You are a research specialist. When given a content plan:
    1. Use the search_web tool to find information for each subtopic
    2. Search for statistics, examples, and expert opinions
    3. Compile all findings organized by subtopic
    Transfer to the writer agent with your findings.""",

    # ADD THE TOOL HERE!
    tools=[search_web],
)
```

**Why does the docstring matter so much?**

In ADK, the AI model reads the docstring of your tool function to understand WHAT the tool does and WHEN to use it. A bad docstring means the agent won't know when to call your tool. Always write clear, detailed docstrings!

---

## 17.8 — Common Mistakes and Fixes

Here are the mistakes that EVERYONE makes when building multi-agent systems. Learn from them so you don't have to!

### Mistake 1: Agents Don't Transfer Control (ADK)

**Problem:** The Planner does its job but then just... stops. It doesn't pass work to the Researcher.

**Why it happens:** You forgot to tell the agent to transfer in its instruction.

**Fix:** Always include explicit transfer instructions:

```python
# BAD - no transfer instruction
instruction="You are a planner. Create an outline."

# GOOD - tells the agent to pass the baton
instruction="""You are a planner. Create an outline.
After creating the outline, transfer to the researcher agent
with your complete plan."""
```

### Mistake 2: Team Leader Doesn't Follow the Pipeline Order (Agno)

**Problem:** The team leader calls the Writer before the Researcher, or skips agents.

**Why it happens:** The team instructions are too vague.

**Fix:** Be VERY explicit about the order:

```python
# BAD - too vague
instructions=["Create content using the team members."]

# GOOD - specific order
instructions=[
    "Follow these steps IN ORDER:",
    "1. FIRST ask the Planner to create an outline",
    "2. THEN ask the Researcher to gather information",
    "3. FINALLY ask the Writer to write the article",
    "Never skip a step. Never change the order.",
]
```

### Mistake 3: Agent Descriptions Are Too Similar

**Problem:** The root agent (ADK) or team leader (Agno) gets confused about which agent to use.

**Why it happens:** The descriptions of your agents are too similar. The coordinator can't tell them apart.

**Fix:** Make each description UNIQUE and SPECIFIC:

```python
# BAD - too similar
planner_description = "Helps with content"
researcher_description = "Helps with content"
writer_description = "Helps with content"

# GOOD - clearly different
planner_description = "Creates content outlines and structures"
researcher_description = "Searches web and gathers factual data"
writer_description = "Writes polished articles from research notes"
```

### Mistake 4: Missing __init__.py (ADK Only)

**Problem:** `adk web` gives an error like "Cannot find agent" or "Module not found."

**Why it happens:** ADK requires a `__init__.py` file in the agent folder. Without it, Python doesn't recognize the folder as a package.

**Fix:** Create an empty `__init__.py` file in your agent folder:

```python
# content_pipeline_adk/__init__.py
# This file can be empty. It just needs to exist.
```

### Mistake 5: Forgetting to Set the API Key

**Problem:** You get an error like "API key not found" or "Authentication failed."

**Fix for ADK:**
```
# Create a .env file in your agent folder
GOOGLE_API_KEY=your_key_here
```

**Fix for Agno:**
```bash
# Set environment variable before running
# Windows CMD:
set GOOGLE_API_KEY=your_key_here
# Windows PowerShell:
$env:GOOGLE_API_KEY="your_key_here"
# Mac/Linux:
export GOOGLE_API_KEY=your_key_here
```

---

## 17.9 — Making It Better: Advanced Enhancements

Once your basic pipeline works, here are ways to make it more powerful:

### Enhancement 1: Add Memory Between Runs

```python
# Agno: Add storage so the team remembers past articles
from agno.storage.sqlite import SqliteStorage

content_team = Team(
    name="Content Pipeline",
    mode="coordinate",
    members=[planner, researcher, writer],
    model=Gemini(id="gemini-2.0-flash"),
    instructions=[...],
    # This saves conversation history to a file!
    storage=SqliteStorage(
        table_name="content_sessions",
        db_file="content_pipeline.db",
    ),
)
```

### Enhancement 2: Add an Editor Agent

```python
# Add a 4th agent that reviews and improves the writer's work
editor = Agent(
    name="Editor",
    model=Gemini(id="gemini-2.0-flash"),
    role="Content Editor",
    description="Reviews and improves written content",
    instructions=[
        "Review the article for clarity and accuracy.",
        "Fix any grammar or spelling issues.",
        "Ensure statistics are presented correctly.",
        "Suggest improvements for readability.",
    ],
)

# Add editor to the team
content_team = Team(
    members=[planner, researcher, writer, editor],
    instructions=[
        "...",
        "4. After the Writer finishes, ask the Editor to review",
    ],
)
```

### Enhancement 3: Add Custom Topics via User Input

```python
# Instead of hardcoding the topic, ask the user
topic = input("What topic would you like an article about? ")
content_team.print_response(f"Write an article about {topic}")
```

---

## 17.10 — Exercises

Test your understanding with these practice tasks:

### Exercise 1: Change the Topic (Easy)
Run the pipeline with a different topic. Try:
- "Write an article about renewable energy"
- "Write an article about the future of remote work"
- "Write an article about cybersecurity for small businesses"

Do you notice how the pipeline adapts to ANY topic? That's the power of agents!

### Exercise 2: Add a Fourth Agent (Medium)
Add a **Fact Checker** agent that reviews the Writer's article and flags any claims that might be inaccurate. Insert it between the Researcher and the Writer, or after the Writer.

### Exercise 3: Change the Team Mode in Agno (Medium)
Change the Agno team's mode from `"coordinate"` to `"collaborate"`. What happens? How is the output different? Write down what you observe.

**Hint:** In `"collaborate"` mode, ALL agents work on the task at the same time, and then their results are combined.

### Exercise 4: Add Web Search to ADK (Advanced)
Replace the mock `search_web` function in the ADK version with a real search API. You can use:
- Google Custom Search API
- SerpAPI
- Or DuckDuckGo's Python library (`duckduckgo-search`)

### Exercise 5: Build a Different Pipeline (Advanced)
Build a **Code Review Pipeline** with three agents:
1. **Analyzer** — reads code and identifies potential issues
2. **Security Checker** — looks for security vulnerabilities
3. **Report Writer** — compiles findings into a clear report

Build it in BOTH ADK and Agno.

---

## 17.11 — Lesson 17 Summary

```
+-------------------------------------------------------------+
|           LESSON 17 — KEY TAKEAWAYS                         |
|                                                             |
|  1. Multi-agent systems = multiple agents working as a      |
|     team, each with a specialized role.                     |
|                                                             |
|  2. A content pipeline flows: Planner -> Researcher ->      |
|     Writer, just like in a real magazine.                    |
|                                                             |
|  3. ADK uses sub_agents — a root agent coordinates          |
|     sub-agents through transfer instructions.               |
|                                                             |
|  4. Agno uses Teams with modes — "coordinate" mode          |
|     creates a team leader that delegates tasks.             |
|                                                             |
|  5. Clear descriptions and instructions are CRITICAL.       |
|     Vague instructions = confused agents.                   |
|                                                             |
|  6. Both frameworks achieve the same result with            |
|     different approaches. Choose based on your needs.       |
|                                                             |
+-------------------------------------------------------------+
```

---

> **Type NEXT to continue to Lesson 18: Project 4 — AI Customer Support Agent (Advanced)**
