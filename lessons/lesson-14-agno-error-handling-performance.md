# Lesson 14: Agno — Error Handling and Performance Tips

> **Course:** Google ADK & Agno — From Zero to Production
> **Part:** 3 — Agno Framework Deep Dive
> **Difficulty:** Beginner
> **Previous:** [Lesson 13 — Agno Multi-Agent Teams and Workflows](lesson-13-agno-multi-agent-workflows.md)

---

## 14.1 — Why Error Handling Matters

Imagine you build a beautiful AI agent. It works perfectly in testing. Then a real user tries it, and...

**CRASH.**

The API key expired. The database was down. The user typed something weird. The model returned an unexpected response.

> **Errors are NOT a matter of "if" — they're a matter of "when."**

Good error handling is the difference between:
- An agent that CRASHES and gives the user a scary error message
- An agent that RECOVERS gracefully and still helps the user

Think of it like a car. Every car has brakes. Not because you PLAN to crash, but because you want to be SAFE when something goes wrong.

---

## 14.2 — PART A: Common Errors (and How to Fix Them)

Here are the most common errors you'll run into when building Agno agents. For each one, I'll show you the error message, explain WHY it happens, and show you the fix.

---

### Error 1: API Key Errors

**What you see:**

```
AuthenticationError: Invalid API key provided.
```

or

```
google.auth.exceptions.DefaultCredentialsError: Could not automatically
determine credentials.
```

**Why it happens:**
The AI model (like Gemini) needs an API key to work. If the key is missing, wrong, or expired, you get this error.

**How to fix:**

```python
# WRONG: No API key set
# The agent has no way to talk to the AI model

# FIX Option 1: Set it as an environment variable (RECOMMENDED)
# In your terminal (before running your script):
# Windows:   set GOOGLE_API_KEY=your-api-key-here
# Mac/Linux: export GOOGLE_API_KEY=your-api-key-here

# FIX Option 2: Use a .env file with python-dotenv
# Create a file called .env in your project folder:
#   GOOGLE_API_KEY=your-api-key-here
# Then in your Python code:
from dotenv import load_dotenv
load_dotenv()  # This reads the .env file and sets the variables

# FIX Option 3: Pass it directly (NOT recommended for production)
from agno.models.google import Gemini
model = Gemini(id="gemini-2.0-flash", api_key="your-api-key-here")
```

**Important:** Never put your API key directly in code that you share or upload to GitHub. Use environment variables or `.env` files.

---

### Error 2: Model Not Found

**What you see:**

```
NotFoundError: Model 'gemni-2.0-flash' not found.
```

**Why it happens:**
You made a typo in the model name, or you're trying to use a model that doesn't exist or that you don't have access to.

**How to fix:**

```python
# WRONG: Typo in the model name
model = Gemini(id="gemni-2.0-flash")    # <-- "gemni" is missing an "i"

# RIGHT: Correct model name
model = Gemini(id="gemini-2.0-flash")   # <-- "gemini" spelled correctly

# Common correct model names:
# gemini-2.0-flash       (fast, good for most tasks)
# gemini-2.5-pro         (slower but higher quality)
# gemini-2.5-flash       (balance of speed and quality)
```

**Tip:** Always copy the model name from the official documentation. Don't type it from memory — typos are easy to make and hard to spot.

---

### Error 3: Tool Errors (Function Crashes)

**What you see:**

```
TypeError: search_products() got an unexpected keyword argument 'category'
```

or

```
Exception: division by zero
```

**Why it happens:**
The AI model calls your tool function, but the function crashes. This could be because:
- The model passed wrong arguments
- Your function has a bug
- An external service your function calls is down

**How to fix:**
Always wrap your tool functions in try-except. We'll cover this in detail in Part B below.

---

### Error 4: Rate Limiting (Too Many Requests)

**What you see:**

```
RateLimitError: Rate limit exceeded. Please retry after 60 seconds.
```

or

```
429 Too Many Requests
```

**Why it happens:**
Every AI model has a limit on how many requests you can make per minute. If your agent sends too many requests too fast, the API says "slow down!"

**How to fix:**

```python
import time

# Option 1: Add a delay between requests
time.sleep(1)  # Wait 1 second between each call

# Option 2: Use exponential backoff (wait longer each time)
# First retry:  wait 1 second
# Second retry: wait 2 seconds
# Third retry:  wait 4 seconds
# This gives the API time to recover

# Option 3: Use a smaller model for simple tasks
# gemini-2.0-flash has higher rate limits than gemini-2.5-pro
# Use the smaller model when you don't need top quality

# Option 4: Check your API plan
# Free plans have low limits. Paid plans have much higher limits.
```

---

### Error 5: Import Errors (Missing Packages)

**What you see:**

```
ModuleNotFoundError: No module named 'agno'
```

or

```
ImportError: cannot import name 'DuckDuckGoTools' from 'agno.tools'
```

**Why it happens:**
The package isn't installed, or you're importing from the wrong place.

**How to fix:**

```bash
# Install Agno (if not installed)
pip install agno

# Install with specific tool dependencies
pip install agno[duckduckgo]

# If you get an import error for a specific tool,
# check what extra package it needs:
pip install duckduckgo-search    # For DuckDuckGoTools
```

**Tip:** When you see `ModuleNotFoundError`, the fix is almost always `pip install <package-name>`.

---

### Quick Reference: Error Messages and Fixes

```
+-----------------------------+----------------------------------+
| Error Message               | Most Likely Fix                  |
+-----------------------------+----------------------------------+
| AuthenticationError         | Check your API key               |
| NotFoundError (model)       | Fix the model name (typo?)       |
| TypeError in tool function  | Fix function arguments           |
| RateLimitError / 429        | Slow down or upgrade API plan    |
| ModuleNotFoundError         | pip install the missing package  |
| ConnectionError             | Check internet / service is up   |
| TimeoutError                | Increase timeout or try again    |
+-----------------------------+----------------------------------+
```

---

## 14.3 — PART B: Error Handling in Tools

This is one of the MOST important things to learn. When you write a tool function for your agent, that function must **NEVER crash**. Here's why:

If your tool function crashes:
1. The agent gets an ugly error message
2. It doesn't know what went wrong
3. It might give the user a confusing response
4. The whole conversation might break

Instead, your tool should **always return a helpful message**, even when things go wrong.

---

### The Golden Rule of Tool Functions

> **Always return a response. Never let the tool crash.**

---

### Example: A Database Search Tool (Without Error Handling)

```python
import json

def search_database(query: str) -> str:
    """Searches the product database."""
    results = db.search(query)      # What if the database is down? CRASH!
    return json.dumps(results)       # What if results is None? CRASH!
```

This function will crash if:
- The database connection fails
- The query returns `None`
- The database is slow and times out
- The query format is invalid

---

### Example: A Database Search Tool (WITH Error Handling)

```python
import json

def search_database(query: str) -> str:
    """Searches the product database."""
    try:
        # Try to search the database
        results = db.search(query)

        # Handle the case where no results are found
        if not results:
            return json.dumps({
                "message": "No results found. Try a different query."
            })

        # Everything worked! Return the results
        return json.dumps({"results": results})

    except ConnectionError:
        # The database is not available
        return json.dumps({
            "error": "Database is not available. Please try again later."
        })

    except Exception as e:
        # Something unexpected went wrong
        return json.dumps({
            "error": f"An unexpected error occurred: {str(e)}"
        })
```

### Let's Understand Each Part

```python
try:
```
- This means: "Try to do the following code. If something goes wrong, don't crash — jump to the `except` block instead."

```python
    results = db.search(query)
```
- This is the actual database search. This is the line most likely to fail.

```python
    if not results:
        return json.dumps({"message": "No results found. Try a different query."})
```
- If the search works but finds nothing, tell the agent "no results." The agent can then decide to try a different query or tell the user.

```python
except ConnectionError:
    return json.dumps({"error": "Database is not available. Please try again later."})
```
- If the database connection fails specifically, return a clear message. The agent can then tell the user to try later.

```python
except Exception as e:
    return json.dumps({"error": f"An unexpected error occurred: {str(e)}"})
```
- This catches EVERYTHING else. No matter what goes wrong, the function returns a message instead of crashing.

---

### Why Return JSON?

Notice we're returning `json.dumps(...)` (a JSON string) in every case. Why?

1. **Consistent format** — The agent always gets the same type of response
2. **Machine-readable** — The AI model can easily understand structured data
3. **Clear errors** — The "error" key tells the agent something went wrong
4. **Helpful messages** — The agent can use these messages to respond to the user

---

### Another Example: A Weather Tool

```python
import json
import requests

def get_weather(city: str) -> str:
    """Gets the current weather for a city."""
    try:
        # Validate the input first
        if not city or len(city.strip()) == 0:
            return json.dumps({
                "error": "City name cannot be empty. Please provide a city name."
            })

        # Make the API call
        response = requests.get(
            f"https://api.weather.com/v1/{city}",
            timeout=10  # Don't wait more than 10 seconds
        )

        # Check if the API returned an error
        if response.status_code != 200:
            return json.dumps({
                "error": f"Could not get weather for '{city}'. "
                         f"The city might not exist or the service is down."
            })

        # Parse and return the data
        data = response.json()
        return json.dumps({
            "city": city,
            "temperature": data["temp"],
            "condition": data["condition"],
        })

    except requests.Timeout:
        return json.dumps({
            "error": "Weather service is taking too long. Please try again."
        })

    except requests.ConnectionError:
        return json.dumps({
            "error": "Cannot connect to weather service. Check internet connection."
        })

    except Exception as e:
        return json.dumps({
            "error": f"Unexpected error getting weather: {str(e)}"
        })
```

**Notice the pattern:** Validate input, try the action, handle specific errors, catch everything else. This pattern works for ANY tool you build.

---

## 14.4 — PART C: Debugging Tips

When your agent isn't behaving the way you expect, here's how to figure out what's going wrong.

---

### Tip 1: Use `show_tool_calls=True`

This shows you WHICH tools the agent is calling and WHAT arguments it's passing.

```python
from agno.agent import Agent
from agno.models.google import Gemini

agent = Agent(
    model=Gemini(id="gemini-2.0-flash"),
    tools=[get_weather],
    show_tool_calls=True,  # <-- Add this line
)

agent.print_response("What's the weather in Chennai?")
```

**What you'll see in the output:**

```
-- Running: get_weather(city="Chennai")
-- Result: {"city": "Chennai", "temperature": 32, "condition": "Sunny"}

The weather in Chennai is currently 32 degrees and sunny.
```

Now you can see EXACTLY what the agent is doing behind the scenes. If it's calling the wrong tool or passing wrong arguments, you'll see it here.

---

### Tip 2: Use `debug_mode=True`

This gives you VERY detailed logs — everything the agent thinks, every API call, every decision.

```python
agent = Agent(
    model=Gemini(id="gemini-2.0-flash"),
    tools=[get_weather],
    debug_mode=True,  # <-- Verbose logging
)
```

**When to use:** When `show_tool_calls` isn't giving you enough information. Debug mode shows you the full conversation between your code and the AI model.

**Warning:** Debug mode produces A LOT of output. Don't leave it on in production — only use it while debugging.

---

### Tip 3: Test Tools Independently

Before adding a tool to your agent, test it by itself.

```python
# DON'T do this: Add the tool to the agent and hope it works
agent = Agent(tools=[search_database])
agent.print_response("Find laptops under 50000")

# DO this: Test the tool function directly first
result = search_database("laptops under 50000")
print(result)  # Does it return what you expect?

# Only AFTER the tool works correctly, add it to the agent
agent = Agent(tools=[search_database])
```

**Why?** If the tool and the agent are both new, and something breaks, you won't know which one caused the problem. Test each piece separately.

---

### Tip 4: Check the Agno Docs and GitHub Issues

When you're stuck:

1. **Agno Documentation:** https://docs.agno.com — Check the official docs for usage examples
2. **GitHub Issues:** https://github.com/agno-agi/agno/issues — Search for your error. Someone else probably had the same problem.
3. **GitHub Discussions:** Check the discussions tab for community help

---

### Debugging Checklist

When something goes wrong, go through this checklist:

```
+-----------------------------------------------------------+
|               DEBUGGING CHECKLIST                          |
|                                                           |
|  [ ] 1. Is my API key set correctly?                      |
|  [ ] 2. Is the model name spelled correctly?              |
|  [ ] 3. Are all packages installed?                       |
|  [ ] 4. Does my tool function work when called directly?  |
|  [ ] 5. Did I add show_tool_calls=True to see what's      |
|         happening?                                        |
|  [ ] 6. Did I try debug_mode=True for more details?       |
|  [ ] 7. Am I handling errors in my tool functions?         |
|  [ ] 8. Did I check the Agno docs / GitHub issues?        |
|                                                           |
+-----------------------------------------------------------+
```

---

## 14.5 — PART D: Performance Tips

Once your agent works correctly, the next question is: **How do I make it FAST and EFFICIENT?**

Here are practical tips to improve your agent's performance.

---

### Tip 1: Choose the Right Model

This is the SINGLE BIGGEST factor in performance. Different models have different speeds and quality levels.

```
+------------------+----------+---------+------------------------+
| Model            | Speed    | Quality | Best For               |
+------------------+----------+---------+------------------------+
| gemini-2.0-flash | Fast     | Good    | Most tasks, chatbots,  |
|                  | (1-3s)   |         | simple Q&A, tools      |
+------------------+----------+---------+------------------------+
| gemini-2.5-flash | Fast     | Better  | Tasks needing more     |
|                  | (2-5s)   |         | reasoning + speed      |
+------------------+----------+---------+------------------------+
| gemini-2.5-pro   | Slower   | Best    | Complex reasoning,     |
|                  | (5-15s)  |         | coding, analysis       |
+------------------+----------+---------+------------------------+
```

**The rule of thumb:**

> **Start with the fastest model. Only upgrade to a slower model if the quality isn't good enough.**

```python
# For a simple chatbot -- use the fast model
chatbot = Agent(model=Gemini(id="gemini-2.0-flash"))

# For complex analysis -- use the powerful model
analyst = Agent(model=Gemini(id="gemini-2.5-pro"))
```

**Why this matters:** If your agent takes 10 seconds to answer a simple question, users will leave. Use the fast model for easy tasks and save the powerful model for hard tasks.

---

### Tip 2: Keep Instructions Concise

The more text you put in your instructions, the more the model has to process every single time.

```python
# BAD: Instructions that are way too long
agent = Agent(
    instructions=[
        "You are a helpful assistant that is designed to help people with "
        "their questions. You should always be polite and respectful. When "
        "someone asks a question, you should think carefully about what they "
        "are asking and provide a detailed, comprehensive, and thorough "
        "response that covers all aspects of their question. You should use "
        "examples where possible and explain things in simple terms. If you "
        "don't know the answer, say so honestly. Also remember to be concise "
        "but not too concise, and detailed but not too detailed..."
        # ... 500 more words
    ]
)

# GOOD: Clear, concise instructions
agent = Agent(
    instructions=[
        "You are a helpful assistant.",
        "Answer questions clearly with examples.",
        "If unsure, say you don't know.",
    ]
)
```

**Why?** Long instructions = more tokens sent to the AI every single time = slower responses AND higher costs. Say what you need in as few words as possible.

---

### Tip 3: Limit Tools

Only give the agent the tools it actually needs. More tools = more confusion and more tokens.

```python
# BAD: Agent has 10 tools but only needs 2
agent = Agent(
    tools=[
        search_web,
        send_email,
        get_weather,
        read_file,
        write_file,
        search_database,
        create_chart,
        translate_text,
        get_stock_price,
        calculate_math,
    ]
)

# GOOD: Agent only has the tools it needs
weather_agent = Agent(
    tools=[get_weather]  # This agent ONLY does weather
)
```

**Why?** Every tool's description is sent to the model with every request. 10 tools = 10 descriptions = a lot of extra text. The model also has to decide between 10 options instead of 2, which makes it slower and more likely to pick the wrong tool.

---

### Tip 4: Use Structured Outputs When Needed

When you need the agent to return data in a specific format, use structured outputs. This makes the response predictable and easy to parse.

```python
from pydantic import BaseModel
from agno.agent import Agent
from agno.models.google import Gemini

# Define the structure you want
class MovieReview(BaseModel):
    title: str
    rating: int          # 1-10
    summary: str
    recommendation: bool # True = watch it, False = skip it

# Tell the agent to use this structure
agent = Agent(
    model=Gemini(id="gemini-2.0-flash"),
    response_model=MovieReview,  # <-- Agent MUST return this format
)

# The response will be a MovieReview object, not free text
response = agent.run("Review the movie 'Inception'")
review = response.content

print(review.title)          # "Inception"
print(review.rating)         # 9
print(review.summary)        # "A mind-bending thriller..."
print(review.recommendation) # True
```

**Why?** Without structured output, the agent might return "I'd give Inception a 9 out of 10, it's great!" — which is hard to use in code. With structured output, you get clean, predictable data you can use directly.

---

### Tip 5: Cache Results When Possible

If your agent searches for the same information repeatedly, cache (save) the results.

```python
# Simple cache using a dictionary
cache = {}

def search_database_cached(query: str) -> str:
    """Searches database with caching."""
    # Check if we already searched for this
    if query in cache:
        return cache[query]  # Return saved result (instant!)

    # If not cached, do the actual search
    result = db.search(query)
    cache[query] = json.dumps(result)  # Save for next time
    return cache[query]
```

**Why?** API calls and database searches take time and cost money. If 10 users ask about the same product, you only need to search once. The next 9 get instant results from the cache.

---

### Tip 6: Use Async for Multiple Operations

When your agent needs to do multiple independent things, do them AT THE SAME TIME instead of one after another.

```python
import asyncio
from agno.agent import Agent
from agno.models.google import Gemini

agent = Agent(model=Gemini(id="gemini-2.0-flash"))

# SLOW WAY: One at a time (sequential)
# Total time: 3 seconds + 3 seconds + 3 seconds = 9 seconds
response1 = agent.run("What is Python?")
response2 = agent.run("What is JavaScript?")
response3 = agent.run("What is Rust?")


# FAST WAY: All at once (concurrent with async)
# Total time: ~3 seconds (all run at the same time!)
async def main():
    task1 = agent.arun("What is Python?")
    task2 = agent.arun("What is JavaScript?")
    task3 = agent.arun("What is Rust?")

    # Wait for all three to finish
    results = await asyncio.gather(task1, task2, task3)

    for result in results:
        print(result.content)
        print("---")

asyncio.run(main())
```

### What Each Part Does

```python
async def main():
```
- `async` means this function can run things concurrently (at the same time). Think of it like having 3 checkout counters open at a grocery store instead of 1.

```python
    task1 = agent.arun("What is Python?")
```
- `.arun()` is the async version of `.run()`. It starts the task but doesn't wait for it to finish. The "a" stands for "async."

```python
    results = await asyncio.gather(task1, task2, task3)
```
- `asyncio.gather(...)` runs all three tasks at the same time and waits for ALL of them to finish. This is the key to the speedup.

```python
asyncio.run(main())
```
- This starts the async function. You need this line to actually run async code.

**Analogy:** Imagine you need to order food from 3 different restaurants. The slow way is to order from Restaurant 1, wait for delivery, then order from Restaurant 2, wait, then Restaurant 3. The fast way is to order from all 3 at the same time and wait for all deliveries to arrive.

---

### Tip 7: Performance Comparison Table

Here's a summary of what affects your agent's speed and cost:

```
+-----------------------+------------------+------------------+
| Factor                | Slower / Costly  | Faster / Cheaper |
+-----------------------+------------------+------------------+
| Model                 | gemini-2.5-pro   | gemini-2.0-flash |
+-----------------------+------------------+------------------+
| Instructions length   | 500 words        | 50 words         |
+-----------------------+------------------+------------------+
| Number of tools       | 10 tools         | 2-3 tools        |
+-----------------------+------------------+------------------+
| Multiple requests     | Sequential       | Async (parallel) |
+-----------------------+------------------+------------------+
| Repeated queries      | Always re-fetch  | Cached results   |
+-----------------------+------------------+------------------+
| Output format         | Free text (long) | Structured       |
|                       |                  | (predictable)    |
+-----------------------+------------------+------------------+
| Debug mode            | debug_mode=True  | debug_mode=False |
|                       | (extra logging)  | (no extra work)  |
+-----------------------+------------------+------------------+
```

---

## 14.6 — Common Mistakes to Avoid

Here are mistakes beginners often make. Learn from them so you don't have to:

### Mistake 1: Not handling errors in tools
```python
# BAD: Tool will crash if the API is down
def get_price(item: str) -> str:
    return requests.get(f"https://api.store.com/{item}").json()["price"]

# GOOD: Tool handles errors gracefully
def get_price(item: str) -> str:
    try:
        response = requests.get(f"https://api.store.com/{item}", timeout=5)
        return json.dumps({"price": response.json()["price"]})
    except Exception as e:
        return json.dumps({"error": f"Could not get price: {str(e)}"})
```

### Mistake 2: Using the most powerful model for everything
```python
# BAD: Using the expensive model for a simple greeting
greeter = Agent(model=Gemini(id="gemini-2.5-pro"))
greeter.print_response("Say hello")

# GOOD: Use the fast model for simple tasks
greeter = Agent(model=Gemini(id="gemini-2.0-flash"))
greeter.print_response("Say hello")
```

### Mistake 3: Putting API keys in code
```python
# BAD: Anyone who sees your code gets your API key
model = Gemini(id="gemini-2.0-flash", api_key="AIzaSy123456789")

# GOOD: Use environment variables
import os
# API key is read from the environment, not from code
# Set it with: export GOOGLE_API_KEY=your-key-here
model = Gemini(id="gemini-2.0-flash")
```

### Mistake 4: Not testing tools before adding them to agents
```python
# BAD: Write tool, add to agent, run, and pray
agent = Agent(tools=[my_new_untested_tool])
agent.print_response("Do the thing")  # Crashes! But you don't know why.

# GOOD: Test the tool first
print(my_new_untested_tool("test input"))  # Does it return what you expect?
# Only then add it to the agent
agent = Agent(tools=[my_new_untested_tool])
```

---

## 14.7 — Lesson 14 Summary

```
+--------------------------------------------------------------+
|               LESSON 14 — KEY TAKEAWAYS                      |
|                                                              |
|  1. COMMON ERRORS: API keys, model names, tool crashes,     |
|     rate limits, and missing packages. Know how to fix each. |
|                                                              |
|  2. TOOL ERROR HANDLING: Always use try-except in your       |
|     tools. Never let a tool crash — always return a          |
|     helpful message.                                         |
|                                                              |
|  3. DEBUGGING: Use show_tool_calls=True and                  |
|     debug_mode=True to see what your agent is doing.         |
|     Test tools independently before adding to agents.        |
|                                                              |
|  4. PERFORMANCE: Choose the right model (fast vs quality),   |
|     keep instructions short, limit tools, use caching,       |
|     and use async for parallel operations.                   |
|                                                              |
|  5. GOLDEN RULES:                                            |
|     - Tools should NEVER crash                               |
|     - Start with fast models, upgrade only if needed         |
|     - Keep API keys out of your code                         |
|     - Test each piece separately                             |
|                                                              |
+--------------------------------------------------------------+
```

---

> **Type NEXT to continue to Lesson 15: Project 1 — AI Question-Answering Assistant**
