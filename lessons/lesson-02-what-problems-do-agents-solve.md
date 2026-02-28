# Lesson 2: What Problems Do Agents Solve?

> **Course:** Google ADK & Agno — From Zero to Production
> **Part:** 1 — Foundations
> **Difficulty:** Beginner
> **Previous:** [Lesson 1 — What is an AI Agent?](lesson-01-what-is-an-ai-agent.md)

---

## 2.1 — Why Do We Even Need Agents?

Before we start building agents, we need to understand **WHY** they exist.

Let's think about it this way:

> If normal Python scripts work fine, why bother with agents?

Great question. The answer is: **normal scripts DON'T work fine for many real-world problems.**

Let me show you exactly why.

---

## 2.2 — The Problem With Normal Programs

### Example: Building a Customer Support System

Imagine your boss says:

> "Build me a system that handles customer complaints. Customers will message us, and the system should solve their problem."

**Attempt 1: Using if-else (Normal Script)**

```python
# Old way: Hardcoded rules

def handle_complaint(message):
    if "refund" in message:
        return "To request a refund, please visit our returns page."
    elif "shipping" in message:
        return "Shipping takes 5-7 business days."
    elif "broken" in message:
        return "Sorry to hear that. Please send a photo of the item."
    else:
        return "Please contact our support team at support@store.com"
```

### What's wrong with this?

| Problem | Example |
|---------|---------|
| **Too rigid** | Customer says "I want my money back" — no "refund" keyword, so it fails! |
| **Can't understand context** | Customer says "The item arrived broken and I want a refund" — which rule applies? |
| **Can't handle new situations** | Customer asks about a product recall — no rule for that! |
| **Can't take actions** | Even if it identifies the issue, it can't actually process the refund |
| **Doesn't remember** | Customer sends 3 messages — system treats each one as brand new |
| **Maintenance nightmare** | You need 1000+ if-else rules and they STILL won't cover everything |

### This is the fundamental problem:

> **Real-world problems are MESSY, UNPREDICTABLE, and COMPLEX.**
> Normal programs need you to predict every possible situation in advance.
> That's impossible.

---

## 2.3 — What Agents Do Differently

Now let's see how an agent handles the SAME customer support task:

```
Customer: "Hey, I ordered a blue jacket last week but received a red one.
           I need the right one ASAP, I have a trip on Friday."

AGENT THINKS:
  "The customer received the wrong item. They're in a hurry because of a trip.
   I need to:
   1. Find their order
   2. Confirm the mistake
   3. Arrange a replacement with express shipping
   4. Maybe offer a discount for the trouble"

AGENT ACTS:
  -> Calls: lookup_order(customer_id="C1234")
  -> Result: Order #5678, Blue Jacket, shipped Red Jacket (warehouse error)

AGENT THINKS AGAIN:
  "Confirmed. Wrong item was sent. Let me arrange express replacement."

AGENT ACTS:
  -> Calls: create_replacement_order(order_id="5678", shipping="express")
  -> Calls: apply_discount(customer_id="C1234", amount="10%", reason="wrong item")

AGENT RESPONDS:
  "I'm sorry about the mix-up! I can see that a red jacket was sent instead
   of the blue one you ordered. I've already arranged an express replacement
   — it will arrive by Thursday, before your trip. I've also added a 10%
   discount to your account for the inconvenience. Is there anything else
   I can help with?"
```

**No if-else. No hardcoded rules. The agent UNDERSTOOD the problem, REASONED about the solution, and TOOK ACTION.**

---

## 2.4 — The 5 Types of Problems Agents Solve

Agents are best at solving problems that have these characteristics:

### Problem Type 1: Tasks That Need UNDERSTANDING

> "Read this 50-page contract and tell me if there are any risky clauses."

- A normal program can't "understand" a contract
- An agent uses its AI brain to read, comprehend, and analyze

**Real examples:**
- Analyzing customer emails to detect sentiment (happy, angry, confused)
- Reading resumes to find the best candidates
- Understanding a bug report to figure out what went wrong

---

### Problem Type 2: Tasks That Need MULTIPLE STEPS

> "Research the top 5 competitors, compare their pricing, and create a report."

- This isn't a single action — it's a CHAIN of actions
- The agent needs to plan the steps and execute them in order

**Real examples:**
- Data analysis: Get data -> Clean it -> Analyze -> Create charts -> Write summary
- Trip planning: Find flights -> Find hotels -> Check reviews -> Create itinerary
- Code review: Read code -> Find bugs -> Suggest fixes -> Explain reasoning

```
Normal program:  Step 1 -> Step 2 -> Step 3  (you define every step)
Agent:           Goal -> Agent figures out steps -> Executes them
```

---

### Problem Type 3: Tasks That Need DECISIONS

> "Look at our sales data and recommend which products we should discontinue."

- The agent needs to ANALYZE data and make a JUDGMENT
- Different situations need different decisions

**Real examples:**
- Should this email be flagged as spam? (analyze content, check sender, decide)
- Which server should handle this request? (check load, location, capacity, decide)
- Is this transaction fraudulent? (check patterns, history, amount, decide)

---

### Problem Type 4: Tasks That Need TOOLS

> "Check the weather, find a restaurant nearby, and make a reservation for 7 PM."

- The agent needs to USE external services
- Each tool gives different information
- The agent combines results from multiple tools

**Real examples:**
- Checking inventory across multiple warehouses (calls multiple APIs)
- Generating a report using data from a database + charts from a charting API
- Sending personalized emails after reading customer data from a CRM

```
Without tools:    Agent can only GUESS answers (like a chatbot)
With tools:       Agent gets REAL, CURRENT data and takes REAL actions
```

---

### Problem Type 5: Tasks That Need ADAPTATION

> "Monitor our website. If it goes down, try restarting the server.
>  If that doesn't work, alert the engineering team."

- The agent needs to REACT to changing situations
- If Plan A fails, try Plan B
- This is impossible with simple if-else because you can't predict every failure

**Real examples:**
- Debugging code: Try fix A -> still broken -> try fix B -> works!
- Customer support: Offer solution 1 -> customer says no -> offer solution 2
- Data pipeline: Source A is down -> switch to Source B -> continue processing

---

## 2.5 — When Should You NOT Use an Agent?

Agents are powerful, but they're NOT always the right choice.

**DON'T use an agent when:**

| Situation | Why Not | What to Use Instead |
|-----------|---------|-------------------|
| Simple calculation | `2 + 2` doesn't need thinking | Normal function |
| Fixed workflow that never changes | Same steps every time, no decisions needed | Simple script or cron job |
| Speed is critical (milliseconds) | Agents take time to think (seconds) | Direct API call |
| You need 100% predictable output | Agents can give slightly different answers each time | Rule-based system |
| Budget is very tight | LLM API calls cost money | Simpler alternatives |

### The Golden Rule:

> **Use an agent when the task requires THINKING or ADAPTING.**
> If the task is the same every single time, a simple script is better.

---

## 2.6 — A Side-by-Side Comparison

Let's look at the same task done THREE different ways:

### Task: "Get today's weather and send a morning email to the team"

---

### Way 1: Hardcoded Python Script

```python
# You have to write EVERY step manually
# If anything changes, you have to edit the code

import requests
import smtplib

# Step 1: Get weather (you hardcode the city)
weather = requests.get("https://api.weather.com/chennai").json()
temp = weather["temperature"]

# Step 2: Create email (you write the exact template)
body = f"Good morning team! Today's weather: {temp} degrees."

# Step 3: Send email (you hardcode recipients)
server = smtplib.SMTP("smtp.gmail.com", 587)
server.sendmail("you@gmail.com", "team@company.com", body)
```

**Problems:**
- City is hardcoded (what if your team is in multiple cities?)
- Email template is fixed (what if it's raining and you want to add "carry an umbrella"?)
- If the weather API fails, the whole script crashes
- If you want to add a news summary too, you rewrite everything

---

### Way 2: AI Chatbot (No Tools)

```
You: "What's the weather in Chennai?"
Chatbot: "I don't have access to real-time weather data, but Chennai
          typically has warm weather around 28-34 degrees..."
```

**Problems:**
- It's GUESSING, not checking real data
- It can't send emails
- It can't actually DO anything — just talk

---

### Way 3: AI Agent (With Tools)

```
You: "Check the weather for all team locations and send everyone
      a personalized morning email."

Agent THINKS: "I need to:
  1. Get the team member list
  2. Find each person's city
  3. Get weather for each city
  4. Write personalized emails
  5. Send them"

Agent ACTS:
  -> get_team_members() -> ["Raj (Chennai)", "Priya (Mumbai)", "Alex (Bangalore)"]
  -> get_weather("Chennai") -> "32 degrees, sunny"
  -> get_weather("Mumbai") -> "28 degrees, rainy"
  -> get_weather("Bangalore") -> "24 degrees, cloudy"
  -> send_email("Raj", "Good morning! It's 32 and sunny in Chennai. Stay hydrated!")
  -> send_email("Priya", "Good morning! It's 28 and rainy in Mumbai. Carry an umbrella!")
  -> send_email("Alex", "Good morning! It's 24 and cloudy in Bangalore. Nice day ahead!")

Agent RESPONDS: "Done! Sent personalized weather emails to all 3 team members."
```

**Benefits:**
- Handled multiple cities automatically
- Personalized each email based on weather conditions
- If one API fails, it can try again or skip and continue
- Tomorrow, if you say "also add news headlines", the agent just adds a step

---

## 2.7 — Real Business Problems That Need Agents

Here are actual problems companies are solving with agents RIGHT NOW:

### 1. E-commerce — Order Management
```
Problem:  Customer says "Where's my order?"
Agent:    Looks up order -> checks shipping status -> sees it's delayed
          -> creates a new shipping label -> emails the customer
          -> logs the issue in the support system
```

### 2. Healthcare — Appointment Scheduling
```
Problem:  Patient says "I need to see a dermatologist next week"
Agent:    Checks available dermatologists -> finds open slots
          -> checks patient's insurance -> books the appointment
          -> sends confirmation SMS
```

### 3. Finance — Expense Reports
```
Problem:  Employee uploads receipts
Agent:    Reads each receipt (OCR) -> categorizes expenses
          -> checks company policy -> flags anything over budget
          -> creates expense report -> sends for approval
```

### 4. HR — Resume Screening
```
Problem:  500 resumes received for a job posting
Agent:    Reads each resume -> extracts skills, experience
          -> compares with job requirements -> ranks candidates
          -> sends top 20 to hiring manager with summary
```

### 5. DevOps — Incident Response
```
Problem:  Server alert at 3 AM
Agent:    Reads the alert -> checks server logs -> identifies the issue
          -> tries automatic fix -> if it works, logs it
          -> if it doesn't, wakes up the on-call engineer
```

---

## 2.8 — Where Google ADK and Agno Come In

Now you might be thinking:

> "Okay, agents are cool. But building all of this from scratch sounds hard."

You're right. Building an agent from scratch means you'd have to:

1. Connect to an AI model (Gemini, GPT, etc.)
2. Build the agent loop (think -> act -> observe)
3. Create a tool system (register tools, call them, handle errors)
4. Build memory management
5. Handle errors, retries, timeouts
6. Manage multi-agent communication
7. Add logging, monitoring, etc.

**That's A LOT of work.**

This is where **frameworks** come in:

> **A framework is a pre-built toolkit that handles the hard parts for you, so you can focus on building YOUR agent's logic.**

| Framework | Made By | Best For |
|-----------|---------|----------|
| **Google ADK** | Google | Building agents with Google's AI (Gemini), tightly integrated with Google Cloud |
| **Agno** | Agno (open source) | Building fast, flexible, model-agnostic agents (works with any AI model) |

Think of it like this:
- Building agents WITHOUT a framework = Building a house brick by brick
- Building agents WITH a framework = Using prefab walls and just designing the layout

**In the next lessons, we'll dive deep into BOTH frameworks.**

---

## 2.9 — Lesson 2 Summary

```
+-----------------------------------------------------+
|              LESSON 2 — KEY TAKEAWAYS               |
|                                                     |
|  1. Normal programs fail at messy, unpredictable    |
|     real-world problems.                            |
|                                                     |
|  2. Agents solve 5 types of problems:               |
|     - Tasks needing UNDERSTANDING                   |
|     - Tasks needing MULTIPLE STEPS                  |
|     - Tasks needing DECISIONS                       |
|     - Tasks needing TOOLS                           |
|     - Tasks needing ADAPTATION                      |
|                                                     |
|  3. Don't use agents for simple, fixed,             |
|     predictable tasks. Use normal scripts.          |
|                                                     |
|  4. Agents are used in real businesses:             |
|     support, healthcare, finance, HR, DevOps.       |
|                                                     |
|  5. Frameworks like Google ADK and Agno make        |
|     building agents much easier.                    |
|                                                     |
+-----------------------------------------------------+
```

---

## 2.10 — What's Coming Next?

In **Lesson 3**, we will learn:
- The difference between a normal Python script, an AI agent, and an agent framework
- We'll write a simple example of each so you can SEE the difference
- This will set us up perfectly before we start building real agents

---

> **Type NEXT to continue to Lesson 3: Scripts vs Agents vs Frameworks**
