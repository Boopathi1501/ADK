# Lesson 6: Installing Google ADK and Project Setup

> **Course:** Google ADK & Agno — From Zero to Production
> **Part:** 2 — Google ADK
> **Difficulty:** Beginner
> **Previous:** [Lesson 5 — What is Google ADK?](lesson-05-what-is-google-adk.md)

---

## 6.1 — What We'll Do in This Lesson

Before we can build our first agent, we need to set up our workspace. Think of it like setting up a kitchen before you cook — you need the stove, utensils, and ingredients ready.

By the end of this lesson, you will have:

1. Python installed and verified
2. Google ADK installed
3. A Google API key (your "password" to use Gemini)
4. A properly structured project folder
5. Everything verified and working

Let's go step by step.

---

## 6.2 — Prerequisites (What You Need Before Starting)

Here's what you need before installing ADK:

### 1. Python 3.9 or higher

ADK is a Python framework, so you need Python installed. Version 3.9 or newer.

**How to check if Python is installed:**

Open your terminal (Command Prompt on Windows, Terminal on Mac/Linux) and type:

```
python --version
```

You should see something like:

```
Python 3.11.5
```

If the number is 3.9 or higher, you're good! If not, or if you get an error, download Python from [https://python.org](https://python.org).

> **Why 3.9+?** ADK uses modern Python features (like type hints and newer syntax) that only work in version 3.9 and above. Using an older version will cause errors.

### 2. pip (Python Package Manager)

`pip` is a tool that installs Python packages (libraries) from the internet. It comes with Python automatically.

**How to check:**

```
pip --version
```

You should see something like:

```
pip 23.2.1 from /usr/lib/python3.11/site-packages (python 3.11)
```

> **What is pip?** Think of pip like an "app store" for Python. When you want to add a new feature (like Google ADK), you tell pip to download and install it. Just like installing an app on your phone.

### 3. A Google Account

You need a Google account (Gmail) to get an API key. If you have Gmail, you already have this.

### 4. A Code Editor

You'll need somewhere to write code. We recommend:
- **VS Code** (free, popular, great for beginners) — [https://code.visualstudio.com](https://code.visualstudio.com)
- Any text editor works (even Notepad), but VS Code makes life much easier

---

## 6.3 — Step 1: Install Google ADK

This is the easiest part. One command:

```
pip install google-adk
```

**What this command does:**

```
pip              --> The package installer ("app store")
install          --> The action (download and set up)
google-adk       --> The package name (Google's Agent Development Kit)
```

When you run this, pip will:
1. Go to PyPI (Python Package Index — the "app store" website)
2. Download google-adk and ALL its dependencies (other packages ADK needs)
3. Install everything on your computer

**You'll see something like:**

```
Collecting google-adk
  Downloading google_adk-1.x.x-py3-none-any.whl (xxx kB)
Collecting google-genai>=1.x.x
  Downloading google_genai-1.x.x-py3-none-any.whl (xxx kB)
...
Successfully installed google-adk-1.x.x google-genai-1.x.x ...
```

> **What are dependencies?** ADK doesn't work alone. It needs other packages to function — like `google-genai` (to talk to Gemini), `pydantic` (for data validation), etc. pip automatically installs all of these for you.

### Optional: Use a Virtual Environment (Recommended)

A virtual environment is like a "separate room" for your project. It keeps your project's packages separate from other projects.

**Why use one?** Imagine you have two projects:
- Project A needs version 1.0 of a library
- Project B needs version 2.0 of the same library

Without virtual environments, they'd conflict. With virtual environments, each project has its own "room" with its own versions.

**How to create one:**

```
# Step 1: Create a virtual environment named "venv"
python -m venv venv

# Step 2: Activate it
# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate

# Step 3: Now install ADK inside this environment
pip install google-adk
```

When activated, you'll see `(venv)` at the start of your terminal line. This means you're "inside" the virtual environment.

---

## 6.4 — Step 2: Get Your Google API Key

### What is an API Key?

> **An API key is like a PASSWORD that lets your code talk to Google's AI.**

When your agent needs to use Gemini (the AI brain), it sends a request to Google's servers. Google needs to know WHO is making the request. The API key is how Google identifies you.

**Analogy**: Think of an API key like a **library card**. The library (Google) has books (AI models). You can't just walk in and take books — you need to show your library card (API key) first. The library tracks which books you borrow (API usage) using your card.

### Why Do We Need One?

- Google needs to **track usage** (how many requests you make)
- Google offers a **free tier** (a certain number of requests per day at no cost)
- It prevents **abuse** (someone making millions of requests without permission)

### How to Get Your API Key (Step by Step)

**Step 1:** Open your browser and go to:

```
https://aistudio.google.com/apikey
```

**Step 2:** Sign in with your Google account (Gmail) if you're not already signed in.

**Step 3:** You'll see a page called "API Keys". Click the button that says **"Create API Key"**.

**Step 4:** Google will ask you to select or create a Google Cloud project. If this is your first time:
- Click **"Create API key in new project"**
- Google will create a project for you automatically

**Step 5:** Your API key will appear on screen. It looks something like this:

```
AIzaSyD-EXAMPLE-KEY-NOT-REAL-1234567890abc
```

**Step 6:** **COPY this key and save it somewhere safe.** You'll need it in the next step.

### IMPORTANT: Keep Your API Key SECRET

```
+-----------------------------------------------------------+
|                    !! WARNING !!                            |
|                                                            |
|  Your API key is like a password. NEVER:                   |
|                                                            |
|  - Share it publicly (on GitHub, forums, social media)     |
|  - Put it directly in your code (someone might see it)     |
|  - Send it in a chat message to anyone                     |
|                                                            |
|  If someone gets your key, they can use YOUR quota,        |
|  and you could be charged for their usage.                 |
|                                                            |
|  Instead, we'll store it safely in a .env file (next step) |
+-----------------------------------------------------------+
```

---

## 6.5 — Step 3: Set Up Environment Variables

### What Are Environment Variables?

> **Environment variables are SECRET settings that your program can read, but that aren't written directly in your code.**

**Analogy**: Imagine you're an actor in a play. The script (your code) says "Call the secret phone number." But the actual phone number isn't written in the script — it's on a private note (environment variable) that only you can see. If someone reads the script, they can't see the phone number.

### Why Use Them?

1. **Security**: Your API key stays out of your code. If you share your code (on GitHub), the key stays hidden.
2. **Flexibility**: You can change the key without changing your code.
3. **Best Practice**: Every professional developer uses environment variables for secrets. It's the standard way.

### Creating a .env File

A `.env` file is a simple text file that stores environment variables. Here's how to create one:

**Step 1:** In your project folder (we'll create this in the next section), create a file called `.env`

> **Note**: The filename starts with a dot (`.env`, not `env`). On some systems, files starting with a dot are hidden. That's intentional — it helps keep your secrets out of sight.

**Step 2:** Add these two lines to the file:

```
GOOGLE_GENAI_USE_VERTEXAI=FALSE
GOOGLE_API_KEY=your_actual_api_key_here
```

**Let's understand each line:**

```
GOOGLE_GENAI_USE_VERTEXAI=FALSE
```
- **What it means**: "Don't use Vertex AI for connecting to Gemini."
- **Why we set it to FALSE**: There are TWO ways to access Gemini:
  - **Google AI Studio** (simple, free tier, good for learning) <-- We use this
  - **Vertex AI** (enterprise, more features, requires billing setup)
- Since we're beginners, we use Google AI Studio. Setting this to FALSE tells ADK: "Use the simple way."

```
GOOGLE_API_KEY=your_actual_api_key_here
```
- **What it means**: "Here's my API key for Google AI Studio."
- **Replace** `your_actual_api_key_here` with the REAL key you got in Step 2.
- **Example**: `GOOGLE_API_KEY=AIzaSyD-EXAMPLE-KEY-NOT-REAL-1234567890abc`

### Your .env File Should Look Like This:

```
GOOGLE_GENAI_USE_VERTEXAI=FALSE
GOOGLE_API_KEY=AIzaSyD-your-real-key-goes-here
```

> **IMPORTANT**: No spaces around the `=` sign. No quotes around the values. Just `KEY=VALUE`.

---

## 6.6 — Step 4: Create Your Project Folder Structure

ADK expects your project to be organized in a specific way. Let's understand WHY and then create it.

### The Required Folder Structure

```
my_project/                  <-- Your project's root folder (any name you want)
|
+-- my_agent/                <-- A folder for your agent (this is a Python package)
|   |
|   +-- __init__.py          <-- Tells Python "this folder is a package"
|   |
|   +-- agent.py             <-- Your main agent code lives here
|   |
|   +-- .env                 <-- Your API key and secret settings
```

### Let's Understand Each File and Folder

### 1. `my_project/` — The Root Folder

This is just a regular folder that holds everything. You can name it anything you want — `my_project`, `weather_bot`, `customer_support`, whatever makes sense for your project.

```
Think of it like a HOUSE. Everything related to your project lives inside.
```

### 2. `my_agent/` — The Agent Package Folder

This folder holds all the code for ONE agent. It needs to be a **Python package** (a special folder that Python can import).

```
Think of it like a ROOM inside the house. Each agent gets its own room.
```

> **Why a separate folder?** Because later, you might have MULTIPLE agents in one project. Each agent gets its own folder:
> ```
> my_project/
> +-- weather_agent/
> +-- support_agent/
> +-- research_agent/
> ```

### 3. `__init__.py` — The Package Marker

This file tells Python: "Hey, this folder is not just a regular folder — it's a Python package that can be imported."

**What goes inside?** For ADK, it imports your agent so ADK can find it:

```python
from . import agent
```

**Let's break this line down:**

```
from .          -->  "From THIS folder (my_agent/)"
import agent    -->  "Import the agent module (agent.py file)"
```

**Why is this needed?**

Without this file, Python would not know that the `my_agent` folder contains importable code. It would just treat it as a normal folder with random files.

```
Think of __init__.py like a NAMEPLATE on the room's door.
Without it, Python doesn't know this room exists.
```

> **The name matters!** It MUST be exactly `__init__.py` — two underscores, then "init", then two underscores, then `.py`. This is a Python convention, not an ADK rule.

### 4. `agent.py` — The Main Agent Code

This is where you write your agent's logic. This is the MOST IMPORTANT file — it's where the magic happens.

It will contain:
- Your agent's configuration (name, model, instructions)
- Your tools (Python functions the agent can use)
- The agent definition

```
Think of agent.py like the BLUEPRINT for your agent.
It defines who the agent is and what it can do.
```

**Here's a preview of what agent.py will look like (we'll write this fully in Lesson 7):**

```python
from google.adk.agents import Agent

# Define a tool (a function the agent can use)
def greet(name: str) -> str:
    """Greet someone by name."""
    return f"Hello, {name}! Welcome!"

# Create the agent
root_agent = Agent(
    name="greeting_agent",
    model="gemini-2.0-flash",
    instruction="You are a friendly greeting assistant. Use the greet tool when someone wants to say hello.",
    tools=[greet],
)
```

> **Why is the variable called `root_agent`?** ADK looks for a variable with this exact name by default. It's like a "main entrance" — ADK needs to know which agent to start with. The name `root_agent` tells ADK: "This is the main agent. Start here."

### 5. `.env` — The Secrets File

We already created this in Step 3. It stores your API key and configuration. ADK automatically reads this file when it starts.

```
Think of .env like a SAFE in the room.
It holds valuable things (API keys) that shouldn't be visible to everyone.
```

### Let's Create Everything Now

Run these commands in your terminal:

```
# Step 1: Create the project root folder
mkdir my_project

# Step 2: Move into it
cd my_project

# Step 3: Create the agent folder
mkdir my_agent
```

Now create the three files. You can use your code editor (VS Code) or the terminal:

**File 1: `my_agent/__init__.py`**
```python
from . import agent
```

**File 2: `my_agent/agent.py`**
```python
from google.adk.agents import Agent

# We'll fill this in properly in Lesson 7!
# For now, this is just a placeholder to verify the setup.

root_agent = Agent(
    name="my_first_agent",
    model="gemini-2.0-flash",
    instruction="You are a helpful assistant.",
)
```

**File 3: `my_agent/.env`**
```
GOOGLE_GENAI_USE_VERTEXAI=FALSE
GOOGLE_API_KEY=paste_your_real_api_key_here
```

### Final Folder Check

Your folder should now look like this:

```
my_project/
|
+-- my_agent/
    |
    +-- __init__.py      (1 line: from . import agent)
    |
    +-- agent.py         (the agent code)
    |
    +-- .env             (your API key -- KEEP THIS SECRET)
```

---

## 6.7 — Step 5: Verify Your Installation

Let's make sure everything is installed correctly.

### Test 1: Check ADK is installed

Open your terminal and run:

```
python -c "import google.adk; print('ADK installed successfully!')"
```

**What this command does:**

```
python                   --> Run Python
-c                       --> Execute the following code directly (no file needed)
"import google.adk;      --> Try to import the ADK package
print('ADK installed!')" --> If it works, print a success message
```

**Expected output:**

```
ADK installed successfully!
```

If you see this message, ADK is installed correctly!

### Test 2: Check the ADK version

```
pip show google-adk
```

This shows details about the installed package, including the version number.

### Test 3: Check that Google GenAI is installed (ADK's dependency)

```
python -c "import google.genai; print('Google GenAI is ready!')"
```

**Expected output:**

```
Google GenAI is ready!
```

### Test 4: Try the ADK web command (optional)

If you've set up the folder structure from Step 4 and added your real API key, you can try:

```
cd my_project
adk web
```

This should start the ADK web server and open a browser window where you can chat with your agent. But don't worry if you're not ready for this yet — we'll use this properly in Lesson 7.

---

## 6.8 — Common Installation Errors and Fixes

Here are problems beginners commonly face, and how to fix them:

### Error 1: "python is not recognized" or "command not found"

```
Problem: Python is not installed, or it's not in your system PATH.

Fix:
  - Download Python from https://python.org
  - During installation, CHECK the box that says
    "Add Python to PATH" (this is VERY important!)
  - Restart your terminal after installing

On some systems, try "python3" instead of "python":
  python3 --version
  pip3 install google-adk
```

### Error 2: "pip is not recognized"

```
Problem: pip is not in your system PATH.

Fix:
  - Try: python -m pip install google-adk
  - The "python -m pip" format always works because it asks
    Python to run pip directly.
```

### Error 3: "Permission denied" or "Access denied"

```
Problem: You don't have permission to install packages system-wide.

Fix:
  - Use a virtual environment (see section 6.3)
  - Or add --user flag: pip install --user google-adk
```

### Error 4: "ModuleNotFoundError: No module named 'google.adk'"

```
Problem: ADK isn't installed, or it's installed in a different
         Python version than the one you're running.

Fix:
  - Make sure you're using the same Python that pip installed to:
    python -m pip install google-adk
    python -c "import google.adk"
  - If using a virtual environment, make sure it's activated
    (you should see "(venv)" in your terminal)
```

### Error 5: "Invalid API key" or "API key not found"

```
Problem: The API key in your .env file is wrong or missing.

Fix:
  - Double-check you copied the FULL key (no extra spaces)
  - Make sure .env is in the RIGHT folder (inside your agent folder)
  - Make sure there are NO quotes around the key:
    GOOD:  GOOGLE_API_KEY=AIzaSyD-xxxx
    BAD:   GOOGLE_API_KEY="AIzaSyD-xxxx"
    BAD:   GOOGLE_API_KEY= AIzaSyD-xxxx  (space after =)
```

### Error 6: "Requires Python >= 3.9"

```
Problem: Your Python version is too old.

Fix:
  - Check your version: python --version
  - If it's below 3.9, download a newer version from python.org
  - You can have multiple Python versions installed — just make sure
    you're using the right one
```

### Still Stuck?

If you encounter a different error:

1. **Copy the FULL error message**
2. **Search for it on Google** — chances are someone had the same problem
3. **Check ADK's GitHub Issues page** — others may have reported the same issue
4. **Ask in the Google ADK community** — the developers and community are helpful

---

## 6.9 — Quick Review: What We Set Up

Let's recap everything we did in this lesson:

```
+------------------------------------------------------------------+
|                   SETUP CHECKLIST                                  |
|                                                                    |
|  [Step 1] Python 3.9+ installed .............. python --version   |
|  [Step 2] pip installed ...................... pip --version       |
|  [Step 3] ADK installed ..................... pip install google-adk|
|  [Step 4] API key obtained .................. aistudio.google.com  |
|  [Step 5] .env file created ................. with API key        |
|  [Step 6] Project folder structure .......... my_project/my_agent/|
|  [Step 7] Installation verified ............. import google.adk    |
|                                                                    |
+------------------------------------------------------------------+
```

---

## 6.10 — Lesson 6 Summary

```
+-----------------------------------------------------+
|              LESSON 6 -- KEY TAKEAWAYS               |
|                                                      |
|  1. Install ADK with: pip install google-adk         |
|     Use a virtual environment for clean setup.       |
|                                                      |
|  2. Get your API key from:                           |
|     https://aistudio.google.com/apikey               |
|     Keep it SECRET -- never share or commit it.      |
|                                                      |
|  3. Store secrets in a .env file:                    |
|     GOOGLE_GENAI_USE_VERTEXAI=FALSE                  |
|     GOOGLE_API_KEY=your_key_here                     |
|                                                      |
|  4. ADK project folder structure:                    |
|     my_project/                                      |
|       my_agent/                                      |
|         __init__.py  (package marker)                |
|         agent.py     (agent code)                    |
|         .env         (secrets)                       |
|                                                      |
|  5. Verify with:                                     |
|     python -c "import google.adk; print('OK')"      |
|                                                      |
|  6. root_agent is the variable name ADK looks        |
|     for by default -- it's your main agent.          |
|                                                      |
+-----------------------------------------------------+
```

---

> **Type NEXT to continue to Lesson 7: Your First Google ADK Agent**
