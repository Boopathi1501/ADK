# Lesson 19: How Agents Are Used in Real Companies + Deployment

Welcome to Lesson 19! You have built agents, tested them, and created real projects. But here is the big question — **how do real companies actually use agents?** And how do you take YOUR agent from your laptop and make it available to users 24 hours a day, 7 days a week?

This lesson bridges the gap between "I built something cool on my computer" and "people around the world can use it."

---

## PART A — Real Company Use Cases

### Why This Matters

When you go to a job interview, the interviewer will not ask "can you run a Python script?" They will ask "how would you solve THIS business problem with an agent?" Knowing real-world use cases makes you 10x more valuable.

Think of it like learning to cook. Knowing recipes (code) is important, but knowing WHAT dish to make for WHICH occasion (business use case) is what makes you a chef, not just someone who follows instructions.

---

### 1. Customer Support Agents

**Real Examples:**
- **Klarna** (payments company) — Their AI agent handles 2/3 of all customer service chats. It resolves issues in under 2 minutes instead of the 11 minutes a human agent takes.
- **Intercom** — Their "Fin" agent answers customer questions by reading the company's help articles, then gives personalized answers.

**How it works:**

```
+---------------------+
|   Customer types:   |
|  "Where is my       |
|   order?"           |
+----------+----------+
           |
           v
+----------+----------+
|   AI Agent receives  |
|   the question       |
+----------+----------+
           |
           v
+----------+----------+
|   Agent uses TOOLS:  |
|   - Order database   |
|   - Shipping tracker |
|   - Return policy    |
+----------+----------+
           |
           v
+----------+----------+
|   Agent responds:    |
|  "Your order #4521   |
|   shipped yesterday. |
|   Tracking: XYZ123"  |
+----------------------+
```

**Why agents, not chatbots?** Old chatbots follow rigid scripts — "Press 1 for billing, Press 2 for shipping." Agents UNDERSTAND the question, LOOK UP the information, and RESPOND naturally. If the question is unusual, the agent can still figure it out instead of saying "I don't understand."

---

### 2. Code Assistants

**Real Examples:**
- **GitHub Copilot** — Suggests code as you type. It understands what you are trying to build and writes code for you.
- **Cursor** — An entire code editor powered by AI agents that can read your whole project, understand the architecture, and make changes across multiple files.

**How it works:**

```
+---------------------+
|  Developer writes:   |
|  "# function to      |
|   calculate tax"     |
+----------+----------+
           |
           v
+----------+----------+
|  AI Agent reads:     |
|  - The current file  |
|  - Other project     |
|    files for context |
|  - The comment       |
+----------+----------+
           |
           v
+----------+----------+
|  Agent generates:    |
|  def calculate_tax   |
|    (amount, rate):   |
|    return amount *   |
|      rate            |
+----------------------+
```

**Why agents here?** These are not simple autocomplete. They UNDERSTAND your entire project. If you have a variable called `tax_rate` defined 200 lines above, the agent knows about it and uses it. That is tool-use — the tool is "read the codebase."

---

### 3. Research and Analysis

**Real Examples:**
- **Financial firms** (like hedge funds) use agents to read thousands of earnings reports, news articles, and SEC filings, then summarize what matters.
- **Consulting firms** (like McKinsey, BCG) use agents to analyze industry data and generate draft reports.

**How it works:**

```
+---------------------------+
|  Analyst asks:             |
|  "What are the risks for   |
|   Tesla in Q3 2025?"       |
+-------------+-------------+
              |
              v
+-------------+-------------+
|  Agent uses MULTIPLE tools: |
|  1. Search financial news   |
|  2. Read SEC filings        |
|  3. Analyze stock data      |
|  4. Check competitor news   |
+-------------+-------------+
              |
              v
+-------------+-------------+
|  Agent produces:            |
|  - 5 key risks identified   |
|  - Sources cited            |
|  - Confidence levels        |
+-----------------------------+
```

**Why agents?** A human analyst might take 4 hours to read 50 documents. An agent does it in 2 minutes. The analyst then REVIEWS the agent's work instead of doing everything from scratch. This is called "human-in-the-loop."

---

### 4. Sales Automation

**Real Examples:**
- **Outreach agents** — Read a prospect's LinkedIn profile, their company website, and recent news, then draft a personalized email.
- **Lead scoring agents** — Analyze incoming leads and rank them by how likely they are to buy.

**How it works:**

```
+---------------------------+
|  New lead signs up:        |
|  "Jane, CTO at TechCorp"  |
+-------------+-------------+
              |
              v
+-------------+-------------+
|  Agent researches:          |
|  1. LinkedIn profile        |
|  2. TechCorp website        |
|  3. Recent TechCorp news    |
|  4. Similar past customers  |
+-------------+-------------+
              |
              v
+-------------+-------------+
|  Agent outputs:             |
|  - Lead score: 85/100       |
|  - Reason: "TechCorp just   |
|    raised funding, likely   |
|    expanding tech stack"    |
|  - Draft email: personalized|
+-----------------------------+
```

---

### 5. Internal Company Tools

**Real Examples:**
- **HR bots** — Employees ask "How many vacation days do I have left?" and the agent checks the HR system and responds.
- **IT helpdesk agents** — "My email is not working" triggers the agent to check the email server, reset the password if needed, and walk the employee through the fix.

**These are often the EASIEST agents to build** because the scope is limited (only company employees use them) and the data is well-structured (HR database, IT systems).

---

### Common Patterns: How Agents Are Integrated

Now that you know WHAT agents do, let us look at HOW companies plug them into their systems.

#### Pattern 1: Agent as an API Endpoint

This is the MOST COMMON pattern. Your agent sits behind a web API. A website, mobile app, or other service sends requests to it.

```
+------------------+         +------------------+         +------------------+
|                  |  HTTP   |                  |  calls  |                  |
|  Website / App   +-------->+  Agent API       +-------->+  LLM + Tools    |
|  (frontend)      |  POST   |  (FastAPI/Flask)  |         |  (Gemini, etc)  |
|                  +<--------+                  +<--------+                  |
|                  | response|                  | result  |                  |
+------------------+         +------------------+         +------------------+
```

**Real-life analogy:** Think of a restaurant. The customer (website) tells the waiter (API) what they want. The waiter goes to the kitchen (agent + LLM) and brings back the food (response). The customer never goes into the kitchen directly.

#### Pattern 2: Agent as a Chatbot Widget

A small chat window on a website. The user types a message, and the agent responds. This is what Intercom and Drift do.

```
+------------------------------------------+
|  Company Website                          |
|                                           |
|  [Content here...]                        |
|                                           |
|                    +--------------------+ |
|                    | Chat with us!      | |
|                    | __________________ | |
|                    | User: How do I     | |
|                    |  return an item?   | |
|                    |                    | |
|                    | Agent: Sure! Go to | |
|                    |  Orders > Select   | |
|                    |  item > Click      | |
|                    |  "Return"          | |
|                    +--------------------+ |
+------------------------------------------+
```

#### Pattern 3: Agent as a Background Worker

The agent runs on a schedule, not when a user asks. Think of it like a night security guard who checks things regularly.

```
+------------------+         +------------------+         +------------------+
|                  | trigger |                  | process |                  |
|  Scheduler       +-------->+  Agent Worker    +-------->+  Database /      |
|  (every hour)    |         |                  |         |  Email / Slack   |
|                  |         |  "Check for new  |         |                  |
|                  |         |   support tickets|         |  "Alert: 5 new   |
|                  |         |   and categorize"|         |   urgent tickets"|
+------------------+         +------------------+         +------------------+
```

**Examples:**
- Every morning, an agent reads all new customer reviews and creates a summary report.
- Every hour, an agent checks for new support tickets and categorizes them by urgency.
- Every night, an agent analyzes the day's sales data and sends a report to the team.

#### Pattern 4: Agent as Part of a Pipeline

The agent is ONE step in a larger data processing pipeline. Data flows through multiple stages, and the agent handles the "understanding" part.

```
+----------+     +----------+     +----------+     +----------+
|          |     |          |     |          |     |          |
| Raw Data +---->+ Clean    +---->+ AI Agent +---->+ Store    |
| (emails) |     | Data     |     | Analyze  |     | Results  |
|          |     | (remove  |     | & Classify|    | (database)|
|          |     |  spam)   |     |          |     |          |
+----------+     +----------+     +----------+     +----------+
```

**Example:** An insurance company receives thousands of claim emails daily. A pipeline cleans the data, then an agent reads each claim and classifies it as "approve," "review," or "deny," then stores the result in a database for human review.

---

## PART B — Deploying Your Agent

### What Does "Deployment" Mean?

Right now, when you run your agent, you type `python my_agent.py` on YOUR computer. When you close the terminal, the agent stops. Nobody else can use it.

**Deployment** means putting your agent on a server (a computer that is always on, connected to the internet) so that ANYONE can use it ANYTIME.

**Real-life analogy:** You baked a cake at home (development). Deployment is opening a bakery shop where anyone can walk in and buy a cake at any time (production).

```
BEFORE DEPLOYMENT:                    AFTER DEPLOYMENT:

+------------------+                  +------------------+
| Your Laptop      |                  | Cloud Server     |
| (you run agent)  |                  | (always running) |
|                  |                  |                  |
| Only YOU can     |                  | ANYONE can       |
| use it           |                  | use it           |
|                  |                  |                  |
| Stops when you   |                  | Runs 24/7/365    |
| close terminal   |                  |                  |
+------------------+                  +------------------+
```

---

### Option 1: Google Cloud Run (Best for ADK)

#### What is Cloud Run?

Google Cloud Run is a service that runs your code in the cloud. You give it your code inside a "container" (think of it as a box that has your code + everything it needs to run), and Google handles the rest — servers, scaling, uptime, everything.

**Real-life analogy:** Cloud Run is like a food truck parking lot. You bring your food truck (container), park it there, and the parking lot handles bringing customers to you. If no customers come, you do not pay. If 1000 customers come, the lot makes space.

#### Steps to Deploy on Cloud Run

**Step 1: Install Google Cloud CLI**

This is a tool that lets you talk to Google Cloud from your terminal.

```bash
# Download and install from: https://cloud.google.com/sdk/docs/install
# After installation, log in:
gcloud auth login

# Set your project:
gcloud config set project YOUR_PROJECT_ID
```

**Step 2: Create a Dockerfile**

A Dockerfile is a recipe that tells the computer how to package your agent. Think of it as packing instructions for a moving box — "put the books first, then the clothes, then tape it shut."

```dockerfile
# Start with a Python base image (like starting with a clean computer
# that already has Python installed)
FROM python:3.11-slim

# Set the working directory inside the container
# (like creating a folder to put all your files in)
WORKDIR /app

# Copy your requirements file first (the list of packages you need)
COPY requirements.txt .

# Install all the packages your agent needs
# (like installing apps on a new phone)
RUN pip install --no-cache-dir -r requirements.txt

# Copy ALL your agent code into the container
COPY . .

# Tell the container which port to listen on
# (like telling people which door to knock on)
EXPOSE 8080

# The command to run when the container starts
# (like the first thing to do when you turn on the computer)
CMD ["python", "main.py"]
```

**Step 3: Build and Push the Container**

```bash
# Build the container image (package everything into a box)
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/my-agent

# Deploy to Cloud Run (put the box on Google's servers)
gcloud run deploy my-agent \
  --image gcr.io/YOUR_PROJECT_ID/my-agent \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

After this command, Google gives you a URL like `https://my-agent-abc123.run.app`. Anyone who visits this URL can use your agent!

**ADK Built-in Support:** Google ADK has special commands that make Cloud Run deployment even easier:

```bash
# ADK provides a streamlined deployment command
adk deploy cloud_run \
  --project=YOUR_PROJECT_ID \
  --region=us-central1 \
  --service_name=my-agent-service
```

This single command handles the Dockerfile creation, building, and deployment for you.

---

### Option 2: FastAPI + Any Cloud (Works with ADK and Agno)

FastAPI is a Python web framework that turns your agent into a web server. Think of it as building a front door for your agent so people can send it messages over the internet.

**Why FastAPI?** It is fast, easy to learn, and works with any cloud provider. It is the most popular choice for serving Python-based AI.

#### Full Example with Agno

```python
# ============================================
# File: main.py
# A web server that serves your Agno agent
# ============================================

# FastAPI is the web framework — it handles incoming web requests
from fastapi import FastAPI

# Agent is the Agno agent class we have been using
from agno.agent import Agent

# Gemini is the AI model our agent will use
from agno.models.google import Gemini

# Pydantic helps us define what data the user should send
from pydantic import BaseModel

# os lets us read environment variables (for API keys)
import os

# --- Step 1: Create the FastAPI app ---
# This is like opening a restaurant — the app is the restaurant itself
app = FastAPI(
    title="Customer Support Agent",        # Name of your API
    description="AI agent for answering customer questions"  # What it does
)

# --- Step 2: Create the agent ---
# This is like hiring a chef for your restaurant
agent = Agent(
    model=Gemini(id="gemini-2.0-flash"),   # Which AI brain to use
    description="Customer support agent",   # What this agent does
    instructions=[
        "You are a helpful customer support agent.",
        "Be polite, clear, and concise.",
        "If you do not know something, say so honestly.",
    ],
)

# --- Step 3: Define what data the user sends ---
# This tells FastAPI: "The user will send a message field"
class ChatRequest(BaseModel):
    message: str   # The user's question, like "Where is my order?"

# --- Step 4: Create the endpoint ---
# This is like the restaurant's menu — it tells people what they can order
# POST /chat means: send a message to the /chat URL
@app.post("/chat")
async def chat(request: ChatRequest):
    """
    Receive a user message and return the agent's response.

    This function runs every time someone sends a POST request
    to your-server.com/chat
    """
    # Ask the agent to process the message
    response = agent.run(request.message)

    # Send back the agent's response
    return {
        "response": response.content,   # The agent's answer
        "status": "success"              # Everything went well
    }

# --- Step 5: Health check endpoint ---
# This is like checking if the restaurant is open
# Monitoring tools ping this to make sure the server is alive
@app.get("/health")
async def health():
    return {"status": "healthy"}
```

#### Full Example with Google ADK

```python
# ============================================
# File: main.py
# A web server that serves your ADK agent
# ============================================

from fastapi import FastAPI
from pydantic import BaseModel
from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

app = FastAPI(title="ADK Customer Support Agent")

# --- Create the ADK agent ---
agent = Agent(
    name="support_agent",
    model="gemini-2.0-flash",
    instruction="You are a helpful customer support agent. Be polite and clear.",
)

# --- Set up the runner (ADK needs a runner to execute agents) ---
session_service = InMemorySessionService()
runner = Runner(
    agent=agent,
    app_name="support_app",
    session_service=session_service,
)

class ChatRequest(BaseModel):
    message: str
    user_id: str = "default_user"   # Optional: track different users

@app.post("/chat")
async def chat(request: ChatRequest):
    """Handle incoming chat messages."""
    # Create or get a session for this user
    session = await session_service.create_session(
        app_name="support_app",
        user_id=request.user_id,
    )

    # Create the user message in ADK format
    user_message = types.Content(
        role="user",
        parts=[types.Part(text=request.message)]
    )

    # Run the agent and collect the response
    final_response = ""
    async for event in runner.run_async(
        user_id=request.user_id,
        session_id=session.id,
        new_message=user_message,
    ):
        if event.is_final_response():
            final_response = event.content.parts[0].text

    return {"response": final_response, "status": "success"}

@app.get("/health")
async def health():
    return {"status": "healthy"}
```

#### Running Locally First

Before deploying, always test locally:

```bash
# Install FastAPI and its server
pip install fastapi uvicorn

# Run the server on your computer
uvicorn main:app --host 0.0.0.0 --port 8080

# Now visit http://localhost:8080/docs to see your API
# FastAPI automatically creates a nice testing page!
```

#### Deploying to Various Cloud Providers

Once your FastAPI server works locally, deploy it to any cloud:

**Railway** (easiest for beginners):
```bash
# Install Railway CLI
npm install -g railway

# Login and deploy
railway login
railway init
railway up
```

**Render** (also very easy):
```
1. Push your code to GitHub
2. Go to render.com
3. Click "New Web Service"
4. Connect your GitHub repo
5. Set start command: uvicorn main:app --host 0.0.0.0 --port 8080
6. Click "Deploy"
```

---

### Option 3: Docker (Works Anywhere)

Docker is like a shipping container for your code. Just like a shipping container can be loaded onto any ship, train, or truck, a Docker container can run on any server.

#### Simple Dockerfile for Your Agent

```dockerfile
# Start with Python 3.11
FROM python:3.11-slim

# Set the working directory
WORKDIR /app

# Copy requirements and install them
# We do this FIRST so Docker can cache this step
# (If your code changes but requirements don't, it skips this step)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all your code
COPY . .

# Expose port 8080 (tell Docker which port the app uses)
EXPOSE 8080

# Start the server
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
```

#### Your requirements.txt

```
fastapi==0.115.0
uvicorn==0.30.0
agno==1.7.0
google-genai==1.0.0
```

#### Build and Run Commands

```bash
# Build the Docker image (package everything)
# Think of this as packing your suitcase
docker build -t my-agent .

# Run the container (start the server)
# Think of this as checking into a hotel with your suitcase
docker run -p 8080:8080 -e GOOGLE_API_KEY=your_key_here my-agent

# Now your agent is running at http://localhost:8080
```

#### Why Docker?

```
WITHOUT Docker:                     WITH Docker:

"It works on my machine"            "It works EVERYWHERE"

Different Python versions?          Same Python version always
Missing packages?                   All packages included
OS differences?                     Same OS always

+-----------+  +-----------+        +------------------------+
| Machine A |  | Machine B |        | Container              |
| Python 3.9|  | Python 3.12|       | Python 3.11            |
| Missing   |  | Different |        | All packages included  |
| packages  |  | OS        |        | Same environment       |
| IT BREAKS |  | IT BREAKS |        | IT WORKS EVERYWHERE    |
+-----------+  +-----------+        +------------------------+
```

---

### Option 4: Agent-as-a-Service Platforms

These platforms handle EVERYTHING for you — deployment, scaling, monitoring. You just provide your agent code.

#### Google Vertex AI Agent Builder

Google's managed platform for building and deploying agents.

```
What you do:                    What Google handles:

1. Define your agent            - Servers
2. Configure tools              - Scaling
3. Set up knowledge base        - Monitoring
4. Click "Deploy"               - Security
                                - Updates
                                - Uptime
```

**Best for:** Companies already using Google Cloud. Great integration with ADK.

#### Agno Cloud

Agno offers cloud hosting designed specifically for Agno agents, if available. Check the Agno documentation for the latest cloud deployment options.

**The trade-off:** These platforms are easier but more expensive and less flexible. DIY (Docker/FastAPI) is harder but cheaper and fully customizable.

---

### 3. Environment Variables in Production

**CRITICAL RULE: NEVER put API keys in your code!**

This is like never writing your ATM PIN on the back of your debit card. If someone sees your code (on GitHub, for example), they can steal your API key and run up charges on your account.

#### The WRONG Way (Never Do This)

```python
# BAD BAD BAD! Never do this!
agent = Agent(
    model=Gemini(
        id="gemini-2.0-flash",
        api_key="AIzaSyB_REAL_KEY_HERE_12345"   # DANGER!
    )
)
```

#### The RIGHT Way (Always Do This)

```python
import os

# Read the API key from an environment variable
# The key is stored OUTSIDE your code, in the server's settings
api_key = os.environ.get("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY environment variable is not set!")

agent = Agent(
    model=Gemini(
        id="gemini-2.0-flash",
        api_key=api_key   # Key comes from environment, not from code
    )
)
```

#### How to Set Environment Variables

**Locally (for testing):**
```bash
# Create a .env file (add this to .gitignore so it never gets uploaded!)
echo "GOOGLE_API_KEY=your_key_here" > .env

# Use python-dotenv to load it
pip install python-dotenv
```

```python
from dotenv import load_dotenv
load_dotenv()   # This reads the .env file and sets the variables
```

**On Cloud Run:**
```bash
gcloud run deploy my-agent \
  --set-env-vars="GOOGLE_API_KEY=your_key_here"
```

**On Railway/Render:**
```
Go to your project settings > Environment Variables > Add your key
```

**In Docker:**
```bash
docker run -e GOOGLE_API_KEY=your_key_here my-agent
```

---

### 4. HTTPS and Authentication Basics

#### HTTPS — Encrypting Communication

When users talk to your agent, the messages travel over the internet. Without encryption, anyone can read them (like sending a postcard — the mailman can read it). HTTPS encrypts the messages (like putting the postcard in a sealed envelope).

```
HTTP (not secure):              HTTPS (secure):

User ----"my password"----> Server    User ----"a8f3k2x9..."----> Server
         (anyone can read!)                    (encrypted, safe!)
```

**Good news:** Most cloud platforms (Cloud Run, Railway, Render) give you HTTPS automatically. You do not need to set it up yourself.

#### Authentication — Who Can Use Your Agent?

You probably do not want the entire world using your agent for free (API calls cost money!). Authentication means checking WHO is making a request.

**Simple API Key Authentication:**

```python
from fastapi import FastAPI, Header, HTTPException

app = FastAPI()

# A simple list of valid API keys
# In production, store these in a database
VALID_API_KEYS = {"key_abc123", "key_def456"}

@app.post("/chat")
async def chat(
    request: ChatRequest,
    x_api_key: str = Header(...)   # Require an API key in the header
):
    # Check if the provided key is valid
    if x_api_key not in VALID_API_KEYS:
        raise HTTPException(
            status_code=401,   # 401 means "not authorized"
            detail="Invalid API key"
        )

    # If we get here, the key is valid — process the request
    response = agent.run(request.message)
    return {"response": response.content}
```

**How users call your authenticated API:**

```bash
# The user must include their API key in the request header
curl -X POST "https://your-agent.com/chat" \
  -H "X-API-Key: key_abc123" \
  -H "Content-Type: application/json" \
  -d '{"message": "What is your return policy?"}'
```

---

### 5. Cost Considerations

Every time your agent answers a question, it calls an LLM (like Gemini). Every LLM call costs money. You need to think about this BEFORE deployment, not after you get a surprise bill.

#### Understanding the Costs

```
+---------------------------------------------------+
|  COST BREAKDOWN PER REQUEST                        |
+---------------------------------------------------+
|                                                   |
|  1. Input tokens (user's question)     ~$0.001    |
|  2. Output tokens (agent's answer)     ~$0.002    |
|  3. Tool calls (if agent uses tools)   ~$0.001    |
|  4. Server cost (Cloud Run, etc.)      ~$0.0001   |
|                                                   |
|  TOTAL per request: roughly $0.002 - $0.01        |
|                                                   |
|  100 requests/day  = $0.20 - $1.00/day            |
|  1000 requests/day = $2.00 - $10.00/day           |
|  10000 requests/day = $20.00 - $100.00/day        |
+---------------------------------------------------+
```

*Note: Costs vary by model. Flash models are cheaper. Pro models cost more. Check current pricing on the provider's website.*

#### How to Control Costs

```python
# 1. Use cheaper models for simple tasks
simple_agent = Agent(model=Gemini(id="gemini-2.0-flash"))   # Cheaper
complex_agent = Agent(model=Gemini(id="gemini-2.5-pro"))    # Expensive

# 2. Cache common responses
from functools import lru_cache

@lru_cache(maxsize=100)   # Remember the last 100 unique answers
def get_cached_response(message: str) -> str:
    response = agent.run(message)
    return response.content

# 3. Set usage limits per user
user_request_count = {}
MAX_REQUESTS_PER_DAY = 50

def check_rate_limit(user_id: str) -> bool:
    count = user_request_count.get(user_id, 0)
    if count >= MAX_REQUESTS_PER_DAY:
        return False   # User has exceeded their daily limit
    user_request_count[user_id] = count + 1
    return True
```

---

## Summary

```
+==================================================================+
|                    LESSON 19 SUMMARY                              |
+==================================================================+
|                                                                  |
|  REAL-WORLD USE CASES:                                           |
|  - Customer support (most common — Klarna, Intercom)             |
|  - Code assistants (GitHub Copilot, Cursor)                      |
|  - Research/analysis (financial firms, consulting)                |
|  - Sales automation (outreach, lead scoring)                     |
|  - Internal tools (HR bots, IT helpdesk)                         |
|                                                                  |
|  COMMON PATTERNS:                                                |
|  - Agent as API endpoint (most common)                           |
|  - Agent as chatbot widget (on websites)                         |
|  - Agent as background worker (scheduled tasks)                  |
|  - Agent as pipeline step (data processing)                      |
|                                                                  |
|  DEPLOYMENT OPTIONS:                                             |
|  1. Google Cloud Run (best for ADK, built-in support)            |
|  2. FastAPI + any cloud (most flexible, works everywhere)        |
|  3. Docker (package once, run anywhere)                          |
|  4. Agent-as-a-Service (easiest, but less control)               |
|                                                                  |
|  KEY RULES:                                                      |
|  - NEVER hardcode API keys — use environment variables           |
|  - ALWAYS use HTTPS (cloud platforms do this for you)            |
|  - Add authentication to control who uses your agent             |
|  - Track costs — every API call costs money                      |
|  - Test locally before deploying to the cloud                    |
|                                                                  |
+==================================================================+
```

**Type NEXT to continue to Lesson 20**
