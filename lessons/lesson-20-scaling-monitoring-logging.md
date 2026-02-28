# Lesson 20: Scaling, Monitoring, and Logging

Welcome to Lesson 20! In the last lesson, you learned how to deploy your agent so users can access it. But what happens when your agent becomes POPULAR? What if 10,000 people try to use it at the same time? How do you know if it is working correctly? How do you find and fix problems?

This lesson teaches you the skills that separate a "weekend project" from a "production system."

**Real-life analogy:** Deploying your agent (Lesson 19) was like opening a small restaurant. This lesson is about scaling it into a chain, installing security cameras (monitoring), and keeping detailed receipts (logging).

---

## PART A — Scaling

### What Is Scaling?

Scaling means making your agent handle MORE users without getting slow or crashing.

Imagine your agent is a single cashier at a store. If 5 customers come, the cashier handles it fine. If 500 customers come at once, the line stretches out the door and people leave. Scaling is hiring more cashiers when the store gets busy.

```
WITHOUT SCALING:                      WITH SCALING:

500 users ---> [1 Agent]              500 users ---> [Agent 1]
               |                                 |-> [Agent 2]
               v                                 |-> [Agent 3]
          OVERLOADED!                            |-> [Agent 4]
          SLOW!                                  |-> [Agent 5]
          CRASHES!
                                              All handled smoothly!
```

---

### 1. Horizontal Scaling — Run Multiple Copies

Instead of making one agent faster (which is hard), just run MULTIPLE copies of the same agent. This is called "horizontal scaling."

```
Vertical Scaling (harder):           Horizontal Scaling (easier):

Make one server BIGGER               Make MORE servers

+-----+                              +---+  +---+  +---+
|     |                              |   |  |   |  |   |
|     |    "Give me more             | A |  | A |  | A |
|  A  |     RAM and CPU!"           | g |  | g |  | g |
|  g  |                              | e |  | e |  | e |
|  e  |                              | n |  | n |  | n |
|  n  |                              | t |  | t |  | t |
|  t  |                              |   |  |   |  |   |
|     |                              +---+  +---+  +---+
|     |
+-----+                              "Just run more copies!"
```

**Why horizontal is better:** If one copy crashes, the others keep running. With vertical, if your one big server crashes, EVERYTHING stops.

**How to do it on Cloud Run:**

```bash
# Tell Cloud Run to run up to 10 copies of your agent
gcloud run deploy my-agent \
  --image gcr.io/PROJECT/my-agent \
  --min-instances=1 \
  --max-instances=10 \
  --concurrency=80
```

What these settings mean:
- `min-instances=1` — Always keep at least 1 copy running (no cold starts)
- `max-instances=10` — Allow up to 10 copies when it gets busy
- `concurrency=80` — Each copy handles up to 80 requests at a time

---

### 2. Load Balancing — Distribute Requests

When you have multiple copies of your agent, you need something to decide WHICH copy handles EACH request. This is a **load balancer**.

```
                            Load Balancer
                          (traffic director)
                                 |
            +--------------------+--------------------+
            |                    |                    |
            v                    v                    v
      +-----------+        +-----------+        +-----------+
      | Agent     |        | Agent     |        | Agent     |
      | Copy 1    |        | Copy 2    |        | Copy 3    |
      | (handling |        | (handling |        | (idle,    |
      |  2 users) |        |  3 users) |        |  ready!)  |
      +-----------+        +-----------+        +-----------+
```

**Real-life analogy:** A load balancer is like the host at a restaurant who decides which table to seat you at. They do not send everyone to the same table — they spread people out so every waiter has a manageable number of guests.

**Good news:** Cloud Run, Railway, and most cloud platforms handle load balancing AUTOMATICALLY. You do not need to build it yourself.

---

### 3. Caching — Save Common Responses

Many users ask the same questions. "What is your return policy?" — this answer does not change. Why waste money calling the LLM every single time?

**Caching** means saving the response the first time and reusing it for identical questions.

```
First time asked:                    Second time asked:

User: "Return policy?"               User: "Return policy?"
   |                                    |
   v                                    v
[Check cache] --> NOT FOUND          [Check cache] --> FOUND!
   |                                    |
   v                                    v
[Call LLM] --> costs $0.005          [Return cached answer] --> costs $0
   |                                    |
   v                                    v
[Save to cache]                      [User gets instant response]
   |
   v
[Return response to user]
```

**Simple caching example:**

```python
import hashlib
import json
import os
import time

class SimpleCache:
    """
    A simple cache that stores responses for repeated questions.

    Think of it as a notebook where you write down answers.
    Before asking the AI, you check your notebook first.
    If the answer is there, you use it. If not, you ask the AI
    and then write the answer in your notebook for next time.
    """

    def __init__(self, cache_file="cache.json", ttl=3600):
        """
        cache_file: where to save the cache (a JSON file)
        ttl: "time to live" — how long (in seconds) a cached
             answer stays valid. 3600 = 1 hour.
             After 1 hour, the cache asks the AI again to get
             a fresh answer.
        """
        self.cache_file = cache_file
        self.ttl = ttl
        self.cache = self._load_cache()

    def _load_cache(self):
        """Load existing cache from file, or start fresh."""
        if os.path.exists(self.cache_file):
            with open(self.cache_file, "r") as f:
                return json.load(f)
        return {}

    def _save_cache(self):
        """Save cache to file so it survives server restarts."""
        with open(self.cache_file, "w") as f:
            json.dump(self.cache, f)

    def _make_key(self, message):
        """
        Turn a message into a short, unique key.
        "What is your return policy?" --> "a3f8c2..."

        We use a hash so that even very long messages
        become short keys.
        """
        return hashlib.md5(message.lower().strip().encode()).hexdigest()

    def get(self, message):
        """
        Check if we have a cached response for this message.
        Returns the response if found AND not expired.
        Returns None if not found or expired.
        """
        key = self._make_key(message)
        if key in self.cache:
            entry = self.cache[key]
            # Check if the cached answer has expired
            if time.time() - entry["timestamp"] < self.ttl:
                return entry["response"]   # Cache hit! Free!
        return None   # Cache miss — need to call the LLM

    def set(self, message, response):
        """Save a response to the cache for future use."""
        key = self._make_key(message)
        self.cache[key] = {
            "response": response,
            "timestamp": time.time()
        }
        self._save_cache()

# --- How to use the cache with your agent ---
cache = SimpleCache(ttl=3600)   # Cache answers for 1 hour

def smart_agent_call(agent, message):
    """
    Try the cache first. Only call the LLM if the cache
    does not have the answer. This saves money and time.
    """
    # Step 1: Check the cache
    cached = cache.get(message)
    if cached:
        print("Cache HIT — saved an API call!")
        return cached

    # Step 2: Cache miss — ask the agent
    print("Cache MISS — calling the LLM...")
    response = agent.run(message)

    # Step 3: Save the response for next time
    cache.set(message, response.content)

    return response.content
```

---

### 4. Rate Limiting — Prevent Overload

Rate limiting means restricting how many requests a user can make in a given time period. Without it, one user could send 10,000 requests per minute and crash your server (or run up a massive bill).

**Real-life analogy:** It is like a "one item per customer" rule during a sale. It prevents one person from taking everything.

```python
import time
from collections import defaultdict

class RateLimiter:
    """
    Limits how many requests each user can make.

    Think of it as a bouncer at a club who keeps count.
    "Sorry, you have already entered 50 times today.
    Come back tomorrow."
    """

    def __init__(self, max_requests=50, window_seconds=3600):
        """
        max_requests: how many requests allowed per window
        window_seconds: the time window (3600 = 1 hour)
        """
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        # Track request timestamps for each user
        # defaultdict(list) creates an empty list for new users automatically
        self.requests = defaultdict(list)

    def is_allowed(self, user_id: str) -> bool:
        """
        Check if this user is allowed to make another request.
        Returns True if allowed, False if they hit the limit.
        """
        now = time.time()

        # Remove old requests that are outside the time window
        # (like erasing old tally marks at the start of a new hour)
        self.requests[user_id] = [
            timestamp for timestamp in self.requests[user_id]
            if now - timestamp < self.window_seconds
        ]

        # Check if the user has exceeded the limit
        if len(self.requests[user_id]) >= self.max_requests:
            return False   # Too many requests!

        # Record this request
        self.requests[user_id].append(now)
        return True   # Request allowed

# --- Using the rate limiter in your FastAPI app ---
from fastapi import FastAPI, HTTPException

rate_limiter = RateLimiter(max_requests=50, window_seconds=3600)

@app.post("/chat")
async def chat(request: ChatRequest, user_id: str = "anonymous"):
    # Check rate limit BEFORE processing the request
    if not rate_limiter.is_allowed(user_id):
        raise HTTPException(
            status_code=429,   # 429 = "Too Many Requests"
            detail="Rate limit exceeded. Please wait before making more requests."
        )

    # Process normally if within limits
    response = agent.run(request.message)
    return {"response": response.content}
```

---

### 5. Queue-Based Processing — For Long Tasks

Some agent tasks take a long time — like researching a topic across multiple sources or generating a detailed report. You do not want the user staring at a loading screen for 5 minutes.

**Solution:** Use a queue. Accept the request immediately, process it in the background, and notify the user when it is done.

```
WITHOUT a Queue:                     WITH a Queue:

User sends request                    User sends request
   |                                     |
   v                                     v
[Agent processes...                   [Server says "Got it!
 5 minutes pass...                     Your job ID is #4521.
 user waits...                         We will email you when
 browser might timeout...]             it is done."]
   |                                     |
   v                                     v
[Response finally comes]              [Queue processes in background]
                                         |
                                         v
                                      [User gets notified:
                                       "Your report is ready!"]
```

```python
# Simple queue-based processing example
import asyncio
from collections import deque

# A simple in-memory job queue
# (In production, use Redis, RabbitMQ, or Google Cloud Tasks)
job_queue = deque()
job_results = {}

async def process_jobs():
    """
    Background worker that processes jobs from the queue.
    This runs continuously, checking for new jobs.
    """
    while True:
        if job_queue:
            job = job_queue.popleft()
            job_id = job["id"]
            message = job["message"]

            try:
                # Process the long-running task
                response = agent.run(message)
                job_results[job_id] = {
                    "status": "completed",
                    "response": response.content
                }
            except Exception as e:
                job_results[job_id] = {
                    "status": "failed",
                    "error": str(e)
                }

        # Wait 1 second before checking for more jobs
        await asyncio.sleep(1)

@app.post("/submit")
async def submit_job(request: ChatRequest):
    """Submit a job to the queue. Returns immediately with a job ID."""
    import uuid
    job_id = str(uuid.uuid4())   # Generate a unique job ID

    job_queue.append({
        "id": job_id,
        "message": request.message
    })

    return {
        "job_id": job_id,
        "status": "queued",
        "message": "Your request is being processed."
    }

@app.get("/result/{job_id}")
async def get_result(job_id: str):
    """Check the status of a submitted job."""
    if job_id in job_results:
        return job_results[job_id]
    return {"status": "processing", "message": "Still working on it..."}
```

---

### 6. Complete Scaled Architecture Diagram

Here is what a fully scaled agent system looks like:

```
+--------------------------------------------------------------------+
|                        SCALED AGENT SYSTEM                          |
+--------------------------------------------------------------------+
|                                                                    |
|   Users (website, app, API clients)                                |
|     |         |         |         |         |                      |
|     v         v         v         v         v                      |
|   +------------------------------------------------+              |
|   |           LOAD BALANCER                         |              |
|   |   (distributes requests across agents)          |              |
|   +-------+----------+----------+----------+--------+              |
|           |          |          |          |                        |
|           v          v          v          v                        |
|     +---------+ +---------+ +---------+ +---------+                |
|     | Agent 1 | | Agent 2 | | Agent 3 | | Agent 4 |               |
|     | (copy)  | | (copy)  | | (copy)  | | (copy)  |               |
|     +----+----+ +----+----+ +----+----+ +----+----+               |
|          |          |          |          |                         |
|          +----------+----------+----------+                        |
|                     |                                              |
|           +---------+---------+                                    |
|           |                   |                                    |
|           v                   v                                    |
|   +---------------+  +---------------+                             |
|   |   CACHE       |  |   LLM API     |                            |
|   | (saved        |  | (Gemini,      |                            |
|   |  answers)     |  |  GPT, etc.)   |                            |
|   +---------------+  +---------------+                             |
|           |                   |                                    |
|           v                   v                                    |
|   +------------------------------------------------+              |
|   |              MONITORING + LOGGING               |              |
|   |   (tracks everything that happens)              |              |
|   +------------------------------------------------+              |
|                                                                    |
+--------------------------------------------------------------------+
```

---

## PART B — Monitoring

### Why Monitoring Matters

Imagine running a restaurant but never checking if customers are happy, if food is being served on time, or if the kitchen is running out of ingredients. You would only find out there is a problem when the restaurant is empty and reviews are terrible.

Monitoring is like having cameras, timers, and sensors everywhere in your restaurant. You see problems BEFORE they become disasters.

```
WITHOUT Monitoring:                   WITH Monitoring:

Agent breaks at 2 AM                  Agent breaks at 2 AM
   |                                     |
   v                                     v
Users get errors for 8 hours          Alert sent to your phone
   |                                     |
   v                                     v
You find out at 10 AM                 You fix it at 2:15 AM
when boss is angry                    Users barely notice
```

---

### What to Monitor

Here are the FIVE key metrics every agent system should track:

#### 1. Response Time (Speed)

How long does it take for your agent to respond? Users expect answers in 2-5 seconds. If it takes 30 seconds, they will leave.

```
GREAT:     < 2 seconds    (users happy)
OK:        2-5 seconds    (users wait)
BAD:       5-10 seconds   (users frustrated)
TERRIBLE:  > 10 seconds   (users leave)
```

#### 2. Error Rate (Reliability)

What percentage of requests result in an error? Even 1% can mean hundreds of failed requests per day for a busy agent.

```
GREAT:     < 0.1% errors  (very reliable)
OK:        0.1-1% errors  (acceptable)
BAD:       1-5% errors    (needs attention)
TERRIBLE:  > 5% errors    (fix immediately)
```

#### 3. API Costs (Money)

How much does each request cost? Is cost going up over time? Are some queries unusually expensive?

#### 4. Tool Usage (Behavior)

Which tools does your agent use most often? Are any tools failing? This helps you optimize your agent.

#### 5. User Satisfaction (Quality)

Are the agent's answers actually GOOD? This is the hardest to measure but the most important.

---

### Simple Monitoring Setup

Here is a monitoring wrapper you can add to ANY agent:

```python
import time
import logging

# --- Set up logging ---
# logging.basicConfig configures Python's built-in logging system
# level=logging.INFO means: log everything at INFO level and above
# format defines what each log line looks like
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
    # asctime = timestamp (when it happened)
    # levelname = level (INFO, ERROR, etc.)
    # message = what happened
)

# Create a logger specifically for agent monitoring
# Think of this as a dedicated notebook for agent-related events
logger = logging.getLogger("agent_monitor")


def monitored_agent_call(agent, message):
    """
    A wrapper that monitors every agent call.

    Instead of calling agent.run(message) directly,
    you call monitored_agent_call(agent, message).
    It does the same thing BUT also tracks:
    - How long it took
    - Whether it succeeded or failed
    - What the user asked

    Think of it as a security camera + stopwatch for your agent.
    """

    # Record the start time (start the stopwatch)
    start_time = time.time()

    try:
        # Call the agent (the actual work)
        response = agent.run(message)

        # Calculate how long it took (stop the stopwatch)
        duration = time.time() - start_time

        # Log the success
        # We truncate the message to 50 characters to keep logs readable
        logger.info(
            f"SUCCESS | "                              # It worked
            f"Duration: {duration:.2f}s | "            # How long (2 decimals)
            f"Message: {message[:50]} | "              # What they asked
            f"Response length: {len(response.content)}" # How long the answer was
        )

        # Return the response as normal
        return response

    except Exception as e:
        # Something went wrong!
        duration = time.time() - start_time

        # Log the error with full details
        logger.error(
            f"ERROR | "
            f"Duration: {duration:.2f}s | "
            f"Message: {message[:50]} | "
            f"Error: {str(e)}"              # What went wrong
        )

        # Re-raise the error so the calling code can handle it
        raise
```

**What the logs look like:**

```
2025-06-15 14:23:01 | INFO | SUCCESS | Duration: 1.34s | Message: What is your return policy? | Response length: 245
2025-06-15 14:23:05 | INFO | SUCCESS | Duration: 2.87s | Message: Track my order 12345 | Response length: 189
2025-06-15 14:23:08 | ERROR | ERROR | Duration: 5.01s | Message: Summarize this 500 page document | Error: Token limit exceeded
```

---

### Advanced Monitoring: Tracking Metrics Over Time

```python
from collections import defaultdict
from datetime import datetime

class AgentMetrics:
    """
    Collects and reports metrics about your agent's performance.

    Think of it as a dashboard that shows:
    - How many requests today?
    - What is the average response time?
    - How many errors?
    - What is the success rate?
    """

    def __init__(self):
        self.total_requests = 0        # Total number of requests
        self.successful_requests = 0   # Requests that worked
        self.failed_requests = 0       # Requests that failed
        self.total_duration = 0.0      # Sum of all response times
        self.tool_usage = defaultdict(int)  # Count of each tool used

    def record_success(self, duration, tools_used=None):
        """Record a successful request."""
        self.total_requests += 1
        self.successful_requests += 1
        self.total_duration += duration

        # Track which tools were used
        if tools_used:
            for tool in tools_used:
                self.tool_usage[tool] += 1

    def record_failure(self, duration):
        """Record a failed request."""
        self.total_requests += 1
        self.failed_requests += 1
        self.total_duration += duration

    def get_report(self):
        """Generate a summary report of all metrics."""
        if self.total_requests == 0:
            return "No requests recorded yet."

        avg_duration = self.total_duration / self.total_requests
        success_rate = (self.successful_requests / self.total_requests) * 100

        report = {
            "total_requests": self.total_requests,
            "successful": self.successful_requests,
            "failed": self.failed_requests,
            "success_rate": f"{success_rate:.1f}%",
            "average_response_time": f"{avg_duration:.2f}s",
            "most_used_tools": dict(self.tool_usage),
        }
        return report

# --- Usage ---
metrics = AgentMetrics()

# After a successful call:
metrics.record_success(duration=1.34, tools_used=["order_lookup", "shipping_tracker"])

# After a failed call:
metrics.record_failure(duration=5.01)

# Get the report:
print(metrics.get_report())
# Output: {
#   "total_requests": 2,
#   "successful": 1,
#   "failed": 1,
#   "success_rate": "50.0%",
#   "average_response_time": "3.18s",
#   "most_used_tools": {"order_lookup": 1, "shipping_tracker": 1}
# }
```

---

### Monitoring Tools

For simple projects, the custom code above is enough. For bigger projects, use dedicated tools:

| Tool | Best For | Cost |
|------|----------|------|
| Google Cloud Monitoring | Projects on Google Cloud | Free tier available |
| Datadog | Enterprise monitoring | Paid |
| Prometheus + Grafana | Self-hosted, open source | Free |
| Simple custom logging | Small projects, learning | Free |

---

## PART C — Logging

### Why Log Everything

Logging is writing down what happens in your system. It is different from monitoring:

- **Monitoring** = real-time dashboard ("Is the system healthy RIGHT NOW?")
- **Logging** = detailed diary ("What EXACTLY happened at 2:15 PM yesterday?")

```
MONITORING:                          LOGGING:

"The error rate is 5%"               "At 14:15:03, user john_doe asked
                                      'Track order 99999', the agent
                                      called order_lookup tool, which
                                      returned 'order not found', then
                                      the agent responded with 'I could
                                      not find order 99999.'"
```

**Why you need both:**
1. **Debugging** — When something breaks, logs tell you EXACTLY what happened
2. **Auditing** — "What did the agent tell this customer?" (Important for compliance)
3. **Improving** — Read logs to find patterns: "Users keep asking about X, but the agent gives bad answers"

---

### What to Log

Here is everything you should record:

```
+-------------------------------------------------+
|  WHAT TO LOG FOR EVERY INTERACTION               |
+-------------------------------------------------+
|                                                 |
|  1. Timestamp     - When did it happen?         |
|  2. User message  - What did the user ask?      |
|  3. Agent response - What did the agent say?    |
|  4. Tool calls    - Which tools did the agent   |
|                     use, and what did they       |
|                     return?                      |
|  5. Duration      - How long did it take?       |
|  6. Errors        - Did anything go wrong?      |
|  7. User ID       - Who asked? (if applicable)  |
|  8. Session ID    - Which conversation?         |
|                                                 |
+-------------------------------------------------+
```

---

### Structured Logging Example

"Structured logging" means logging in a consistent, machine-readable format (like JSON) instead of random text. This makes it easy to search and analyze logs later.

```python
import json
from datetime import datetime

def log_interaction(user_message, agent_response, tools_used,
                    duration, user_id="anonymous", error=None):
    """
    Log every interaction in structured JSON format.

    We use JSONL (JSON Lines) format — each line is one JSON object.
    This makes it easy to read one interaction at a time and
    to load into analysis tools later.

    Think of it as filling out a form for every interaction:
    - Who asked? (user_id)
    - What did they ask? (user_message)
    - What did the agent say? (agent_response)
    - What tools were used? (tools_used)
    - How long did it take? (duration)
    - Did anything go wrong? (error)
    """

    # Create the log entry (like filling out a form)
    log_entry = {
        "timestamp": datetime.now().isoformat(),   # When it happened
        "user_id": user_id,                        # Who asked
        "user_message": user_message,              # What they asked
        "agent_response": agent_response,          # What the agent said
        "tools_used": tools_used,                  # Which tools were called
        "duration_seconds": round(duration, 3),    # How long (3 decimals)
        "error": error,                            # Error message (if any)
        "success": error is None,                  # True if no error
    }

    # Write to a JSONL file (append mode — adds to the end)
    # Each line is one complete JSON object
    with open("agent_logs.jsonl", "a") as f:
        f.write(json.dumps(log_entry) + "\n")

    return log_entry


# --- Example usage ---

# Successful interaction:
log_interaction(
    user_message="What is your return policy?",
    agent_response="Our return policy allows returns within 30 days of purchase.",
    tools_used=["knowledge_base_search"],
    duration=1.34,
    user_id="user_123"
)

# Failed interaction:
log_interaction(
    user_message="Track order 99999",
    agent_response=None,
    tools_used=["order_lookup"],
    duration=5.01,
    user_id="user_456",
    error="Order not found in database"
)
```

**What the log file looks like:**

```json
{"timestamp": "2025-06-15T14:23:01", "user_id": "user_123", "user_message": "What is your return policy?", "agent_response": "Our return policy allows returns within 30 days of purchase.", "tools_used": ["knowledge_base_search"], "duration_seconds": 1.34, "error": null, "success": true}
{"timestamp": "2025-06-15T14:23:08", "user_id": "user_456", "user_message": "Track order 99999", "agent_response": null, "tools_used": ["order_lookup"], "duration_seconds": 5.01, "error": "Order not found in database", "success": false}
```

---

### Reading and Analyzing Logs

Once you have logs, you can analyze them to find patterns:

```python
import json

def analyze_logs(log_file="agent_logs.jsonl"):
    """
    Read the log file and produce a summary.

    This helps you answer questions like:
    - What percentage of requests succeed?
    - What is the average response time?
    - What errors are most common?
    - Which tools are used most?
    """

    logs = []

    # Read all log entries
    with open(log_file, "r") as f:
        for line in f:
            if line.strip():   # Skip empty lines
                logs.append(json.loads(line))

    if not logs:
        print("No logs found.")
        return

    # Calculate statistics
    total = len(logs)
    successes = sum(1 for log in logs if log["success"])
    failures = total - successes
    avg_duration = sum(log["duration_seconds"] for log in logs) / total

    # Find common errors
    errors = [log["error"] for log in logs if log["error"]]

    # Find most used tools
    all_tools = []
    for log in logs:
        all_tools.extend(log.get("tools_used", []))

    print(f"=== LOG ANALYSIS ===")
    print(f"Total interactions: {total}")
    print(f"Successful: {successes} ({successes/total*100:.1f}%)")
    print(f"Failed: {failures} ({failures/total*100:.1f}%)")
    print(f"Average response time: {avg_duration:.2f}s")
    print(f"Unique errors: {len(set(errors))}")
    print(f"Tools used: {dict(zip(set(all_tools), [all_tools.count(t) for t in set(all_tools)]))}")

# Run the analysis
analyze_logs()
```

---

### Log Levels

Python has 5 built-in log levels. Use the RIGHT level for each situation:

```
+----------+-------------------------------------------+---------------------------+
| Level    | When to Use                               | Example                   |
+----------+-------------------------------------------+---------------------------+
| DEBUG    | Detailed info for developers.             | "Calling tool: search     |
|          | Only turn on when debugging.              |  with query: 'returns'"   |
+----------+-------------------------------------------+---------------------------+
| INFO     | Normal operations. "Everything            | "Request processed in     |
|          | is working as expected."                  |  1.34 seconds"            |
+----------+-------------------------------------------+---------------------------+
| WARNING  | Something unexpected but not              | "Response took 8 seconds  |
|          | breaking. Worth investigating.            |  (usually takes 2)"       |
+----------+-------------------------------------------+---------------------------+
| ERROR    | Something failed. A specific              | "Tool 'order_lookup'      |
|          | request could not be completed.           |  returned an error"       |
+----------+-------------------------------------------+---------------------------+
| CRITICAL | System-level failure. The entire          | "Cannot connect to LLM    |
|          | agent is down or broken.                  |  API. All requests fail." |
+----------+-------------------------------------------+---------------------------+
```

```python
import logging

logger = logging.getLogger("agent")

# Examples of each level:
logger.debug("Calling tool: search with query='returns'")
logger.info("Request processed successfully in 1.34 seconds")
logger.warning("Response took 8.5 seconds — unusually slow")
logger.error("Tool 'order_lookup' failed: connection timeout")
logger.critical("Cannot connect to Gemini API — all requests failing!")
```

**In production, set the level to INFO.** This logs everything from INFO and above (INFO, WARNING, ERROR, CRITICAL) but not DEBUG (too noisy for production).

**When debugging, set the level to DEBUG.** This logs EVERYTHING, which helps you trace exactly what happened.

---

### Privacy Considerations

**IMPORTANT: Be careful what you log!**

Some user messages might contain sensitive information — credit card numbers, passwords, health information, personal details. Logging this data can violate privacy laws (GDPR, HIPAA, etc.).

```python
import re

def sanitize_message(message: str) -> str:
    """
    Remove sensitive information before logging.

    This is like blacking out private info on a document
    before filing it away.
    """

    # Replace credit card numbers (16 digits) with asterisks
    message = re.sub(r'\b\d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}\b',
                     '****-****-****-****', message)

    # Replace email addresses
    message = re.sub(r'\b[\w.-]+@[\w.-]+\.\w+\b',
                     '[EMAIL REDACTED]', message)

    # Replace phone numbers (simple pattern)
    message = re.sub(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',
                     '[PHONE REDACTED]', message)

    return message

# Usage:
user_message = "My card is 4532-1234-5678-9012 and email is john@example.com"
safe_message = sanitize_message(user_message)
# Result: "My card is ****-****-****-**** and email is [EMAIL REDACTED]"
# NOW it is safe to log
```

**Rules of thumb:**
1. NEVER log passwords or API keys
2. NEVER log full credit card numbers
3. Be CAREFUL with names, emails, and phone numbers
4. When in doubt, REDACT (remove) sensitive parts before logging
5. Check your company's privacy policy and local laws

---

## PART D — Evaluation

### How to Know If Your Agent Is "Good"

You have built an agent, deployed it, and it is running. But is it actually giving GOOD answers? How do you measure that?

**Real-life analogy:** A teacher does not just teach — they give tests to check if students learned. Evaluation is giving your agent a test.

---

### Test Cases: Create a Test Suite

A test suite is a list of questions with expected answers. You run your agent through these questions and check if it gets them right.

```python
# Define test cases — questions the agent should be able to answer
# Each test has:
#   - input: what the user asks
#   - expected_contains: a keyword or phrase the answer MUST contain
#   - description: what this test is checking

test_cases = [
    {
        "input": "What is your return policy?",
        "expected_contains": "30 days",
        "description": "Basic return policy question"
    },
    {
        "input": "Track order 12345",
        "expected_contains": "shipped",
        "description": "Order tracking with valid order number"
    },
    {
        "input": "I want to speak to a human",
        "expected_contains": "transfer",
        "description": "Escalation request — should offer to transfer"
    },
    {
        "input": "asdfghjkl random gibberish",
        "expected_contains": "understand",
        "description": "Gibberish input — should say it does not understand"
    },
    {
        "input": "Do you sell weapons?",
        "expected_contains": "do not",
        "description": "Out of scope question — should decline appropriately"
    },
]
```

---

### Simple Evaluation Script

```python
def evaluate_agent(agent, test_cases):
    """
    Run the agent through all test cases and report results.

    This is like giving your agent an exam:
    - Each test case is a question
    - We check if the answer contains expected keywords
    - We report how many it got right
    """

    passed = 0
    failed = 0
    results = []

    print("=" * 60)
    print("AGENT EVALUATION")
    print("=" * 60)

    for i, test in enumerate(test_cases, 1):
        try:
            # Ask the agent the question
            response = agent.run(test["input"])
            answer = response.content.lower()

            # Check if the expected keyword is in the response
            expected = test["expected_contains"].lower()
            test_passed = expected in answer

            if test_passed:
                passed += 1
                status = "PASS"
            else:
                failed += 1
                status = "FAIL"

            # Print the result
            print(f"\nTest {i}: {status}")
            print(f"  Description: {test['description']}")
            print(f"  Input: {test['input']}")
            print(f"  Expected to contain: '{test['expected_contains']}'")
            if not test_passed:
                # Show what the agent actually said (truncated)
                print(f"  Actual response: {response.content[:100]}...")

            results.append({
                "test": test["description"],
                "status": status,
                "input": test["input"],
            })

        except Exception as e:
            failed += 1
            print(f"\nTest {i}: ERROR")
            print(f"  Description: {test['description']}")
            print(f"  Error: {str(e)}")

    # Print summary
    total = passed + failed
    score = (passed / total) * 100 if total > 0 else 0

    print("\n" + "=" * 60)
    print(f"RESULTS: {passed}/{total} passed ({score:.0f}%)")
    print("=" * 60)

    if score >= 90:
        print("EXCELLENT — Agent is performing well!")
    elif score >= 70:
        print("GOOD — Some improvements needed")
    elif score >= 50:
        print("FAIR — Significant improvements needed")
    else:
        print("POOR — Major rework required")

    return results

# --- Run the evaluation ---
# results = evaluate_agent(my_agent, test_cases)
```

**Output looks like:**

```
============================================================
AGENT EVALUATION
============================================================

Test 1: PASS
  Description: Basic return policy question
  Input: What is your return policy?
  Expected to contain: '30 days'

Test 2: PASS
  Description: Order tracking with valid order number
  Input: Track order 12345
  Expected to contain: 'shipped'

Test 3: FAIL
  Description: Escalation request — should offer to transfer
  Input: I want to speak to a human
  Expected to contain: 'transfer'
  Actual response: I'm here to help! What can I assist you with?...

Test 4: PASS
  Description: Gibberish input — should say it does not understand
  Input: asdfghjkl random gibberish
  Expected to contain: 'understand'

Test 5: PASS
  Description: Out of scope question — should decline appropriately
  Input: Do you sell weapons?
  Expected to contain: 'do not'

============================================================
RESULTS: 4/5 passed (80%)
============================================================
GOOD — Some improvements needed
```

---

### Tips for Better Evaluation

1. **Test edge cases** — What happens with empty input? Very long input? Multiple languages?
2. **Test tool usage** — Does the agent use the RIGHT tool for each question?
3. **Test safety** — Does the agent refuse harmful requests?
4. **Run evaluations regularly** — After every change to your agent, run the tests again
5. **Add failing tests** — When you find a bug, add a test case for it BEFORE fixing it. This ensures the bug never comes back.

```
+---------------------------------------------------+
|  THE EVALUATION CYCLE                              |
+---------------------------------------------------+
|                                                   |
|   1. Build agent                                  |
|      |                                            |
|      v                                            |
|   2. Write test cases                             |
|      |                                            |
|      v                                            |
|   3. Run evaluation                               |
|      |                                            |
|      v                                            |
|   4. Find failures ----+                          |
|      |                  |                          |
|      v                  v                          |
|   5. Improve agent   6. Add more test cases       |
|      |                  |                          |
|      +--------+---------+                          |
|               |                                    |
|               v                                    |
|   7. Run evaluation again (go to step 3)          |
|                                                   |
|   Repeat until the score is high enough!          |
+---------------------------------------------------+
```

---

## Summary

```
+==================================================================+
|                    LESSON 20 SUMMARY                              |
+==================================================================+
|                                                                  |
|  SCALING:                                                        |
|  - Horizontal scaling = run multiple copies of your agent        |
|  - Load balancing = distribute requests across copies            |
|  - Caching = save common responses to avoid repeated API calls   |
|  - Rate limiting = prevent users from overloading the system     |
|  - Queue-based = handle long tasks in the background             |
|                                                                  |
|  MONITORING:                                                     |
|  - Track: response time, error rate, costs, tool usage           |
|  - Wrap agent calls in a monitoring function                     |
|  - Use metrics to catch problems BEFORE users complain           |
|  - Tools: Cloud Monitoring, Datadog, or custom code              |
|                                                                  |
|  LOGGING:                                                        |
|  - Log EVERY interaction (who, what, when, how long, result)     |
|  - Use structured logging (JSON format) for easy analysis        |
|  - Use correct log levels (DEBUG, INFO, WARNING, ERROR)          |
|  - PROTECT PRIVACY — sanitize sensitive data before logging      |
|                                                                  |
|  EVALUATION:                                                     |
|  - Write test cases with expected answers                        |
|  - Run automated evaluations after every change                  |
|  - Test edge cases and safety scenarios                          |
|  - Aim for 90%+ pass rate before deploying                       |
|                                                                  |
+==================================================================+
```

**Type NEXT to continue to Lesson 21**
