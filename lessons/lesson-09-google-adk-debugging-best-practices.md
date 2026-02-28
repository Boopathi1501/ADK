# Lesson 9: Google ADK — Error Handling, Debugging, and Best Practices

> **Course:** Google ADK & Agno — From Zero to Production
> **Part:** 2 — Building with Google ADK
> **Difficulty:** Beginner
> **Previous:** [Lesson 8 — Tools, Memory, and Prompts](lesson-08-google-adk-tools-memory-prompts.md)

---

## 9.1 — Why This Lesson Matters

Building an agent is one thing. Building an agent that **doesn't break** is another.

In the real world, things go wrong ALL the time:
- The API key expires
- The internet connection drops
- The user sends unexpected input
- The model gives a weird response

> **A good developer doesn't just build things that WORK. They build things that FAIL GRACEFULLY.**

**Real-life analogy:** Imagine a restaurant. A good restaurant doesn't just serve great food. It also knows how to handle problems:
- Kitchen runs out of an ingredient? Suggest a similar dish instead of saying "ERROR 404."
- Customer sends food back? Apologize and fix it, don't shut down the restaurant.

Your agent should work the same way. When something goes wrong, it should recover — not crash.

---

# PART A — ERROR HANDLING

---

## 9.2 — Common Errors Beginners Face

Here are the errors you'll run into most often, and what they mean:

### Error 1: API Key Not Set / Invalid

```
Error: GOOGLE_API_KEY environment variable is not set.
```

**What happened:** ADK couldn't find your API key.

**Why it happens:**
- You forgot to create the `.env` file
- The `.env` file is in the wrong folder
- You have a typo in `GOOGLE_API_KEY`
- The key itself is wrong or expired

**How to fix:**
```
Check these things in order:

1. Is the .env file in the right place?
   greeting_agent/
     __init__.py
     agent.py
     .env          <-- Must be HERE, inside the agent folder

2. Does the .env file have the correct format?
   GOOGLE_API_KEY=AIzaSy...your_actual_key
   ^-- No spaces around the = sign
   ^-- No quotes around the key

3. Is the key valid?
   Go to https://aistudio.google.com/apikey
   Check that your key is active and not expired
```

---

### Error 2: Model Not Found

```
Error: Model 'gemni-2.0-flash' not found.
```

**What happened:** You have a typo in the model name.

**Why it happens:** Model names must be spelled exactly right. Even one wrong letter causes this error.

**How to fix:**

```python
# WRONG — typo in "gemini"
model="gemni-2.0-flash"

# WRONG — wrong version number
model="gemini-3.0-flash"

# CORRECT
model="gemini-2.0-flash"
```

**Tip:** Copy-paste model names from the official documentation instead of typing them by hand. Typos are sneaky.

---

### Error 3: Tool Function Errors

```
Error: Tool 'get_weather' raised an exception: KeyError: 'temperature'
```

**What happened:** Your tool function crashed while running.

**Why it happens:**
- The tool received unexpected input
- The tool tried to access data that doesn't exist
- The tool has a bug in its logic

**This is the MOST common error.** Let's learn how to prevent it.

---

### Error 4: Rate Limiting

```
Error: 429 Too Many Requests - Resource exhausted.
```

**What happened:** You sent too many requests to the Gemini API in a short time.

**Why it happens:**
- Free API keys have a limit (e.g., 15 requests per minute)
- If your agent makes many tool calls quickly, it can hit the limit

**How to fix:**
- Wait a minute and try again
- Upgrade your API plan for higher limits
- Add delays between requests in your code

---

## 9.3 — How to Handle Errors in Tools

Here's the most important pattern in this entire lesson:

> **Never let your tools CRASH. Always CATCH errors and RETURN them.**

### The Wrong Way (Tool Crashes):

```python
def get_weather(city: str) -> dict:
    """Gets weather for a city."""
    # If the API is down, this will CRASH and the entire agent stops!
    response = call_weather_api(city)
    return {"temperature": response["temp"]}
```

What happens when the API is down:
```
User:   "What's the weather in Chennai?"
Agent:  (calls get_weather)
        --> CRASH! The whole agent stops.
        --> User sees an ugly error message.
        --> Bad experience.
```

### The Right Way (Tool Catches Errors):

```python
def get_weather(city: str) -> dict:
    """Gets weather for a city."""
    try:
        response = call_weather_api(city)
        return {"temperature": response["temp"], "city": city}
    except Exception as e:
        return {"error": f"Could not get weather for {city}: {str(e)}"}
```

What happens when the API is down:
```
User:   "What's the weather in Chennai?"
Agent:  (calls get_weather)
        --> Tool catches the error.
        --> Returns: {"error": "Could not get weather for Chennai: API timeout"}
        --> Agent reads the error and responds gracefully:
        "I'm sorry, I'm having trouble checking the weather right now.
         The weather service seems to be down. Please try again in a minute!"
```

**The agent RECOVERED instead of crashing.** This is huge.

---

## 9.4 — The Try-Except Pattern (Explained for Beginners)

If you're new to `try-except`, here's how it works:

```python
def safe_tool(query: str) -> dict:
    """A tool that handles errors gracefully."""
    try:
        # This is the "TRY" block.
        # Put the code that MIGHT fail here.
        result = do_something(query)
        return {"result": result}
    except Exception as e:
        # This is the "EXCEPT" block.
        # If ANYTHING goes wrong in the try block,
        # the code jumps here instead of crashing.
        return {"error": f"Something went wrong: {str(e)}"}
```

**Real-life analogy:**

```
TRY:    "Try to open this jar."
EXCEPT: "If you can't open it, don't throw it on the floor.
         Just say 'I couldn't open it' and move on."
```

```
+-----------------------------------------------+
|  WITHOUT try-except:                           |
|                                                |
|  Error happens --> CRASH --> Agent dies         |
|                                                |
+-----------------------------------------------+

+-----------------------------------------------+
|  WITH try-except:                              |
|                                                |
|  Error happens --> Caught! --> Agent says       |
|  "Sorry, something went wrong" --> Continues   |
|                                                |
+-----------------------------------------------+
```

### Line-by-line:

```python
try:
```
- "Try to run the following code."

```python
    result = do_something(query)
```
- This is the code that might fail. Maybe `do_something` calls an API that's down, or `query` is invalid.

```python
    return {"result": result}
```
- If the code worked, return the result normally.

```python
except Exception as e:
```
- "If ANY error happened in the try block, catch it and store it in the variable `e`."
- `Exception` means "any type of error"
- `as e` means "save the error details in a variable called `e`"

```python
    return {"error": f"Something went wrong: {str(e)}"}
```
- Return the error as a normal dictionary.
- The agent receives this and can tell the user what happened.
- `str(e)` converts the error into a readable text message.

---

## 9.5 — Why Returning Errors Is Better Than Crashing

Here's a comparison:

| Approach | What Happens | User Experience |
|----------|-------------|-----------------|
| **Crash** (no try-except) | Agent stops completely. User sees a technical error message. | Terrible. User is confused and frustrated. |
| **Return error** (with try-except) | Agent receives the error, explains it in simple language, and may try an alternative. | Good. User understands and can try again. |

### The Agent Can RECOVER From Returned Errors

This is the magic. When you return an error instead of crashing, the agent's brain (the LLM) can READ the error and DECIDE what to do:

```
Tool returns: {"error": "Weather API timeout"}

Agent THINKS: "The weather tool failed. I should tell the user
and maybe suggest they try again."

Agent RESPONDS: "I'm having trouble reaching the weather service
right now. Could you try again in a moment? In the meantime,
is there anything else I can help with?"
```

The agent **adapted** to the error — just like a good human employee would.

---

## 9.6 — A Complete Example With Error Handling

Here's a well-built tool with proper error handling:

```python
import datetime

def get_day_info(date_string: str) -> dict:
    """Takes a date in YYYY-MM-DD format and returns what day of the week it is.
    Example input: '2026-02-13'
    """
    try:
        # Try to parse the date string
        date_obj = datetime.datetime.strptime(date_string, "%Y-%m-%d")
        day_name = date_obj.strftime("%A")
        return {
            "date": date_string,
            "day_of_week": day_name,
            "message": f"{date_string} is a {day_name}."
        }
    except ValueError:
        # The date format was wrong
        return {
            "error": f"'{date_string}' is not a valid date. Please use YYYY-MM-DD format. Example: '2026-02-13'"
        }
    except Exception as e:
        # Some other unexpected error
        return {
            "error": f"Unexpected error: {str(e)}"
        }
```

### Why this is good:

1. **Specific error first** (`ValueError`) — Catches the most common problem (wrong date format) and gives a helpful message.
2. **General error second** (`Exception`) — Catches anything else we didn't expect.
3. **Helpful error messages** — Tells the user WHAT went wrong and HOW to fix it.
4. **Never crashes** — No matter what input the user gives, the tool returns a dictionary.

---

# PART B — DEBUGGING

---

## 9.7 — Using `adk web` for Visual Debugging

The `adk web` command is your best friend for debugging. It's not just a chat interface — it's a debugging tool.

When you run `adk web` and chat with your agent, the web UI shows you:

```
+------------------------------------------------------+
|  ADK Web UI                                           |
|                                                       |
|  +------------------+   +-------------------------+  |
|  |  CHAT PANEL      |   |  DEBUG PANEL            |  |
|  |                   |   |                         |  |
|  |  You: What time   |   |  Events:                |  |
|  |  is it?           |   |  1. User message recv   |  |
|  |                   |   |  2. Agent thinking...    |  |
|  |  Agent: It's      |   |  3. Tool call:           |  |
|  |  2:30 PM!         |   |     get_current_time()  |  |
|  |                   |   |  4. Tool result:         |  |
|  |                   |   |     {current_time:       |  |
|  |                   |   |      "14:30:00"}         |  |
|  |                   |   |  5. Agent response       |  |
|  |                   |   |     generated            |  |
|  +------------------+   +-------------------------+  |
+------------------------------------------------------+
```

### What to look for in the debug panel:

| What You See | What It Means |
|-------------|--------------|
| **User message received** | ADK got the user's input |
| **Agent thinking** | The LLM is processing the message |
| **Tool call** | The agent decided to use a tool (shows which tool and what inputs) |
| **Tool result** | What the tool returned (check this for errors!) |
| **Agent response** | The final response the agent generated |

**This is incredibly useful** because you can see EXACTLY what happened at each step. If the agent gives a wrong answer, you can trace back to find where things went wrong.

---

## 9.8 — Reading Agent Logs

When you run your agent, ADK prints logs to the terminal. These logs tell you what's happening inside.

```
$ adk web
INFO:     Starting ADK Web Server on http://localhost:8000
INFO:     Agent 'time_agent' loaded successfully
INFO:     Session created: session_abc123

[User message] "What time is it?"
[Agent]         Planning tool call: get_current_time()
[Tool]          get_current_time() returned: {"current_time": "2026-02-13 14:30:00"}
[Agent]         Generating response...
[Agent]         Response: "It's currently 2:30 PM on February 13, 2026!"
```

### How to read these logs:

1. **`[User message]`** — Shows what the user typed. Check: is this what you expected?
2. **`[Agent]`** — Shows what the agent is thinking/doing. Check: is it calling the right tool?
3. **`[Tool]`** — Shows the tool's output. Check: is the return value correct?
4. **`[Agent] Response`** — Shows the final answer. Check: does this make sense given the tool output?

> **Tip:** If the agent's response is wrong, work BACKWARDS through the logs. The bug is usually in the tool output or the instruction.

---

## 9.9 — Checking Tool Call History

One powerful debugging technique is checking WHAT the agent asked the tool to do.

**Problem example:**

```
You:    "What's the weather in Chennai?"
Agent:  "The weather in Delhi is 22C and foggy."
        ^-- WRONG CITY! You asked about Chennai, not Delhi!
```

**How to debug this:**

Look at the tool call in the logs:

```
[Agent] Planning tool call: get_weather(city="Delhi")
                                        ^-- AHA! The agent sent "Delhi" to the tool!
```

**The bug isn't in the tool — it's in the agent's reasoning.** The agent misunderstood and sent the wrong city to the tool.

**Fix:** Improve the instruction to be more careful about extracting the correct city from the user's message:

```python
instruction="""...When the user asks about weather, extract the EXACT city name
they mentioned. Do NOT substitute a different city."""
```

---

## 9.10 — The Debugging Checklist

When something goes wrong, go through this checklist in order:

```
+------------------------------------------------------------+
|  DEBUGGING CHECKLIST                                        |
|  (Go through each item when your agent isn't working)       |
|                                                             |
|  [ ] 1. Is the API key correct?                             |
|        - Check .env file exists and is in the right folder  |
|        - Check the key is valid at Google AI Studio         |
|                                                             |
|  [ ] 2. Is the model name correct?                          |
|        - Check for typos: gemini-2.0-flash (not gemni)      |
|        - Check the model exists and is available             |
|                                                             |
|  [ ] 3. Is the tool function working?                       |
|        - Test the tool BY ITSELF first:                     |
|          print(get_weather("Chennai"))                      |
|        - Does it return a dict? No crashes?                 |
|                                                             |
|  [ ] 4. Is the tool returning the right format?             |
|        - Must return a dictionary (not a string, list, etc.)|
|        - Keys should be descriptive                         |
|                                                             |
|  [ ] 5. Does the tool have a good docstring?                |
|        - Is the docstring clear and specific?               |
|        - Would YOU know what the tool does from reading it? |
|                                                             |
|  [ ] 6. Is the instruction clear enough?                    |
|        - Does it tell the agent WHEN to use each tool?      |
|        - Does it have boundaries (what NOT to do)?          |
|                                                             |
|  [ ] 7. Is the variable named root_agent?                   |
|        - ADK looks for this exact name                      |
|        - Check spelling: root_agent (not rootagent,         |
|          not root_Agent, not agent)                         |
|                                                             |
|  [ ] 8. Is __init__.py correct?                             |
|        - Must contain: from . import agent                  |
|                                                             |
|  [ ] 9. Are you running from the RIGHT folder?              |
|        - Run "adk web" from the PARENT folder              |
|          (first_agent/), NOT from inside the agent          |
|          package folder (greeting_agent/)                   |
|                                                             |
+------------------------------------------------------------+
```

### Quick Test: Run Your Tool Directly

Before blaming the agent, test the tool function by itself:

```python
# In a Python shell or script, test the tool directly:
result = get_weather("Chennai")
print(result)
# Expected: {"city": "Chennai", "temperature": "32C", "condition": "Sunny"}
# If this fails, the problem is in the tool, not the agent.
```

This isolates whether the bug is in the tool code or in the agent's behavior.

---

# PART C — BEST PRACTICES

---

## 9.11 — The 8 Rules for Building Good Agents

These are lessons learned from experience. Follow them and you'll avoid 90% of the problems beginners face.

---

### Rule 1: Keep Instructions Clear and Specific

```python
# BAD
instruction="Be helpful."

# GOOD
instruction="""You are a product recommendation agent for TechStore.
You help customers find the right laptop based on their needs.
Ask about: budget, primary use (gaming, work, study), preferred brand.
Recommend 2-3 options with pros and cons for each.
If the budget is under 30000 INR, focus on value-for-money options."""
```

**Why:** The agent is only as good as its instructions. Vague instructions lead to unpredictable behavior. Specific instructions lead to consistent, high-quality responses.

---

### Rule 2: Write Good Tool Docstrings

```python
# BAD
def search(q: str) -> dict:
    """Searches."""
    ...

# GOOD
def search_products(query: str) -> dict:
    """Searches the TechStore product catalog.
    Use this when a customer asks about products, prices, or availability.
    Input: A search query like 'gaming laptop under 50000' or 'wireless mouse'.
    Returns: A list of matching products with name, price, and rating.
    """
    ...
```

**Why:** The agent reads the docstring to decide WHEN and HOW to use the tool. A bad docstring means the agent won't know when to use your tool, or will use it incorrectly.

---

### Rule 3: Handle Errors Gracefully in Every Tool

```python
def any_tool(input: str) -> dict:
    """Description of what this tool does."""
    try:
        # Your main logic here
        result = process(input)
        return {"result": result}
    except ValueError as e:
        return {"error": f"Invalid input: {str(e)}. Please check your input and try again."}
    except ConnectionError:
        return {"error": "Could not connect to the service. Please try again in a moment."}
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}
```

**Why:** If a tool crashes, the agent crashes. If a tool returns an error, the agent can adapt and respond gracefully. EVERY tool should have try-except.

---

### Rule 4: Use Descriptive Names

```python
# BAD names
Agent(name="a1", ...)
def fn1(x: str) -> dict: ...
def do_stuff(data: str) -> dict: ...

# GOOD names
Agent(name="product_recommendation_agent", ...)
def search_products(query: str) -> dict: ...
def get_order_status(order_id: str) -> dict: ...
```

**Why:** Good names make your code readable AND help the agent understand what things do. Remember, the agent reads tool names too!

---

### Rule 5: Test With the Web UI Before Deploying

```
Development workflow:

  1. Write your agent code
            |
            v
  2. Run "adk web"
            |
            v
  3. Test in the web UI:
     - Try normal questions
     - Try edge cases (weird input, empty input)
     - Try to break it (ask it to do things outside its scope)
     - Check tool calls in the debug panel
            |
            v
  4. Fix issues you found
            |
            v
  5. Repeat steps 2-4 until satisfied
            |
            v
  6. Deploy to production
```

**Why:** The web UI shows you everything — tool calls, responses, errors. It's much easier to spot problems here than in production.

---

### Rule 6: Keep API Keys in .env Files, Never in Code

```python
# NEVER do this
api_key = "AIzaSy123456789abcdef"    # <-- Your key is exposed!

# ALWAYS do this
# Put in .env file:  GOOGLE_API_KEY=AIzaSy123456789abcdef
# ADK reads it automatically.
```

**Why:** If your code is on GitHub and contains your API key, anyone can find it and use it (racking up charges on YOUR account). Leaked keys are one of the most common security problems.

Also add `.env` to your `.gitignore` file:

```
# .gitignore
.env
```

This tells Git to NEVER track the `.env` file, so it won't be uploaded even by accident.

---

### Rule 7: Start Simple, Add Complexity Gradually

```
Week 1:  Simple agent with 1 tool
         (make sure it works perfectly)
              |
              v
Week 2:  Add 2 more tools
         (test each one individually)
              |
              v
Week 3:  Add state/memory
         (test that memory works)
              |
              v
Week 4:  Add error handling to all tools
         (test with bad inputs)
              |
              v
Week 5:  Add dynamic instructions
         (test different scenarios)
              |
              v
Week 6:  Ready for production!
```

**Why:** If you build everything at once and something breaks, you won't know WHICH part caused the problem. Building step by step lets you isolate and fix issues easily.

**Real-life analogy:** When you learn to drive, you don't start on a highway. You start in an empty parking lot. Master the basics, then add complexity.

---

### Rule 8: Use Session State for Conversation Context

```python
# Instead of hoping the LLM remembers from chat history...
# ...explicitly STORE important information in state.

def save_user_preference(preference: str, tool_context: ToolContext) -> dict:
    """Saves a user preference for the current session."""
    if "preferences" not in tool_context.state:
        tool_context.state["preferences"] = []
    tool_context.state["preferences"].append(preference)
    return {"status": f"Saved preference: {preference}"}
```

**Why:** Chat history can get long, and the LLM might lose track of details from early in the conversation. State is RELIABLE — once you save something, it's there until the session ends. It's much safer than relying on the LLM's memory of past messages.

---

## 9.12 — Putting It All Together: A Well-Built Agent

Here's an example that follows ALL the best practices:

```python
import datetime
from google.adk.agents import Agent
from google.adk.tools import ToolContext

# --- TOOL 1: Get current time (with error handling) ---

def get_current_time() -> dict:
    """Returns the current date and time in a readable format.
    Use this when the user asks about the current time or date.
    """
    try:
        now = datetime.datetime.now()
        return {
            "date": now.strftime("%Y-%m-%d"),
            "time": now.strftime("%H:%M:%S"),
            "day": now.strftime("%A"),
            "readable": now.strftime("%A, %B %d, %Y at %I:%M %p")
        }
    except Exception as e:
        return {"error": f"Could not get time: {str(e)}"}

# --- TOOL 2: Remember user info (with state + error handling) ---

def remember_info(key: str, value: str, tool_context: ToolContext) -> dict:
    """Saves a piece of information about the user.
    Use this when the user tells you something about themselves
    (their name, city, preferences, etc.).
    key: What to remember (e.g., 'name', 'city', 'favorite_color')
    value: The actual value (e.g., 'Boopathi', 'Chennai', 'blue')
    """
    try:
        tool_context.state[key] = value
        return {"status": f"Noted! I'll remember that your {key} is {value}."}
    except Exception as e:
        return {"error": f"Could not save information: {str(e)}"}

# --- TOOL 3: Recall user info (with state + error handling) ---

def recall_info(key: str, tool_context: ToolContext) -> dict:
    """Retrieves a previously saved piece of information about the user.
    Use this when the user asks you to recall something they told you earlier.
    key: What to recall (e.g., 'name', 'city', 'favorite_color')
    """
    try:
        value = tool_context.state.get(key, None)
        if value:
            return {"key": key, "value": value}
        else:
            return {"error": f"I don't have '{key}' stored yet. The user hasn't told me this."}
    except Exception as e:
        return {"error": f"Could not recall information: {str(e)}"}

# --- TOOL 4: Simple calculator (with error handling) ---

def calculate(expression: str) -> dict:
    """Evaluates a math expression and returns the result.
    Use this when the user asks for any mathematical calculation.
    Examples: '2 + 3', '100 * 0.18', '(50 + 30) / 4', '2 ** 10'
    """
    try:
        # Safety check: only allow math characters
        allowed_chars = set("0123456789+-*/.() ")
        if not all(c in allowed_chars for c in expression):
            return {"error": "Expression contains invalid characters. Only numbers and math operators are allowed."}
        result = eval(expression)
        return {"expression": expression, "result": str(result)}
    except ZeroDivisionError:
        return {"error": "Cannot divide by zero."}
    except SyntaxError:
        return {"error": f"Invalid math expression: '{expression}'. Please check the format."}
    except Exception as e:
        return {"error": f"Calculation failed: {str(e)}"}

# --- THE AGENT ---

root_agent = Agent(
    name="smart_assistant",
    model="gemini-2.0-flash",
    description="A helpful assistant that can tell time, remember things, and do math",
    instruction="""You are a friendly and helpful personal assistant.

Your capabilities:
- Tell the current time and date (use get_current_time tool)
- Remember things the user tells you (use remember_info tool)
- Recall things the user told you earlier (use recall_info tool)
- Do math calculations (use calculate tool)

Guidelines:
1. When the user tells you their name, city, or any personal info, save it using remember_info.
2. When the user asks you to recall something, use recall_info.
3. When the user asks about time or date, use get_current_time.
4. When the user asks for a calculation, use calculate.
5. Always be warm and friendly. Use the user's name if you know it.
6. If a tool returns an error, explain it to the user in simple language and suggest what they can do.
7. If you don't know something and no tool can help, be honest — say 'I'm not sure about that.'""",
    tools=[get_current_time, remember_info, recall_info, calculate],
)
```

**Notice how this agent follows every rule:**
- Clear, specific instruction with tool guidance
- Descriptive docstrings on every tool
- Try-except in every tool
- Descriptive names everywhere
- State used for reliable memory
- Error messages are helpful, not cryptic

---

## 9.13 — Quick Reference: Error Handling Template

Copy this template whenever you create a new tool:

```python
def your_tool_name(param1: str, param2: int) -> dict:
    """Clear description of what this tool does.
    When to use: [explain when the agent should call this]
    param1: [what this parameter is]
    param2: [what this parameter is]
    Returns: [what the tool returns on success]
    """
    try:
        # Your main logic here
        result = do_your_thing(param1, param2)
        return {"result": result}
    except SpecificError as e:
        # Handle specific known errors first
        return {"error": f"Specific issue: {str(e)}"}
    except Exception as e:
        # Catch everything else
        return {"error": f"Something went wrong: {str(e)}"}
```

---

## 9.14 — Lesson 9 Summary

```
+-----------------------------------------------------+
|              LESSON 9 — KEY TAKEAWAYS               |
|                                                      |
|  ERROR HANDLING:                                     |
|  1. Common errors: bad API key, wrong model name,    |
|     tool crashes, rate limiting                      |
|  2. ALWAYS use try-except in tools                   |
|  3. Return errors as dicts, never let tools crash    |
|  4. The agent can RECOVER from returned errors       |
|                                                      |
|  DEBUGGING:                                          |
|  5. Use "adk web" to visually inspect tool calls     |
|  6. Read logs to trace what happened step by step    |
|  7. Check tool call inputs — the agent might be      |
|     sending wrong data to the tool                   |
|  8. Use the debugging checklist for systematic       |
|     troubleshooting                                  |
|                                                      |
|  BEST PRACTICES:                                     |
|  9. Clear instructions + good docstrings =           |
|     smart agent behavior                             |
|  10. Handle errors in EVERY tool                     |
|  11. Use descriptive names everywhere                |
|  12. Test with web UI before deploying               |
|  13. Keep API keys in .env, never in code            |
|  14. Start simple, add complexity gradually          |
|  15. Use state for reliable memory                   |
|                                                      |
+-----------------------------------------------------+
```

---

> **Type NEXT to continue to Lesson 10: What is Agno?**
