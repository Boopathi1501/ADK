# Lesson 16: Project 2 -- Research Agent (Intermediate)

> **Course:** Google ADK & Agno -- From Zero to Production
> **Part:** 3 -- Hands-On Projects
> **Difficulty:** Intermediate
> **Type:** HANDS-ON PROJECT (You will write real code!)
> **Previous:** [Lesson 15 -- Project 1: QA Assistant](lesson-15-project1-qa-assistant.md)

---

## What You Will Build in This Lesson

In Lesson 15, you built an assistant that answers single questions. Now we are going to build something much more powerful: a **Research Agent**.

This agent takes a **topic**, searches for information, **collects notes**, and then **writes a structured summary report**.

This is NOT a toy project. Real companies use this exact pattern for:
- **Market research**: "Research the electric vehicle market in India"
- **Competitor analysis**: "Research what our top 3 competitors are doing"
- **Content creation**: "Research the history of AI and write an article"
- **Due diligence**: "Research this company before our meeting tomorrow"

You will build it in **both Google ADK and Agno**, just like Lesson 15.

---

## 16.1 -- Project Overview

### What Makes a Research Agent Different from a QA Agent?

In Lesson 15, our QA agent answered **one question at a time**. Ask a question, get an answer, done.

A research agent is different. It performs a **multi-step process**:

```
QA Agent (Lesson 15):
  Question --> Answer              (one step)

Research Agent (Lesson 16):
  Topic --> Search --> Read --> Take Notes --> Organize --> Write Report
                                              (many steps)
```

Think of it like the difference between asking a friend a quick question versus asking them to write a school report. The report requires:
1. Searching for information from multiple sources
2. Reading and understanding what you found
3. Taking notes on the key points
4. Organizing those notes into a logical structure
5. Writing a clean summary

Our research agent will do all of this **automatically**.

### The Tools We Need

| Tool | What It Does | Why We Need It |
|------|-------------|---------------|
| **Web Search** | Finds information online | The agent needs to gather data from the internet |
| **Save Notes** | Stores key findings | The agent needs to remember what it found (across multiple searches) |

**Why do we need a "Save Notes" tool?**

Here is the problem: when the agent searches the web, it gets back a bunch of results. But it might need to search multiple times for different aspects of the topic. If it does not save notes, it will **forget** what it found in the first search by the time it does the third search.

Think of it like a student doing research in a library. They don't try to memorize everything -- they write notes on index cards. Our "Save Notes" tool is the agent's index card system.

---

## 16.2 -- Architecture

```
+--------------------------------------------------+
|  User: "Research the future of electric cars"    |
+-------------------------+------------------------+
                          |
                          v
+--------------------------------------------------+
|              RESEARCH AGENT                       |
|                                                   |
|  Brain: Gemini 2.0 Flash                         |
|                                                   |
|  Instructions:                                    |
|  "You are a research agent. When given a topic:  |
|   1. Search for the latest information            |
|   2. Save key findings as notes                   |
|   3. Organize notes into a structured report      |
|   4. Present: Overview, Key Findings, Sources"    |
+--------------------------------------------------+
          |                        |
          v                        v
+------------------+     +------------------+
|  Tool 1:         |     |  Tool 2:         |
|  Web Search      |     |  Save Notes      |
|                  |     |                  |
|  Searches the    |     |  Saves findings  |
|  internet for    |     |  to memory so    |
|  information     |     |  nothing is lost |
+------------------+     +------------------+
          |                        |
          v                        v
+--------------------------------------------------+
|              STRUCTURED REPORT                    |
|                                                   |
|  Topic: Electric Cars                             |
|  Overview: Electric vehicles are...               |
|  Key Findings:                                    |
|    1. Market growing at 25% per year              |
|    2. Battery costs dropped 90% since 2010        |
|    3. China leads global EV production            |
|  Sources:                                         |
|    - https://example.com/ev-report                |
|    - https://example.com/battery-cost             |
+--------------------------------------------------+
```

### The Research Flow -- Step by Step

Here is exactly what happens inside the agent when you say "Research topic X":

```
Step 1: Agent receives the topic
        "Research the future of electric cars"
              |
              v
Step 2: Agent THINKS about what to search for
        "I should search for: current EV market trends,
         battery technology, major players, future predictions"
              |
              v
Step 3: Agent SEARCHES (Tool: Web Search)
        --> search_web("electric car market trends 2026")
        --> Gets back results
              |
              v
Step 4: Agent SAVES NOTES (Tool: Save Notes)
        --> save_notes("Market is growing 25% year over year...")
              |
              v
Step 5: Agent SEARCHES AGAIN for a different angle
        --> search_web("electric car battery technology advances")
        --> Gets back more results
              |
              v
Step 6: Agent SAVES MORE NOTES
        --> save_notes("Battery costs dropped 90% since 2010...")
              |
              v
Step 7: Agent SEARCHES one more time
        --> search_web("electric car future predictions 2030")
              |
              v
Step 8: Agent SAVES FINAL NOTES
        --> save_notes("Experts predict 50% of new car sales...")
              |
              v
Step 9: Agent ORGANIZES all notes into a structured report
        --> Writes: Overview, Key Findings, Sources
              |
              v
Step 10: Agent PRESENTS the final report to the user
```

**Notice the pattern:** Search -> Save -> Search -> Save -> Search -> Save -> Organize -> Report. This is a **multi-step loop**, which is much more sophisticated than Lesson 15's single question-answer pattern.

---

## 16.3 -- VERSION A: Build With Google ADK

### Step 1: Folder Structure

```
project2_adk/
  |
  +-- research_agent/
  |     |
  |     +-- __init__.py
  |     +-- agent.py
  |
  +-- .env
```

Same pattern as Lesson 15. If you understood it there, this should feel familiar.

### Step 2: Create .env File

```env
GOOGLE_API_KEY=your_actual_api_key_here
```

### Step 3: Create __init__.py

```python
# research_agent/__init__.py
from . import agent
```

### Step 4: Create agent.py

```python
# research_agent/agent.py
# =======================
# Research Agent built with Google ADK.
# This agent takes a topic, searches for information,
# collects notes, and produces a structured research report.

# ----- STEP 1: Import what we need -----
import datetime
from google.adk.agents import Agent

# ----- STEP 2: Create a place to store notes -----
# We use a simple Python list to store research notes.
# Every time the agent calls save_notes(), the note gets added here.
# Think of this as the agent's "notebook" -- a place to write things down.

research_notes = []


# ----- STEP 3: Define our tools -----

def search_web(query: str) -> dict:
    """
    Search the web for information about a topic.

    Use this tool to find the latest information, news, data, and facts
    about any topic. You should search MULTIPLE TIMES with different
    queries to get a complete picture of the topic.

    For example, if researching "electric cars", you might search for:
    - "electric car market trends 2026"
    - "electric car battery technology latest"
    - "electric car sales statistics"

    Args:
        query: The search query string.

    Returns:
        dict: Search results containing titles, snippets, and URLs.
    """
    # NOTE: This is a MOCK search function for learning.
    # In production, connect to a real search API (Google, SerpAPI, Tavily).
    # The mock returns realistic-looking results so you can see the full flow.

    mock_results = {
        "status": "success",
        "query": query,
        "results": [
            {
                "title": f"Research findings for: {query}",
                "snippet": (
                    f"According to recent studies and reports about '{query}', "
                    f"there have been significant developments in this area. "
                    f"Key data points suggest important trends that are worth "
                    f"noting in your research."
                ),
                "url": f"https://example.com/research/{query.replace(' ', '-')}"
            },
            {
                "title": f"Expert analysis: {query}",
                "snippet": (
                    f"Industry experts have weighed in on '{query}', "
                    f"highlighting both opportunities and challenges. "
                    f"The consensus points toward continued growth and "
                    f"innovation in this space."
                ),
                "url": f"https://example.com/analysis/{query.replace(' ', '-')}"
            }
        ],
        "message": f"Found 2 results for '{query}'."
    }
    return mock_results


def save_notes(note: str) -> dict:
    """
    Save a research finding or note for later use in the report.

    Use this tool to save important facts, statistics, quotes, or
    observations that you find during your research. Call this tool
    EVERY TIME you find something worth including in the final report.

    The notes will be accumulated and you can use them all when
    writing the final structured report.

    Args:
        note: The research note to save. Be specific and include
              the source if available. Example:
              "EV market grew 25% in 2025 (Source: Bloomberg)"

    Returns:
        dict: Confirmation that the note was saved, plus the total count.
    """
    # Add a timestamp so we know when each note was taken
    timestamp = datetime.datetime.now().strftime("%H:%M:%S")

    # Create a formatted note with a number and timestamp
    note_number = len(research_notes) + 1
    formatted_note = f"[Note #{note_number} at {timestamp}] {note}"

    # Add it to our notebook (the list)
    research_notes.append(formatted_note)

    return {
        "status": "success",
        "message": f"Note #{note_number} saved successfully.",
        "total_notes": len(research_notes),
        "saved_note": formatted_note
    }


def get_all_notes() -> dict:
    """
    Retrieve all saved research notes.

    Use this tool when you are ready to write the final report.
    It returns all the notes you have saved during your research,
    so you can organize them into a structured summary.

    Returns:
        dict: All saved research notes.
    """
    if not research_notes:
        return {
            "status": "warning",
            "message": "No notes saved yet. Use search_web to find "
                       "information, then save_notes to record findings.",
            "notes": []
        }

    return {
        "status": "success",
        "total_notes": len(research_notes),
        "notes": research_notes,
        "message": f"Retrieved {len(research_notes)} research notes."
    }


# ----- STEP 4: Create the Agent -----

root_agent = Agent(
    name="research_agent",
    model="gemini-2.0-flash",
    description="A research agent that searches for information and creates structured reports.",

    # The instruction is MUCH more detailed than our QA agent.
    # For research tasks, the agent needs clear step-by-step guidance.
    instruction="""
    You are a thorough and systematic research agent.

    When the user gives you a topic to research, follow these steps IN ORDER:

    STEP 1 - PLAN YOUR RESEARCH:
    Think about what aspects of the topic you need to cover.
    Plan 2-3 different search queries that will give you a complete picture.

    STEP 2 - SEARCH AND COLLECT:
    For each search query:
    a) Use the search_web tool to find information
    b) Read through the results carefully
    c) Use the save_notes tool to save every important finding
    Be specific in your notes -- include numbers, dates, and sources.

    STEP 3 - REVIEW YOUR NOTES:
    Use the get_all_notes tool to see everything you have collected.

    STEP 4 - WRITE THE REPORT:
    Organize your notes into this structure:

    ## Research Report: [Topic]

    ### Overview
    A 2-3 sentence summary of the topic.

    ### Key Findings
    - Finding 1 (with supporting data)
    - Finding 2 (with supporting data)
    - Finding 3 (with supporting data)
    (Include as many findings as you discovered)

    ### Sources
    List all the URLs where you found information.

    RULES:
    - ALWAYS search at least 2-3 times with different queries
    - ALWAYS save notes for every important finding
    - NEVER make up information -- only report what you found
    - Be thorough -- it's better to have too much information than too little
    - Write the report in clear, simple language
    """,

    tools=[search_web, save_notes, get_all_notes],
)
```

### Understanding the Key Concepts

**Why do we use a global list for notes?**

```python
research_notes = []  # This lives OUTSIDE the functions
```

This is a **global variable** -- it exists for the entire time your program is running. When the agent calls `save_notes()` multiple times, each note gets added to this same list. This is how the agent "remembers" its findings across multiple tool calls.

Think of it like a whiteboard in a meeting room. Different people (tool calls) can write on it, and everything stays there until someone erases it.

**Why is the instruction so detailed?**

Compare the QA agent's instruction (Lesson 15) with this research agent's instruction. The research agent has much more detailed step-by-step guidance. This is because:

```
+------------------------------+------------------------------+
| QA Agent (Simple Task)       | Research Agent (Complex Task) |
+------------------------------+------------------------------+
| One question, one answer     | Multi-step process            |
| Agent decides on its own     | Agent needs structured steps  |
| Short instruction is fine    | Detailed instruction needed   |
+------------------------------+------------------------------+
```

The more complex the task, the more detailed your instructions should be. Think of it like giving directions: "Go to the store" is fine for a simple trip, but "Drive north on Main St, turn left on Oak Ave, park in Lot B, enter through the side door" is necessary for a complicated route.

### Step 5: Run the ADK Research Agent

```bash
cd project2_adk
adk web
```

### Example Output

Here is what happens when you ask the agent to research a topic:

```
You: Research the impact of artificial intelligence on healthcare

Agent: I'll research this topic thoroughly. Let me start by planning
my search queries and gathering information.

[Agent calls search_web("AI impact on healthcare 2026")]
[Agent calls save_notes("AI is being used in diagnostics, drug
  discovery, and patient monitoring. The healthcare AI market is
  expected to reach $45 billion by 2026.")]

[Agent calls search_web("artificial intelligence medical diagnosis
  breakthroughs")]
[Agent calls save_notes("AI diagnostic tools can now detect certain
  cancers with 95% accuracy, matching or exceeding human doctors
  in specific areas like radiology.")]

[Agent calls search_web("challenges of AI in healthcare")]
[Agent calls save_notes("Key challenges include data privacy
  concerns, regulatory hurdles, and the need for doctor-AI
  collaboration rather than replacement.")]

[Agent calls get_all_notes()]

Agent:

## Research Report: Impact of AI on Healthcare

### Overview
Artificial intelligence is rapidly transforming healthcare, from
diagnostics to drug discovery. The market is growing fast, but
challenges around privacy and regulation remain.

### Key Findings
- The healthcare AI market is expected to reach $45 billion by
  2026, showing massive growth in the sector.
- AI diagnostic tools can detect certain cancers with 95% accuracy,
  matching or exceeding human radiologists.
- Key challenges include data privacy, regulatory compliance, and
  the need for human-AI collaboration.

### Sources
- https://example.com/research/AI-impact-on-healthcare-2026
- https://example.com/research/artificial-intelligence-medical-diagnosis
- https://example.com/research/challenges-of-AI-in-healthcare
```

---

## 16.4 -- VERSION B: Build With Agno

Now let's build the same research agent with Agno. The Agno version will include two bonus features:
1. **Real web search** using DuckDuckGo (not mock)
2. **Structured output** using Pydantic (the report comes back as organized data, not just text)

### What is Structured Output?

In the ADK version, the agent writes a report as free-form text. But what if you want to:
- Save the report to a database?
- Send it to a website to display?
- Process it with another program?

Free-form text is hard for other programs to work with. **Structured output** means the agent returns data in a specific, predictable format -- like a form with labeled fields.

```
Free-form text (hard for programs):
  "The EV market is growing. Key findings include: battery costs
   dropped 90%. Sources: bloomberg.com, reuters.com"

Structured output (easy for programs):
  {
    "topic": "Electric Vehicles",
    "summary": "The EV market is growing...",
    "key_findings": ["Battery costs dropped 90%", ...],
    "sources": ["bloomberg.com", "reuters.com"]
  }
```

We use **Pydantic** to define what the structured output looks like. Pydantic is a Python library that lets you define data shapes.

### Step 1: Folder Structure

```
project2_agno/
  |
  +-- research_agent.py
  +-- .env
```

### Step 2: Install Dependencies

```bash
pip install agno duckduckgo-search google-generativeai
```

### Step 3: Create research_agent.py

```python
# project2_agno/research_agent.py
# ================================
# Research Agent built with Agno framework.
# Features: real web search, note-taking, and structured output.

# ----- STEP 1: Import everything we need -----
import datetime
import json
from typing import List             # For type hints in Pydantic model
from pydantic import BaseModel, Field  # For structured output
from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools

# ----- STEP 2: Define the structured output format -----
# This is a Pydantic model. Think of it as a "template" or "form"
# that the agent must fill out when writing its report.
#
# Instead of writing free-form text, the agent must put its findings
# into these specific fields. This makes the output predictable
# and easy for other programs to use.

class ResearchReport(BaseModel):
    """The structure of a research report."""

    topic: str = Field(
        description="The topic that was researched."
    )
    # What this means: The report MUST have a "topic" field that is a string.
    # Example: "Electric Vehicles"

    summary: str = Field(
        description="A 2-3 sentence overview of the topic based on research."
    )
    # What this means: The report MUST have a "summary" field.
    # Example: "Electric vehicles are rapidly growing in popularity..."

    key_findings: List[str] = Field(
        description="A list of the most important findings from the research."
    )
    # What this means: The report MUST have a list of strings.
    # Example: ["Battery costs dropped 90%", "China leads production"]

    sources: List[str] = Field(
        description="A list of URLs or source names where information was found."
    )
    # What this means: The report MUST list its sources.
    # Example: ["https://bloomberg.com/ev-report", "Reuters"]


# ----- STEP 3: Create note-taking system -----
# Same concept as the ADK version -- a list to store notes.
research_notes = []


def save_notes(note: str) -> str:
    """
    Save a research finding or note for later use in the report.

    Call this tool EVERY TIME you find an important fact, statistic,
    or observation during your research. Be specific and include
    numbers and sources when available.

    Args:
        note: The note to save. Example: "EV sales grew 25% in 2025"

    Returns:
        str: Confirmation message.
    """
    note_number = len(research_notes) + 1
    timestamp = datetime.datetime.now().strftime("%H:%M:%S")
    formatted_note = f"[#{note_number} at {timestamp}] {note}"
    research_notes.append(formatted_note)
    return f"Note #{note_number} saved. Total notes: {len(research_notes)}"


def get_all_notes() -> str:
    """
    Retrieve all saved research notes.

    Use this when you are ready to compile your findings into the
    final research report. Returns all notes taken during research.

    Returns:
        str: All saved notes, or a message if no notes exist.
    """
    if not research_notes:
        return "No notes saved yet. Search for information first."

    notes_text = "\n".join(research_notes)
    return f"All {len(research_notes)} notes:\n{notes_text}"


def clear_notes() -> str:
    """
    Clear all saved research notes.

    Use this when starting a new research topic to clear notes
    from the previous research session.

    Returns:
        str: Confirmation that notes were cleared.
    """
    research_notes.clear()
    return "All notes cleared. Ready for a new research topic."


# ----- STEP 4: Create the Research Agent -----

agent = Agent(
    model=Gemini(id="gemini-2.0-flash"),

    tools=[
        DuckDuckGoTools(),   # Real web search via DuckDuckGo
        save_notes,          # Save findings to our notebook
        get_all_notes,       # Retrieve all saved notes
        clear_notes,         # Clear notes for a new topic
    ],

    instructions="""
    You are a thorough and systematic research agent.

    When the user gives you a topic to research, follow these steps:

    STEP 1 - CLEAR PREVIOUS NOTES:
    Use clear_notes to start fresh.

    STEP 2 - PLAN YOUR RESEARCH:
    Think about 2-3 different search queries that will give you a
    complete picture of the topic.

    STEP 3 - SEARCH AND COLLECT:
    For each query:
    a) Use DuckDuckGo search to find information
    b) Read the results carefully
    c) Use save_notes to record every important finding
    Include specific numbers, dates, and facts in your notes.

    STEP 4 - REVIEW:
    Use get_all_notes to review everything you collected.

    STEP 5 - WRITE THE REPORT:
    Using your notes, write a comprehensive research report with:
    - A clear topic name
    - A 2-3 sentence summary
    - A list of key findings (with data to back them up)
    - A list of sources

    RULES:
    - Search at least 2-3 times with DIFFERENT queries
    - Save notes for EVERY important finding
    - NEVER make up facts -- only report what you found
    - Be thorough and specific
    - Include numbers and data whenever available
    """,

    # response_model tells the agent to format its FINAL response
    # as a ResearchReport object (our Pydantic model from above)
    response_model=ResearchReport,

    markdown=True,
    show_tool_calls=True,
)


# ----- STEP 5: Run the Agent -----
if __name__ == "__main__":
    print("=" * 60)
    print("  Research Agent (Agno)")
    print("  Enter a topic to research. Press Ctrl+C to quit.")
    print("=" * 60)

    while True:
        try:
            topic = input("\nResearch topic: ")

            if not topic.strip():
                continue

            if topic.lower() in ["quit", "exit", "bye"]:
                print("Goodbye!")
                break

            print(f"\nResearching: {topic}")
            print("-" * 40)

            # Run the agent and get the structured response
            response = agent.run(f"Research the following topic: {topic}")

            # The response content is a ResearchReport object
            # We can access its fields directly!
            if response and response.content:
                report = response.content

                # Print the structured report in a nice format
                print("\n" + "=" * 60)
                print(f"  RESEARCH REPORT: {report.topic}")
                print("=" * 60)

                print(f"\nSummary:\n  {report.summary}")

                print(f"\nKey Findings:")
                for i, finding in enumerate(report.key_findings, 1):
                    print(f"  {i}. {finding}")

                print(f"\nSources:")
                for source in report.sources:
                    print(f"  - {source}")

                print("\n" + "=" * 60)

                # BONUS: You can also save the report as JSON!
                # This is the power of structured output.
                print("\n[Structured JSON output:]")
                print(json.dumps(report.model_dump(), indent=2))

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}")
            print("Please try again with a different topic.")
```

### Understanding Pydantic Structured Output

This is one of the most powerful features in this lesson. Let's break it down.

**What is Pydantic?**

Pydantic is a Python library that lets you define the **shape** of your data. Think of it like a form:

```
+------------------------------------------+
|  RESEARCH REPORT FORM                    |
|                                          |
|  Topic: _______________                  |
|                                          |
|  Summary: _____________________________  |
|  ________________________________________  |
|                                          |
|  Key Findings:                           |
|    1. ________________________________   |
|    2. ________________________________   |
|    3. ________________________________   |
|                                          |
|  Sources:                                |
|    - ________________________________    |
|    - ________________________________    |
+------------------------------------------+
```

When you give this "form" to the AI agent (via `response_model=ResearchReport`), the agent MUST fill in every field. It cannot just write whatever it wants -- it has to follow the structure.

**Why is this useful?**

Without structured output:
```python
# Agent returns a string -- you have to PARSE it yourself
report = "The topic is EVs. Key findings: batteries are cheaper..."
# How do you extract just the key findings? Hard!
```

With structured output:
```python
# Agent returns a ResearchReport object -- fields are already separated
report.topic          # "Electric Vehicles"
report.summary        # "The EV market is growing..."
report.key_findings   # ["Battery costs dropped 90%", ...]
report.sources        # ["https://...", "https://..."]
# Easy to work with!
```

**The Pydantic model explained line by line:**

```python
class ResearchReport(BaseModel):
    # BaseModel is the parent class from Pydantic.
    # It gives our class special powers: validation, serialization, etc.

    topic: str = Field(description="The topic that was researched.")
    # "topic" is the field name
    # "str" means it must be a string (text)
    # Field(description="...") tells the AI what to put here

    key_findings: List[str] = Field(description="Important findings.")
    # "List[str]" means it must be a LIST of strings
    # Example: ["Finding 1", "Finding 2", "Finding 3"]
```

### Step 4: Run the Agno Research Agent

```bash
cd project2_agno
python research_agent.py
```

### Example Output

```
============================================================
  Research Agent (Agno)
  Enter a topic to research. Press Ctrl+C to quit.
============================================================

Research topic: the future of renewable energy

Researching: the future of renewable energy
----------------------------------------

[Tool Call] clear_notes()
[Tool Call] duckduckgo_search("renewable energy trends 2026")
[Tool Call] save_notes("Solar energy costs have dropped by 89%...")
[Tool Call] duckduckgo_search("renewable energy investment global")
[Tool Call] save_notes("Global investment in renewables reached...")
[Tool Call] duckduckgo_search("challenges facing renewable energy")
[Tool Call] save_notes("Key challenges include energy storage...")
[Tool Call] get_all_notes()

============================================================
  RESEARCH REPORT: The Future of Renewable Energy
============================================================

Summary:
  Renewable energy is experiencing unprecedented growth driven
  by falling costs and increasing investment. Solar and wind
  power are leading the transition away from fossil fuels.

Key Findings:
  1. Solar energy costs have dropped by 89% since 2010
  2. Global renewable energy investment reached $500B in 2025
  3. Wind and solar now provide 15% of global electricity
  4. Energy storage remains the biggest challenge
  5. 140+ countries have set net-zero emissions targets

Sources:
  - https://www.irena.org/renewable-energy-trends
  - https://www.bloomberg.com/renewable-investment
  - https://www.iea.org/reports/renewables-2026

============================================================

[Structured JSON output:]
{
  "topic": "The Future of Renewable Energy",
  "summary": "Renewable energy is experiencing unprecedented...",
  "key_findings": [
    "Solar energy costs have dropped by 89% since 2010",
    "Global renewable energy investment reached $500B in 2025",
    "Wind and solar now provide 15% of global electricity",
    "Energy storage remains the biggest challenge",
    "140+ countries have set net-zero emissions targets"
  ],
  "sources": [
    "https://www.irena.org/renewable-energy-trends",
    "https://www.bloomberg.com/renewable-investment",
    "https://www.iea.org/reports/renewables-2026"
  ]
}
```

**Notice the JSON output at the bottom.** This is the structured data that you could save to a file, send to a database, or pass to another program. This is the power of Pydantic structured output.

---

## 16.5 -- Key Learnings

### 1. How to Write Research-Focused Prompts

A research agent needs MORE detailed instructions than a simple QA agent. Here is why:

```
+--------------------------------------+--------------------------------------+
| Simple Task (QA Agent)               | Complex Task (Research Agent)        |
+--------------------------------------+--------------------------------------+
| "Answer questions using your tools." | "Follow these steps IN ORDER:        |
|                                      |  Step 1: Plan your queries           |
| (short instruction is enough)        |  Step 2: Search 2-3 times            |
|                                      |  Step 3: Save notes each time        |
|                                      |  Step 4: Review all notes            |
|                                      |  Step 5: Write structured report"    |
|                                      |                                      |
|                                      | (detailed step-by-step needed)       |
+--------------------------------------+--------------------------------------+
```

**The rule of thumb:** The more steps the task has, the more detailed your instruction should be. Break complex tasks into numbered steps.

### 2. How to Use State/Notes to Accumulate Information

The "notes" system is a form of **agent state** -- information that persists across multiple tool calls within the same conversation.

```
Tool Call 1: search_web("topic A")  -->  results...
Tool Call 2: save_notes("finding from A")  -->  notes = [finding_A]
Tool Call 3: search_web("topic B")  -->  results...
Tool Call 4: save_notes("finding from B")  -->  notes = [finding_A, finding_B]
Tool Call 5: get_all_notes()  -->  returns BOTH findings
```

Without this state, the agent would have to hold everything in its "working memory" (the context window), which has limits. The notes system gives the agent an external memory.

### 3. Structured Output vs Free-Form Text

| Feature | Free-Form Text | Structured Output (Pydantic) |
|---------|---------------|------------------------------|
| **Output format** | Unpredictable | Predictable, consistent |
| **Easy for humans to read** | Yes | Yes (when formatted) |
| **Easy for programs to process** | Hard (need parsing) | Easy (access fields directly) |
| **Can save to database** | Difficult | Simple |
| **Can send as API response** | Messy | Clean JSON |
| **Agent follows a format** | Sometimes | Always |

**When to use structured output:**
- When another program will process the output
- When you need consistent formatting across many runs
- When you want to save results to a database
- When you are building an API that returns agent results

**When free-form text is fine:**
- When a human will read the output directly
- For simple Q&A interactions
- When you want maximum flexibility in the response

---

## 16.6 -- Common Mistakes and Fixes

### Mistake 1: Agent Does Not Search Enough

**Problem:** The agent searches only once and writes a thin report.

**Fix:** Be explicit in the instructions about HOW MANY searches to do.

```python
# WEAK instruction:
"Search for information and write a report."

# STRONG instruction:
"Search at LEAST 2-3 times with DIFFERENT queries.
 For example, if the topic is 'electric cars', search for:
 - 'electric car market trends'
 - 'electric car technology advances'
 - 'electric car challenges and future'"
```

### Mistake 2: Agent Does Not Save Notes

**Problem:** The agent searches and then tries to write the report from memory, forgetting details.

**Fix:** Tell the agent to save notes AFTER EVERY search.

```python
# Add this to your instruction:
"After EVERY search, you MUST use save_notes to record the important
 findings. Do NOT try to remember everything in your head."
```

### Mistake 3: Notes Not Clearing Between Research Sessions

**Problem:** You research "topic A", then "topic B", but the notes from topic A are still there.

**Fix:** Add a `clear_notes` tool and tell the agent to use it at the start.

```python
# In the instruction:
"STEP 1: Use clear_notes to start with a clean slate."
```

We already included this in the Agno version. For the ADK version, you can add:

```python
def clear_notes() -> dict:
    """Clear all research notes to start a new research session."""
    research_notes.clear()
    return {"status": "success", "message": "All notes cleared."}
```

### Mistake 4: Pydantic Model Too Complex

**Problem:** You define a Pydantic model with 20 fields, nested objects, and complex types. The agent gets confused and returns errors.

**Fix:** Start simple. Add complexity only when needed.

```python
# TOO COMPLEX for a beginner project:
class ResearchReport(BaseModel):
    topic: str
    summary: str
    methodology: str
    key_findings: List[Finding]      # Nested model!
    statistical_analysis: Statistics  # Another nested model!
    recommendations: List[str]
    limitations: List[str]
    appendix: Optional[Dict]

# JUST RIGHT:
class ResearchReport(BaseModel):
    topic: str
    summary: str
    key_findings: List[str]
    sources: List[str]
```

### Mistake 5: Not Handling Errors in the Run Loop

**Problem:** If the agent encounters an error (network issue, API limit), the entire program crashes.

**Fix:** Always wrap agent calls in try/except:

```python
try:
    response = agent.run(f"Research: {topic}")
    # process response...
except Exception as e:
    print(f"Error: {e}")
    print("Please try again.")
```

---

## 16.7 -- Exercises

### Exercise 1: Add a "Depth" Parameter

Let the user choose between a quick research and a deep research:

```
Research topic: electric cars
Depth (quick/deep): quick

# Quick: 1-2 searches, short report
# Deep: 4-5 searches, comprehensive report
```

**Hint:** You can modify the prompt based on the user's choice:

```python
if depth == "quick":
    prompt = f"Do a QUICK research on {topic}. Search 1-2 times. Keep the report brief."
elif depth == "deep":
    prompt = f"Do a DEEP research on {topic}. Search 4-5 times. Be very thorough."
```

### Exercise 2: Save the Report to a File

After the agent generates the report, save it to a file:

```python
# For the Agno version with structured output:
import json

# Save as JSON
with open(f"report_{topic.replace(' ', '_')}.json", "w") as f:
    json.dump(report.model_dump(), f, indent=2)

# Save as readable text
with open(f"report_{topic.replace(' ', '_')}.txt", "w") as f:
    f.write(f"Research Report: {report.topic}\n\n")
    f.write(f"Summary: {report.summary}\n\n")
    f.write("Key Findings:\n")
    for finding in report.key_findings:
        f.write(f"  - {finding}\n")
```

### Exercise 3: Compare Two Topics

Modify the agent to accept TWO topics and produce a comparison report:

```
Topic 1: solar energy
Topic 2: wind energy

Agent researches BOTH topics and then writes a comparison:
  - Similarities
  - Differences
  - Which is more promising and why
```

**Hint:** Create a new Pydantic model for comparison:

```python
class ComparisonReport(BaseModel):
    topic_1: str
    topic_2: str
    summary: str
    similarities: List[str]
    differences: List[str]
    conclusion: str
    sources: List[str]
```

### Exercise 4: Add a URL Reader Tool

Add a tool that can "read" a webpage and extract its content. This would let the agent not just search for pages but actually read them:

```python
import requests

def read_url(url: str) -> str:
    """
    Read the content of a webpage.

    Use this tool to read the full content of a webpage URL
    that you found during search. This gives you more detailed
    information than just the search snippet.

    Args:
        url: The full URL to read, like "https://example.com/article"

    Returns:
        str: The text content of the webpage.
    """
    try:
        response = requests.get(url, timeout=10)
        # In production, use a proper HTML parser like BeautifulSoup
        return response.text[:2000]  # First 2000 characters
    except Exception as e:
        return f"Could not read {url}: {str(e)}"
```

---

## 16.8 -- Lesson 16 Summary

```
+-----------------------------------------------------+
|          LESSON 16 -- KEY TAKEAWAYS                  |
|                                                      |
|  1. A Research Agent performs MULTI-STEP tasks:      |
|     Search -> Save Notes -> Search Again ->          |
|     Organize -> Write Report                         |
|                                                      |
|  2. The "Save Notes" tool gives the agent an         |
|     external memory -- it can accumulate findings    |
|     across multiple searches without forgetting.     |
|                                                      |
|  3. Detailed instructions are CRITICAL for complex   |
|     tasks. Break the process into numbered steps     |
|     so the agent knows exactly what to do.           |
|                                                      |
|  4. Pydantic structured output (Agno) forces the     |
|     agent to return data in a specific format.       |
|     This makes the output predictable and easy       |
|     for other programs to process.                   |
|                                                      |
|  5. Both ADK and Agno can build research agents.     |
|     ADK uses state via global variables. Agno adds   |
|     structured output via Pydantic response_model.   |
|                                                      |
|  6. This pattern (search + accumulate + summarize)   |
|     is used in REAL businesses for market research,  |
|     competitor analysis, and content creation.       |
|                                                      |
+-----------------------------------------------------+
```

---

> **Type NEXT to continue to Lesson 17: Project 3 -- Multi-Agent Systems**