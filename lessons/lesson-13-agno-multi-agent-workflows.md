# Lesson 13: Agno — Multi-Agent Teams and Workflows

> **Course:** Google ADK & Agno — From Zero to Production
> **Part:** 3 — Agno Framework Deep Dive
> **Difficulty:** Beginner
> **Previous:** [Lesson 12](lesson-12.md)

---

## 13.1 — PART A: Why Multi-Agent?

### The Hospital Analogy

Imagine you walk into a **hospital**.

You don't see ONE person doing everything. You see:

- A **receptionist** who checks you in
- A **nurse** who takes your temperature and blood pressure
- A **doctor** who diagnoses what's wrong
- A **pharmacist** who gives you the right medicine
- A **billing person** who handles your payment

Each person is an **expert** in their specific area. The receptionist doesn't prescribe medicine. The doctor doesn't handle billing. They **work as a team**, and each one focuses on what they do best.

**AI agents work the same way.**

---

### Why Can't One Agent Do Everything?

You COULD build one giant agent with 50 tools and a massive instruction set. But here's what happens:

| One Giant Agent (Bad)                      | Multiple Specialized Agents (Good)          |
|--------------------------------------------|---------------------------------------------|
| Has too many tools — gets confused          | Each agent has only the tools it needs       |
| Instructions are long and contradictory     | Each agent has clear, focused instructions   |
| Hard to debug — what went wrong?            | Easy to debug — which agent failed?          |
| Slow — processes everything every time      | Fast — only the right agent works on a task  |
| Hard to improve — changing one thing breaks another | Easy to improve — update one agent at a time |

### The Key Idea

> **Multi-agent = Multiple specialized agents working together as a team.**
> Each agent is great at ONE thing. Together, they can handle complex tasks.

Think of it like a football team. You have a goalkeeper, defenders, midfielders, and strikers. Each player has a role. The team wins because they COORDINATE, not because one player does everything.

```
+-----------------------------------------------------------+
|                    MULTI-AGENT SYSTEM                      |
|                                                            |
|  +------------+   +------------+   +------------+          |
|  | Researcher |   |   Writer   |   |   Editor   |          |
|  |   Agent    |   |   Agent    |   |   Agent    |          |
|  | (Searches  |   | (Writes    |   | (Reviews   |          |
|  |  the web)  |   |  content)  |   |  quality)  |          |
|  +------+-----+   +------+-----+   +------+-----+          |
|         |                |                |                 |
|         +--------+-------+-------+--------+                 |
|                  |               |                          |
|                  v               v                          |
|            +---------------------------+                    |
|            |       TEAM LEADER         |                    |
|            | (Coordinates everything)  |                    |
|            +---------------------------+                    |
|                                                            |
+-----------------------------------------------------------+
```

---

## 13.2 — PART B: Agent Teams in Agno

### What is a Team?

In Agno, a **Team** is a group of agents that work together. Think of it like a department at a company:

- The **team** has a name (like "Content Team")
- The team has **members** (individual agents)
- The team has a **leader** (a model that coordinates the members)
- The team has a **mode** (HOW the members work together)

Let's build a real example step by step.

---

### Example: A Content Creation Team

Imagine you're building a system that writes blog posts. You need three specialists:

1. A **Researcher** who finds accurate information
2. A **Writer** who turns research into a great blog post
3. An **Editor** who polishes the final result

Here's how to build this in Agno:

```python
from agno.agent import Agent
from agno.models.google import Gemini
from agno.team import Team
from agno.tools.duckduckgo import DuckDuckGoTools

# --- AGENT 1: The Researcher ---
# This agent's job is ONLY to search and find information.
# It has the DuckDuckGo search tool so it can actually search the web.
researcher = Agent(
    name="Researcher",
    model=Gemini(id="gemini-2.0-flash"),
    role="Research Agent",
    description="You are a research specialist.",
    instructions=[
        "Search the web for accurate information.",
        "Provide detailed findings with sources.",
    ],
    tools=[DuckDuckGoTools()],
)

# --- AGENT 2: The Writer ---
# This agent's job is ONLY to write content.
# Notice it has NO tools — it only uses the research it receives.
writer = Agent(
    name="Writer",
    model=Gemini(id="gemini-2.0-flash"),
    role="Writer Agent",
    description="You are a skilled content writer.",
    instructions=[
        "Write clear, engaging content based on research provided.",
        "Use simple language.",
    ],
)

# --- AGENT 3: The Editor ---
# This agent's job is ONLY to review and improve content.
# It checks grammar, clarity, and accuracy.
editor = Agent(
    name="Editor",
    model=Gemini(id="gemini-2.0-flash"),
    role="Editor Agent",
    description="You are a careful editor.",
    instructions=[
        "Review content for clarity, grammar, and accuracy.",
        "Suggest improvements.",
    ],
)

# --- THE TEAM ---
# This brings all three agents together under one team leader.
# The team leader coordinates who does what and in what order.
content_team = Team(
    name="Content Team",
    mode="coordinate",
    members=[researcher, writer, editor],
    model=Gemini(id="gemini-2.0-flash"),
    instructions=[
        "First, ask the Researcher to find information on the topic.",
        "Then, ask the Writer to create content based on the research.",
        "Finally, ask the Editor to review and polish the content.",
    ],
    markdown=True,
    show_tool_calls=True,
)

# --- RUN THE TEAM ---
# You give the team ONE task, and it handles the entire workflow.
content_team.print_response(
    "Write a blog post about the benefits of AI agents in business"
)
```

### What Each Part Does

Let's break down every important piece:

**Each Agent:**

| Parameter       | What It Does                                                                   |
|-----------------|-------------------------------------------------------------------------------|
| `name`          | A unique name so the team leader can call on this agent                        |
| `model`         | The AI brain this agent uses (Gemini 2.0 Flash here)                          |
| `role`          | A short label describing what this agent does                                 |
| `description`   | A longer description the team leader reads to understand this agent's skills  |
| `instructions`  | Specific rules for how this agent should behave                               |
| `tools`         | What tools this agent can use (only the Researcher has search tools)          |

**The Team:**

| Parameter         | What It Does                                                                 |
|-------------------|-----------------------------------------------------------------------------|
| `name`            | The team's name                                                              |
| `mode`            | HOW the team works together (more on this below)                             |
| `members`         | The list of agents in this team                                              |
| `model`           | The AI model the team LEADER uses to coordinate                              |
| `instructions`    | Tells the team leader the WORKFLOW — what order to use the agents            |
| `markdown`        | Output the final result in markdown format                                   |
| `show_tool_calls` | Show which tools are being called (helpful for debugging)                    |

---

### How the Flow Works

Here is exactly what happens when you run `content_team.print_response(...)`:

```
Step 1: YOU give the task to the TEAM
   |
   v
Step 2: TEAM LEADER reads the task
   |    "Write a blog post about AI agents in business"
   |
   v
Step 3: TEAM LEADER reads its instructions and decides:
   |    "First, I should ask the Researcher."
   |
   v
Step 4: RESEARCHER receives the task
   |    -> Uses DuckDuckGo to search the web
   |    -> Finds articles, statistics, and examples
   |    -> Returns the research findings
   |
   v
Step 5: TEAM LEADER receives the research
   |    "Good. Now I should ask the Writer."
   |
   v
Step 6: WRITER receives the research
   |    -> Reads the findings
   |    -> Writes a clear, engaging blog post
   |    -> Returns the draft
   |
   v
Step 7: TEAM LEADER receives the draft
   |    "Good. Now I should ask the Editor."
   |
   v
Step 8: EDITOR receives the draft
   |    -> Reviews grammar, clarity, accuracy
   |    -> Makes improvements
   |    -> Returns the polished version
   |
   v
Step 9: TEAM LEADER receives the final version
   |    -> Returns it to YOU as the final answer
   v
DONE!
```

**Notice:** You gave ONE instruction ("Write a blog post about..."), but THREE agents worked together to produce the result. That's the power of multi-agent teams!

---

## 13.3 — PART C: Team Modes

The `mode` parameter in a Team is very important. It controls HOW the agents work together.

Agno has three main modes:

---

### Mode 1: `coordinate` (The Project Manager)

```python
team = Team(
    mode="coordinate",
    ...
)
```

**Analogy:** A project manager who assigns tasks to team members one by one.

**How it works:**
- The team leader looks at the task
- It decides WHICH agent should work on it first
- It sends the task to that agent
- It gets the result back
- It decides what to do next
- It keeps going until the task is complete

**When to use:**
- When the task has multiple steps
- When the order of steps matters
- When one agent's output is needed by the next agent

**Example:** Content creation (research first, then write, then edit)

```
+-------------+     +-----------+     +--------+     +--------+
| Team Leader | --> | Researcher| --> | Writer | --> | Editor |
| (Decides    |     | (Step 1)  |     |(Step 2)|     |(Step 3)|
|  the order) |     +-----------+     +--------+     +--------+
+-------------+
```

---

### Mode 2: `route` (The Receptionist)

```python
team = Team(
    mode="route",
    ...
)
```

**Analogy:** A receptionist at a hospital. You tell them your problem, and they send you to the RIGHT doctor. You don't see ALL the doctors — just the one you need.

**How it works:**
- The team leader looks at the task
- It picks the ONE agent best suited to handle it
- It sends the task to just that agent
- That agent's response is the final answer

**When to use:**
- When different tasks need different experts
- When only ONE agent needs to handle each request
- When you're building a customer-facing system with many capabilities

**Example:** A helpdesk where some questions are about billing, some about technical issues, some about returns.

```
                        +----> Billing Agent (for payment questions)
                        |
User Question --> Team -+----> Tech Agent (for technical issues)
                        |
                        +----> Returns Agent (for return requests)
```

```python
billing_agent = Agent(
    name="Billing",
    description="Handles payment and invoice questions.",
    ...
)

tech_agent = Agent(
    name="TechSupport",
    description="Handles technical issues and troubleshooting.",
    ...
)

returns_agent = Agent(
    name="Returns",
    description="Handles product returns and refunds.",
    ...
)

helpdesk = Team(
    name="Helpdesk",
    mode="route",
    members=[billing_agent, tech_agent, returns_agent],
    model=Gemini(id="gemini-2.0-flash"),
)

# The team leader reads the question and sends it to the right agent
helpdesk.print_response("I was charged twice for my last order")
# -> Routes to Billing Agent
```

---

### Mode 3: `collaborate` (The Brainstorm)

```python
team = Team(
    mode="collaborate",
    ...
)
```

**Analogy:** A brainstorming meeting. Everyone in the room shares their ideas, and the team leader combines them into the best answer.

**How it works:**
- The team leader sends the task to ALL agents
- Every agent gives their response
- The team leader combines all the responses into one final answer

**When to use:**
- When you want multiple perspectives on the same question
- When there's no single "right" answer
- When diversity of thought is valuable

**Example:** Getting investment advice from multiple financial analysts.

```
                      +---> Conservative Analyst (low risk advice)
                      |
Investment Question --+---> Growth Analyst (high growth advice)
                      |
                      +---> Tech Analyst (technology sector advice)
                      |
                      v
              Team Leader combines all advice
              into a balanced recommendation
```

---

### Quick Comparison Table

```
+-------------+--------------------+-------------------+-------------------+
|             |     COORDINATE     |       ROUTE       |    COLLABORATE    |
+-------------+--------------------+-------------------+-------------------+
| How it      | Leader assigns     | Leader picks the  | Leader sends to   |
| works       | tasks step by step | best agent        | ALL agents        |
+-------------+--------------------+-------------------+-------------------+
| # of agents | Multiple agents    | Only ONE agent    | ALL agents        |
| that work   | work in sequence   | handles the task  | work at once      |
+-------------+--------------------+-------------------+-------------------+
| Best for    | Multi-step tasks   | Routing to the    | Getting multiple  |
|             | with a clear order | right specialist   | perspectives      |
+-------------+--------------------+-------------------+-------------------+
| Analogy     | Project Manager    | Receptionist      | Brainstorm        |
|             |                    |                   | meeting           |
+-------------+--------------------+-------------------+-------------------+
| Example     | Research -> Write  | Send billing Q to | Ask all analysts  |
|             | -> Edit            | billing agent      | for investment    |
|             |                    |                   | advice            |
+-------------+--------------------+-------------------+-------------------+
```

---

## 13.4 — PART D: Workflows

### What is a Workflow?

A **workflow** is a defined sequence of steps that you control. Unlike a team where the AI leader decides the order, in a workflow, YOU define the exact steps.

**Analogy:** Think of a workflow like a recipe.

- A **recipe** says: "Step 1: Chop onions. Step 2: Heat oil. Step 3: Fry onions. Step 4: Add spices."
- You follow the steps in ORDER. You don't skip Step 2 and go straight to Step 3.

A **team** (with `coordinate` mode) is more like telling a chef: "Make me biryani." The chef figures out the steps on their own.

---

### When to Use Workflows vs Teams

| Use Workflows When...                        | Use Teams When...                            |
|----------------------------------------------|----------------------------------------------|
| You know the EXACT steps in advance           | You want the AI to figure out the steps      |
| The steps are always the same                 | Different tasks might need different steps    |
| You need full control over the flow           | You want flexibility and adaptability         |
| You want deterministic (predictable) behavior | You're okay with the AI making decisions     |
| You need to handle errors at each step        | You trust the team leader to manage errors   |

---

### Simple Workflow Concept

Here's the idea behind a workflow. You run agents one at a time, in a fixed order, and pass results from one to the next:

```python
from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools

# Step 1: Create the specialized agents
researcher = Agent(
    name="Researcher",
    model=Gemini(id="gemini-2.0-flash"),
    instructions=["Search the web and return detailed findings."],
    tools=[DuckDuckGoTools()],
)

writer = Agent(
    name="Writer",
    model=Gemini(id="gemini-2.0-flash"),
    instructions=["Write a blog post based on the information provided."],
)

editor = Agent(
    name="Editor",
    model=Gemini(id="gemini-2.0-flash"),
    instructions=["Review and improve the blog post for clarity and grammar."],
)

# Step 2: Run the workflow manually — YOU control the order
topic = "Benefits of AI agents in business"

# Step 2a: Researcher searches the web
research_response = researcher.run(f"Research this topic: {topic}")
research_text = research_response.content

# Step 2b: Writer creates content using the research
writer_response = writer.run(
    f"Write a blog post about '{topic}' using this research:\n\n{research_text}"
)
draft_text = writer_response.content

# Step 2c: Editor reviews and polishes
editor_response = editor.run(
    f"Edit and improve this blog post:\n\n{draft_text}"
)
final_text = editor_response.content

# Step 3: Print the final result
print(final_text)
```

### What Each Part Does

Let's understand the key lines:

```python
research_response = researcher.run(f"Research this topic: {topic}")
```
- `researcher.run(...)` — This sends a message to the researcher agent and gets back a response.
- We use `.run()` instead of `.print_response()` because we need to capture the result and pass it to the next agent.

```python
research_text = research_response.content
```
- `.content` — This extracts just the text from the response so we can use it in the next step.

```python
writer_response = writer.run(
    f"Write a blog post about '{topic}' using this research:\n\n{research_text}"
)
```
- Here we pass the Researcher's output INTO the Writer's prompt. The Writer doesn't search — it uses what the Researcher found.

---

### Workflow vs Team — Side by Side

```
WORKFLOW (You control the flow):

   You --> Researcher --> You --> Writer --> You --> Editor --> You --> Done

   YOU manually pass results between agents.
   YOU decide the order.
   YOU handle any errors.

TEAM (Team leader controls the flow):

   You --> Team Leader --> Researcher --> Team Leader --> Writer
          --> Team Leader --> Editor --> Team Leader --> You --> Done

   The TEAM LEADER automatically passes results between agents.
   The TEAM LEADER decides the order.
   The TEAM LEADER handles coordination.
```

**Which is better?**

Neither. They're for different situations:

- **Workflows** give you MORE CONTROL but require more code
- **Teams** give you LESS CODE but the AI makes the coordination decisions

For beginners, **teams** are easier to start with. As you build more complex systems, you'll often need **workflows** for parts that require precise control.

---

## 13.5 — Putting It All Together

Here's a mental map of everything we learned:

```
                     MULTI-AGENT SYSTEMS IN AGNO
                     ===========================

   +------------------+                +------------------+
   |      TEAMS       |                |    WORKFLOWS     |
   |                  |                |                  |
   | AI leader        |                | YOU control      |
   | controls the     |                | the flow         |
   | flow             |                |                  |
   +--------+---------+                +--------+---------+
            |                                   |
    +-------+-------+                  +--------+---------+
    |       |       |                  |                  |
    v       v       v                  v                  v
 Coord.  Route  Collab.          Fixed Steps       Manual Passing
 (PM)    (Recep) (Brain-         (Recipe)          (You glue agents
          -tion)  storm)                            together)
```

---

## 13.6 — Lesson 13 Summary

```
+--------------------------------------------------------------+
|               LESSON 13 — KEY TAKEAWAYS                      |
|                                                              |
|  1. Multi-agent = multiple specialized agents working        |
|     as a team. Like a hospital with different specialists.   |
|                                                              |
|  2. In Agno, a TEAM groups agents together with a leader     |
|     who coordinates them.                                    |
|                                                              |
|  3. Three team MODES:                                        |
|     - coordinate: Leader manages step by step (PM)           |
|     - route: Leader sends to the best agent (receptionist)   |
|     - collaborate: All agents work together (brainstorm)     |
|                                                              |
|  4. WORKFLOWS let YOU control the exact order of steps.      |
|     You manually pass results from one agent to the next.    |
|                                                              |
|  5. Use TEAMS when you want AI to manage coordination.       |
|     Use WORKFLOWS when you need precise control.             |
|                                                              |
+--------------------------------------------------------------+
```

---

> **Type NEXT to continue to Lesson 14: Agno — Error Handling and Performance Tips**
