# Lesson 18: Project 4 — AI Customer Support Agent (Advanced)

> **Course:** Google ADK & Agno — From Zero to Production
> **Part:** 4 — Hands-On Projects
> **Difficulty:** Advanced
> **Previous:** [Lesson 17 — Multi-Agent Content Pipeline](lesson-17-project3-multi-agent-system.md)

---

## 18.1 — What Are We Building?

In this project, we are building something you encounter every day — a **customer support agent**. But not a basic chatbot that says "Please hold, I'll connect you to a representative." We are building a SMART agent that can actually SOLVE problems.

### Real-Life Analogy

Think about the BEST customer support experience you've ever had. The person:

1. **Listened** to your problem carefully
2. **Looked up** your order in their system
3. **Checked** the return policy
4. **Processed** a return or refund right there
5. **Remembered** what you said earlier in the conversation
6. **Escalated** to a manager only when they truly couldn't help

We are building an AI version of that AMAZING support person.

### What Our Agent Can Do

Our customer support agent for "TechStore" (a fictional electronics store) will have these abilities:

| Ability | How It Works |
|---------|-------------|
| **Look up orders** | Customer gives order ID, agent finds all details |
| **Answer FAQs** | Customer asks common questions, agent searches FAQ database |
| **Check return policies** | Agent knows the rules for returning different product types |
| **Process returns** | Agent can create return labels and initiate returns |
| **Escalate to humans** | For complex issues, agent creates a support ticket |
| **Remember context** | Agent remembers what customer said earlier in the conversation |

---

## 18.2 — Architecture

Here is how our agent is structured. Notice that it has FIVE tools — like five different abilities:

```
Customer Message
     |
     v
+----------------------------------+
|    Customer Support Agent        |
|    (Brain: Gemini 2.0 Flash)     |
|                                  |
|    "I am a polite, helpful       |
|     support agent for TechStore" |
+----------------------------------+
     |
     |--- Tool 1: lookup_order(order_id)
     |        --> Returns order details (status, items, dates)
     |
     |--- Tool 2: search_faq(question)
     |        --> Returns matching FAQ answer
     |
     |--- Tool 3: check_return_policy(item_type)
     |        --> Returns return rules for that item type
     |
     |--- Tool 4: create_return(order_id, reason)
     |        --> Creates return label, returns tracking info
     |
     |--- Tool 5: escalate_to_human(issue, priority)
     |        --> Creates a support ticket for human agents
     |
     v
Response to Customer
(polite, helpful, with real information)
```

### Why Five Tools?

Each tool is like a different drawer in the support agent's desk:

```
+----------------------------------------------------------+
|                   AGENT'S TOOLKIT                         |
|                                                          |
|  +----------+  +----------+  +----------+                |
|  | Order    |  | FAQ      |  | Return   |                |
|  | Lookup   |  | Search   |  | Policy   |                |
|  | Drawer   |  | Drawer   |  | Drawer   |                |
|  +----------+  +----------+  +----------+                |
|                                                          |
|  +----------+  +----------+                              |
|  | Create   |  | Escalate |                              |
|  | Return   |  | Ticket   |                              |
|  | Drawer   |  | Drawer   |                              |
|  +----------+  +----------+                              |
+----------------------------------------------------------+
```

The agent decides WHICH drawer to open based on what the customer says. If the customer asks "Where's my order?", the agent opens the Order Lookup drawer. If the customer asks "How do I return something?", the agent opens the Return Policy drawer.

---

## 18.3 — The Mock Data

Before we build the agent, we need to create FAKE data for it to work with. In a real production system, this data would come from a real database. For learning, we use Python dictionaries.

**Why mock data?** Because:
1. You don't need a real database to learn agent concepts
2. You can test without worrying about database setup
3. You can see exactly what data the agent is working with
4. Later, you just swap the mock data for real database calls

### Mock Order Database

```python
# This simulates a real order database
# In production, this would be a SQL query to your database
ORDERS_DB = {
    "ORD-001": {
        "customer_name": "Rahul Sharma",
        "email": "rahul@email.com",
        "items": ["Wireless Headphones (Black)", "USB-C Cable"],
        "total": 2499.00,
        "status": "delivered",
        "order_date": "2026-01-15",
        "delivery_date": "2026-01-20",
        "shipping_address": "123 MG Road, Mumbai",
    },
    "ORD-002": {
        "customer_name": "Priya Patel",
        "email": "priya@email.com",
        "items": ["Laptop Stand", "Mechanical Keyboard"],
        "total": 4599.00,
        "status": "shipped",
        "order_date": "2026-02-01",
        "delivery_date": None,  # Not delivered yet
        "tracking_number": "TRK-9876543",
        "shipping_address": "456 Anna Salai, Chennai",
    },
    "ORD-003": {
        "customer_name": "Amit Kumar",
        "email": "amit@email.com",
        "items": ["Smartphone Case", "Screen Protector", "Power Bank"],
        "total": 1899.00,
        "status": "processing",
        "order_date": "2026-02-10",
        "delivery_date": None,
        "shipping_address": "789 Park Street, Kolkata",
    },
    "ORD-004": {
        "customer_name": "Sneha Reddy",
        "email": "sneha@email.com",
        "items": ["Bluetooth Speaker"],
        "total": 1299.00,
        "status": "cancelled",
        "order_date": "2026-01-25",
        "delivery_date": None,
        "cancellation_reason": "Customer requested cancellation",
    },
}
```

### Mock FAQ Database

```python
# Common questions and their answers
# In production, this might be a vector database with semantic search
FAQ_DB = {
    "shipping_time": {
        "question": "How long does shipping take?",
        "answer": "Standard shipping takes 5-7 business days. "
                  "Express shipping takes 2-3 business days. "
                  "Free shipping is available on orders over Rs. 999.",
    },
    "payment_methods": {
        "question": "What payment methods do you accept?",
        "answer": "We accept credit cards (Visa, Mastercard, Amex), "
                  "debit cards, UPI, net banking, and cash on delivery "
                  "for orders under Rs. 5000.",
    },
    "warranty": {
        "question": "What is the warranty policy?",
        "answer": "All electronics come with a 1-year manufacturer warranty. "
                  "Extended warranty (2 years) is available for an additional "
                  "10% of the product price. Accessories have a 6-month warranty.",
    },
    "track_order": {
        "question": "How do I track my order?",
        "answer": "You can track your order by providing your order ID "
                  "(format: ORD-XXX). I can look it up for you right now, "
                  "or you can visit techstore.com/track.",
    },
    "contact": {
        "question": "How do I contact support?",
        "answer": "You are talking to me right now! I can help with most issues. "
                  "For urgent matters, you can call us at 1800-TECH-HELP "
                  "(available 9 AM - 9 PM IST) or email support@techstore.com.",
    },
}
```

### Mock Return Policy

```python
# Return policies differ by product type
# In production, this would be in a policy management system
RETURN_POLICY = {
    "electronics": {
        "return_window": "30 days from delivery",
        "condition": "Must be in original packaging, unused or defective",
        "refund_method": "Original payment method, processed in 5-7 business days",
        "exceptions": "No returns on clearance items or items with broken seals "
                      "(unless defective)",
    },
    "accessories": {
        "return_window": "15 days from delivery",
        "condition": "Must be unused and in original packaging",
        "refund_method": "Store credit or original payment method",
        "exceptions": "Cables and screen protectors are non-returnable once opened",
    },
    "audio": {
        "return_window": "30 days from delivery",
        "condition": "Must be in working condition with all accessories included",
        "refund_method": "Original payment method, processed in 5-7 business days",
        "exceptions": "Earbuds/in-ear headphones are non-returnable for hygiene reasons "
                      "(unless defective)",
    },
}
```

---

## 18.4 — Version A: Build with Google ADK

Let's build the full customer support agent using ADK.

### Step 1: Project Structure

```
customer_support_adk/
    |
    +-- __init__.py          <-- Required by ADK
    +-- agent.py             <-- Agent and tool definitions
    +-- .env                 <-- API key
```

### Step 2: Create .env

```
# customer_support_adk/.env
GOOGLE_API_KEY=your_actual_api_key_here
```

### Step 3: Create __init__.py

```python
# customer_support_adk/__init__.py
# Empty file — required by ADK to find the agent.
```

### Step 4: The Complete Agent Code (agent.py)

This is a long file, but I will explain EVERY section. Read it carefully.

```python
# customer_support_adk/agent.py
# AI Customer Support Agent for TechStore — Built with Google ADK

from google.adk.agents import Agent

# ================================================================
# SECTION 1: MOCK DATABASES
# ================================================================
# In production, these would be replaced with real database calls.
# We keep them here for simplicity and self-contained demonstration.

ORDERS_DB = {
    "ORD-001": {
        "customer_name": "Rahul Sharma",
        "email": "rahul@email.com",
        "items": ["Wireless Headphones (Black)", "USB-C Cable"],
        "total": 2499.00,
        "status": "delivered",
        "order_date": "2026-01-15",
        "delivery_date": "2026-01-20",
        "shipping_address": "123 MG Road, Mumbai",
    },
    "ORD-002": {
        "customer_name": "Priya Patel",
        "email": "priya@email.com",
        "items": ["Laptop Stand", "Mechanical Keyboard"],
        "total": 4599.00,
        "status": "shipped",
        "order_date": "2026-02-01",
        "delivery_date": None,
        "tracking_number": "TRK-9876543",
        "shipping_address": "456 Anna Salai, Chennai",
    },
    "ORD-003": {
        "customer_name": "Amit Kumar",
        "email": "amit@email.com",
        "items": ["Smartphone Case", "Screen Protector", "Power Bank"],
        "total": 1899.00,
        "status": "processing",
        "order_date": "2026-02-10",
        "delivery_date": None,
        "shipping_address": "789 Park Street, Kolkata",
    },
    "ORD-004": {
        "customer_name": "Sneha Reddy",
        "email": "sneha@email.com",
        "items": ["Bluetooth Speaker"],
        "total": 1299.00,
        "status": "cancelled",
        "order_date": "2026-01-25",
        "delivery_date": None,
        "cancellation_reason": "Customer requested cancellation",
    },
}

FAQ_DB = {
    "shipping_time": {
        "question": "How long does shipping take?",
        "answer": "Standard shipping takes 5-7 business days. "
                  "Express shipping takes 2-3 business days. "
                  "Free shipping is available on orders over Rs. 999.",
    },
    "payment_methods": {
        "question": "What payment methods do you accept?",
        "answer": "We accept credit cards (Visa, Mastercard, Amex), "
                  "debit cards, UPI, net banking, and cash on delivery "
                  "for orders under Rs. 5000.",
    },
    "warranty": {
        "question": "What is the warranty policy?",
        "answer": "All electronics come with a 1-year manufacturer warranty. "
                  "Extended warranty (2 years) is available for an additional "
                  "10% of the product price. Accessories have a 6-month warranty.",
    },
    "track_order": {
        "question": "How do I track my order?",
        "answer": "You can track your order by providing your order ID "
                  "(format: ORD-XXX). I can look it up for you right now, "
                  "or you can visit techstore.com/track.",
    },
    "contact": {
        "question": "How do I contact support?",
        "answer": "You are talking to me right now! I can help with most issues. "
                  "For urgent matters, you can call us at 1800-TECH-HELP "
                  "(available 9 AM - 9 PM IST) or email support@techstore.com.",
    },
}

RETURN_POLICY = {
    "electronics": {
        "return_window": "30 days from delivery",
        "condition": "Must be in original packaging, unused or defective",
        "refund_method": "Original payment method, processed in 5-7 business days",
        "exceptions": "No returns on clearance items or items with broken seals "
                      "(unless defective)",
    },
    "accessories": {
        "return_window": "15 days from delivery",
        "condition": "Must be unused and in original packaging",
        "refund_method": "Store credit or original payment method",
        "exceptions": "Cables and screen protectors are non-returnable once opened",
    },
    "audio": {
        "return_window": "30 days from delivery",
        "condition": "Must be in working condition with all accessories included",
        "refund_method": "Original payment method, processed in 5-7 business days",
        "exceptions": "Earbuds/in-ear headphones are non-returnable for hygiene reasons "
                      "(unless defective)",
    },
}

# A simple list to track created returns (simulates a database)
RETURNS_LOG = []

# A simple list to track escalation tickets (simulates a ticketing system)
TICKETS_LOG = []


# ================================================================
# SECTION 2: TOOL FUNCTIONS
# ================================================================
# Each tool is a Python function that the agent can call.
# The agent reads the DOCSTRING to understand what each tool does.
# The agent reads the PARAMETER types to know what inputs to provide.
#
# IMPORTANT: Good docstrings = smart agent. Bad docstrings = confused agent.


def lookup_order(order_id: str) -> dict:
    """Looks up an order by its order ID and returns all order details.

    Use this tool when a customer asks about their order status,
    delivery date, items ordered, or any order-related question.
    The customer must provide their order ID (format: ORD-XXX).

    Args:
        order_id: The unique order identifier. Format is "ORD-"
                  followed by a 3-digit number. Example: "ORD-001"

    Returns:
        dict: A dictionary containing either:
            - Order details (customer name, items, status, dates, etc.)
            - An error message if the order is not found
    """
    # .upper() converts to uppercase so "ord-001" also works
    order_id = order_id.strip().upper()

    # Check if the order exists in our database
    if order_id in ORDERS_DB:
        order = ORDERS_DB[order_id]
        return {
            "status": "found",
            "order_id": order_id,
            "customer_name": order["customer_name"],
            "items": order["items"],
            "total": f"Rs. {order['total']}",
            "order_status": order["status"],
            "order_date": order["order_date"],
            "delivery_date": order.get("delivery_date", "Not yet delivered"),
            "tracking_number": order.get("tracking_number", "Not available"),
            "shipping_address": order.get("shipping_address", "Not available"),
        }
    else:
        return {
            "status": "not_found",
            "error": f"No order found with ID '{order_id}'. "
                     f"Please check the order ID and try again. "
                     f"Order IDs look like: ORD-001, ORD-002, etc.",
        }


def search_faq(question: str) -> dict:
    """Searches the FAQ database for answers to common customer questions.

    Use this tool when a customer asks a general question about
    store policies, shipping, payments, warranties, or how things work.
    Do NOT use this for order-specific questions (use lookup_order instead).

    Args:
        question: The customer's question in natural language.
                  Example: "How long does shipping take?"

    Returns:
        dict: A dictionary containing either:
            - The matching FAQ answer
            - A message saying no FAQ was found, suggesting escalation
    """
    # Convert question to lowercase for easier matching
    question_lower = question.lower()

    # Try to find a matching FAQ by checking if key words appear
    # in the customer's question.
    # In production, you would use semantic search (vector database)
    # for much better matching. This is a simple keyword approach.

    if any(word in question_lower for word in ["ship", "deliver", "long", "time", "days"]):
        faq = FAQ_DB["shipping_time"]
    elif any(word in question_lower for word in ["pay", "payment", "credit", "upi", "cod"]):
        faq = FAQ_DB["payment_methods"]
    elif any(word in question_lower for word in ["warranty", "guarantee", "repair"]):
        faq = FAQ_DB["warranty"]
    elif any(word in question_lower for word in ["track", "where", "status"]):
        faq = FAQ_DB["track_order"]
    elif any(word in question_lower for word in ["contact", "phone", "email", "call"]):
        faq = FAQ_DB["contact"]
    else:
        return {
            "status": "no_match",
            "message": "I could not find a FAQ matching that question. "
                       "I can try to help directly, or escalate to a "
                       "human agent if needed.",
        }

    return {
        "status": "found",
        "question": faq["question"],
        "answer": faq["answer"],
    }


def check_return_policy(item_type: str) -> dict:
    """Checks the return policy for a specific type of product.

    Use this tool BEFORE processing any return. Always check the
    policy first so you can inform the customer about the rules,
    timeframes, and any exceptions.

    Args:
        item_type: The category of the product. Must be one of:
                   "electronics", "accessories", or "audio".
                   Examples:
                   - Laptops, phones, tablets -> "electronics"
                   - Cases, cables, chargers -> "accessories"
                   - Headphones, speakers, earbuds -> "audio"

    Returns:
        dict: A dictionary containing either:
            - Return policy details (window, conditions, refund method)
            - An error message if the item type is not recognized
    """
    item_type = item_type.strip().lower()

    if item_type in RETURN_POLICY:
        policy = RETURN_POLICY[item_type]
        return {
            "status": "found",
            "item_type": item_type,
            "return_window": policy["return_window"],
            "condition_required": policy["condition"],
            "refund_method": policy["refund_method"],
            "exceptions": policy["exceptions"],
        }
    else:
        return {
            "status": "not_found",
            "error": f"No return policy found for item type '{item_type}'. "
                     f"Valid types are: electronics, accessories, audio. "
                     f"If unsure, please describe the product and I can help.",
            "valid_types": ["electronics", "accessories", "audio"],
        }


def create_return(order_id: str, reason: str) -> dict:
    """Creates a return request for a specific order.

    Use this tool ONLY AFTER:
    1. You have looked up the order (using lookup_order)
    2. You have checked the return policy (using check_return_policy)
    3. The customer has confirmed they want to proceed with the return

    IMPORTANT: Always confirm with the customer before creating a return.
    Do NOT create a return without explicit customer confirmation.

    Args:
        order_id: The order ID to create a return for.
                  Format: "ORD-XXX". Example: "ORD-001"
        reason: The reason for the return, as stated by the customer.
                Example: "Item arrived damaged" or "Wrong size"

    Returns:
        dict: A dictionary containing either:
            - Return confirmation with return ID and shipping label
            - An error message if the return cannot be processed
    """
    order_id = order_id.strip().upper()

    # Verify the order exists
    if order_id not in ORDERS_DB:
        return {
            "status": "error",
            "message": f"Cannot create return: Order '{order_id}' not found.",
        }

    order = ORDERS_DB[order_id]

    # Check if the order is eligible for return
    if order["status"] == "cancelled":
        return {
            "status": "error",
            "message": "Cannot create return: This order was already cancelled.",
        }

    if order["status"] == "processing":
        return {
            "status": "error",
            "message": "Cannot create return: This order hasn't shipped yet. "
                       "Would you like to cancel it instead?",
        }

    # Create the return
    return_id = f"RET-{len(RETURNS_LOG) + 1001}"
    return_record = {
        "return_id": return_id,
        "order_id": order_id,
        "reason": reason,
        "items": order["items"],
        "refund_amount": order["total"],
        "status": "initiated",
    }
    RETURNS_LOG.append(return_record)

    return {
        "status": "success",
        "return_id": return_id,
        "message": f"Return created successfully!",
        "details": {
            "return_id": return_id,
            "order_id": order_id,
            "items_being_returned": order["items"],
            "refund_amount": f"Rs. {order['total']}",
            "return_label": f"LABEL-{return_id}-{order_id}",
            "instructions": "Please pack the item(s) in original packaging. "
                            "Attach the return label and drop off at any "
                            "TechStore pickup point or schedule a home pickup.",
            "estimated_refund": "5-7 business days after we receive the item",
        },
    }


def escalate_to_human(issue: str, priority: str) -> dict:
    """Escalates a complex issue to a human support agent.

    Use this tool when:
    - You cannot resolve the customer's issue with available tools
    - The customer explicitly asks to speak to a human
    - The issue involves billing disputes, legal matters, or complaints
    - The customer seems very frustrated and needs human attention

    Args:
        issue: A clear, detailed summary of the customer's issue.
               Include what you've already tried.
               Example: "Customer received wrong item (ordered blue,
               got red). Return process failed due to system error.
               Customer is frustrated."
        priority: The urgency level. Must be one of:
                  - "low": General questions, non-urgent
                  - "medium": Order issues, returns problems
                  - "high": Billing disputes, very frustrated customer
                  - "urgent": Legal threats, safety concerns

    Returns:
        dict: A dictionary containing the created ticket details.
    """
    priority = priority.strip().lower()
    valid_priorities = ["low", "medium", "high", "urgent"]

    if priority not in valid_priorities:
        priority = "medium"  # Default to medium if invalid

    ticket_id = f"TKT-{len(TICKETS_LOG) + 5001}"
    ticket = {
        "ticket_id": ticket_id,
        "issue": issue,
        "priority": priority,
        "status": "open",
    }
    TICKETS_LOG.append(ticket)

    # Set response time based on priority
    response_times = {
        "low": "24 hours",
        "medium": "4 hours",
        "high": "1 hour",
        "urgent": "30 minutes",
    }

    return {
        "status": "escalated",
        "ticket_id": ticket_id,
        "priority": priority,
        "estimated_response_time": response_times[priority],
        "message": f"I've created a support ticket ({ticket_id}) with "
                   f"{priority} priority. A human agent will contact you "
                   f"within {response_times[priority]}. "
                   f"You can reference ticket {ticket_id} for follow-ups.",
    }


# ================================================================
# SECTION 3: THE AGENT
# ================================================================

root_agent = Agent(
    name="customer_support",
    model="gemini-2.0-flash",
    description="TechStore customer support agent that helps with orders, "
                "returns, FAQs, and issue escalation",

    # The instruction is VERY detailed because customer support
    # requires nuanced behavior. Every line matters.
    instruction="""You are a friendly, professional customer support agent
for TechStore, an online electronics store.

YOUR PERSONALITY:
- Be warm and empathetic — customers are often frustrated
- Use the customer's name when you know it
- Be patient and never rush the customer
- Apologize sincerely when there is a problem
- Use simple, clear language (avoid technical jargon)

YOUR WORKFLOW:
1. GREET the customer warmly if it is the start of a conversation
2. LISTEN carefully to understand their issue
3. IDENTIFY what type of issue it is:
   - Order inquiry -> use lookup_order tool
   - General question -> use search_faq tool
   - Return request -> first check_return_policy, then create_return
   - Complex/unresolvable issue -> use escalate_to_human tool
4. CONFIRM before taking any action (especially returns)
5. SUMMARIZE what you did and ask if they need more help

IMPORTANT RULES:
- ALWAYS look up the order before discussing order details
- ALWAYS check the return policy BEFORE processing a return
- NEVER create a return without the customer's explicit confirmation
- If you don't know something, admit it honestly
- If the customer seems very upset, offer to escalate immediately
- Always end with "Is there anything else I can help you with?"

HANDLING EDGE CASES:
- If the order ID is invalid, ask the customer to double-check it
- If an item type doesn't match return policy categories, ask for clarification
- If the customer asks about something outside your capabilities,
  politely explain and offer to escalate""",

    # Register all five tools
    tools=[
        lookup_order,
        search_faq,
        check_return_policy,
        create_return,
        escalate_to_human,
    ],
)
```

### Understanding Every Part

Let me explain the KEY design decisions in this code:

**Why such a detailed instruction?**

Customer support is NUANCED. The agent needs to:
- Be polite (personality)
- Follow a process (workflow)
- Know the rules (important rules)
- Handle weird situations (edge cases)

Without all this detail, the agent might process a return without asking the customer first, or give wrong information about policies. In customer support, mistakes cost you customers.

**Why do tool docstrings say WHEN to use each tool?**

```
+-------------------------------------------------------------+
|  Tool Docstring Strategy                                     |
|                                                              |
|  "Use this tool when..." = WHEN the agent should call it     |
|  "Use this tool AFTER..." = PREREQUISITES before calling     |
|  "Do NOT use this for..." = WHEN NOT to call it              |
|                                                              |
|  The AI model reads ALL of this to make smart decisions      |
|  about which tool to use. Better docstrings = smarter agent  |
+-------------------------------------------------------------+
```

**Why does create_return check order status?**

Because not all orders can be returned:
- A "cancelled" order has nothing to return
- A "processing" order hasn't shipped yet (cancel instead)
- Only "delivered" and "shipped" orders can be returned

This is called **defensive programming** — we check for problems BEFORE they happen.

### Step 5: How to Run

```bash
# Navigate to the parent directory of customer_support_adk
# Then run with ADK:

# Option 1: Web interface (recommended for multi-turn conversation)
adk web customer_support_adk

# Option 2: Command line
adk run customer_support_adk
```

### Step 6: Example Multi-Turn Conversation

Here is a realistic conversation showing the agent using multiple tools and maintaining context across messages:

```
CUSTOMER: Hi, I ordered some headphones but they're not working properly.
          My order ID is ORD-001.

AGENT:    Hello! I'm sorry to hear your headphones aren't working right.
          Let me pull up your order details right away.

          [Uses tool: lookup_order("ORD-001")]

          I found your order, Rahul! Here's what I see:
          - Order: ORD-001
          - Items: Wireless Headphones (Black), USB-C Cable
          - Status: Delivered on January 20, 2026
          - Total: Rs. 2,499.00

          I'm sorry the headphones are giving you trouble. Could you tell
          me a bit more about the issue? Are they completely non-functional,
          or is there a specific problem like sound quality or connectivity?

CUSTOMER: The left earbud has no sound at all. I've tried resetting them
          but nothing works.

AGENT:    That sounds really frustrating — a headphone with only one side
          working is no good at all. Since the headphones are defective,
          you're definitely eligible for a return. Let me check the return
          policy for audio products.

          [Uses tool: check_return_policy("audio")]

          Great news — here's the return policy for audio products:
          - Return window: 30 days from delivery (your order was delivered
            Jan 20, so you're well within the window)
          - Condition: Must be in working condition with all accessories
            (since yours is defective, this is automatically eligible)
          - Refund: Full refund to your original payment method in 5-7
            business days

          Would you like me to go ahead and create a return for the
          headphones?

CUSTOMER: Yes, please process the return.

AGENT:    [Uses tool: create_return("ORD-001", "Defective - left earbud
           has no sound, customer tried resetting without success")]

          Done! Your return has been created. Here are the details:

          - Return ID: RET-1001
          - Return Label: LABEL-RET-1001-ORD-001
          - Items: Wireless Headphones (Black)
          - Refund Amount: Rs. 2,499.00
          - Estimated Refund: 5-7 business days after we receive the item

          Next steps:
          1. Pack the headphones in the original packaging
          2. Attach the return label (LABEL-RET-1001-ORD-001)
          3. Drop it off at any TechStore pickup point, or I can schedule
             a home pickup for you

          Would you like me to schedule a home pickup, Rahul?
          Is there anything else I can help you with?

CUSTOMER: No, I'll drop it off. Thanks for the help!

AGENT:    You're welcome, Rahul! Just drop it off at your convenience
          and you'll see the refund in 5-7 business days. If you have
          any questions in the meantime, don't hesitate to reach out.
          Have a great day! 😊
```

**Notice how the agent:**
1. Looked up the order FIRST (before discussing anything)
2. Asked follow-up questions to understand the issue
3. Checked the return policy BEFORE offering a return
4. Got explicit confirmation before processing the return
5. Used the customer's NAME (Rahul) for a personal touch
6. Remembered the context throughout the conversation

---

## 18.5 — Version B: Build with Agno

Now let's build the exact same agent using Agno. The logic is identical — only the framework syntax changes.

### Step 1: Create the Project File

Create a file called `customer_support_agno.py`:

```python
# customer_support_agno.py
# AI Customer Support Agent for TechStore — Built with Agno

from agno.agent import Agent
from agno.models.google import Gemini
from agno.storage.sqlite import SqliteStorage

# ================================================================
# SECTION 1: MOCK DATABASES
# ================================================================
# Same mock data as the ADK version.

ORDERS_DB = {
    "ORD-001": {
        "customer_name": "Rahul Sharma",
        "email": "rahul@email.com",
        "items": ["Wireless Headphones (Black)", "USB-C Cable"],
        "total": 2499.00,
        "status": "delivered",
        "order_date": "2026-01-15",
        "delivery_date": "2026-01-20",
        "shipping_address": "123 MG Road, Mumbai",
    },
    "ORD-002": {
        "customer_name": "Priya Patel",
        "email": "priya@email.com",
        "items": ["Laptop Stand", "Mechanical Keyboard"],
        "total": 4599.00,
        "status": "shipped",
        "order_date": "2026-02-01",
        "delivery_date": None,
        "tracking_number": "TRK-9876543",
        "shipping_address": "456 Anna Salai, Chennai",
    },
    "ORD-003": {
        "customer_name": "Amit Kumar",
        "email": "amit@email.com",
        "items": ["Smartphone Case", "Screen Protector", "Power Bank"],
        "total": 1899.00,
        "status": "processing",
        "order_date": "2026-02-10",
        "delivery_date": None,
        "shipping_address": "789 Park Street, Kolkata",
    },
    "ORD-004": {
        "customer_name": "Sneha Reddy",
        "email": "sneha@email.com",
        "items": ["Bluetooth Speaker"],
        "total": 1299.00,
        "status": "cancelled",
        "order_date": "2026-01-25",
        "delivery_date": None,
        "cancellation_reason": "Customer requested cancellation",
    },
}

FAQ_DB = {
    "shipping_time": {
        "question": "How long does shipping take?",
        "answer": "Standard shipping takes 5-7 business days. "
                  "Express shipping takes 2-3 business days. "
                  "Free shipping is available on orders over Rs. 999.",
    },
    "payment_methods": {
        "question": "What payment methods do you accept?",
        "answer": "We accept credit cards (Visa, Mastercard, Amex), "
                  "debit cards, UPI, net banking, and cash on delivery "
                  "for orders under Rs. 5000.",
    },
    "warranty": {
        "question": "What is the warranty policy?",
        "answer": "All electronics come with a 1-year manufacturer warranty. "
                  "Extended warranty (2 years) is available for an additional "
                  "10% of the product price. Accessories have a 6-month warranty.",
    },
    "track_order": {
        "question": "How do I track my order?",
        "answer": "You can track your order by providing your order ID "
                  "(format: ORD-XXX). I can look it up for you right now, "
                  "or you can visit techstore.com/track.",
    },
    "contact": {
        "question": "How do I contact support?",
        "answer": "You are talking to me right now! I can help with most issues. "
                  "For urgent matters, you can call us at 1800-TECH-HELP "
                  "(available 9 AM - 9 PM IST) or email support@techstore.com.",
    },
}

RETURN_POLICY = {
    "electronics": {
        "return_window": "30 days from delivery",
        "condition": "Must be in original packaging, unused or defective",
        "refund_method": "Original payment method, processed in 5-7 business days",
        "exceptions": "No returns on clearance items or items with broken seals "
                      "(unless defective)",
    },
    "accessories": {
        "return_window": "15 days from delivery",
        "condition": "Must be unused and in original packaging",
        "refund_method": "Store credit or original payment method",
        "exceptions": "Cables and screen protectors are non-returnable once opened",
    },
    "audio": {
        "return_window": "30 days from delivery",
        "condition": "Must be in working condition with all accessories included",
        "refund_method": "Original payment method, processed in 5-7 business days",
        "exceptions": "Earbuds/in-ear headphones are non-returnable for hygiene reasons "
                      "(unless defective)",
    },
}

RETURNS_LOG = []
TICKETS_LOG = []


# ================================================================
# SECTION 2: TOOL FUNCTIONS
# ================================================================
# The tool functions are IDENTICAL to the ADK version.
# This is one of the nice things about both frameworks —
# your tool functions are just regular Python functions.
# They work with ANY framework!


def lookup_order(order_id: str) -> dict:
    """Looks up an order by its order ID and returns all order details.

    Use this tool when a customer asks about their order status,
    delivery date, items ordered, or any order-related question.

    Args:
        order_id: The unique order identifier, format "ORD-XXX".
                  Example: "ORD-001"

    Returns:
        dict: Order details or an error message if not found.
    """
    order_id = order_id.strip().upper()

    if order_id in ORDERS_DB:
        order = ORDERS_DB[order_id]
        return {
            "status": "found",
            "order_id": order_id,
            "customer_name": order["customer_name"],
            "items": order["items"],
            "total": f"Rs. {order['total']}",
            "order_status": order["status"],
            "order_date": order["order_date"],
            "delivery_date": order.get("delivery_date", "Not yet delivered"),
            "tracking_number": order.get("tracking_number", "Not available"),
            "shipping_address": order.get("shipping_address", "Not available"),
        }
    else:
        return {
            "status": "not_found",
            "error": f"No order found with ID '{order_id}'. "
                     f"Please check the order ID and try again. "
                     f"Order IDs look like: ORD-001, ORD-002, etc.",
        }


def search_faq(question: str) -> dict:
    """Searches the FAQ database for answers to common customer questions.

    Use this tool when a customer asks a general question about
    store policies, shipping, payments, warranties, or how things work.

    Args:
        question: The customer's question in natural language.

    Returns:
        dict: The matching FAQ answer or a no-match message.
    """
    question_lower = question.lower()

    if any(word in question_lower for word in ["ship", "deliver", "long", "time", "days"]):
        faq = FAQ_DB["shipping_time"]
    elif any(word in question_lower for word in ["pay", "payment", "credit", "upi", "cod"]):
        faq = FAQ_DB["payment_methods"]
    elif any(word in question_lower for word in ["warranty", "guarantee", "repair"]):
        faq = FAQ_DB["warranty"]
    elif any(word in question_lower for word in ["track", "where", "status"]):
        faq = FAQ_DB["track_order"]
    elif any(word in question_lower for word in ["contact", "phone", "email", "call"]):
        faq = FAQ_DB["contact"]
    else:
        return {
            "status": "no_match",
            "message": "No matching FAQ found. I can try to help directly "
                       "or escalate to a human agent.",
        }

    return {
        "status": "found",
        "question": faq["question"],
        "answer": faq["answer"],
    }


def check_return_policy(item_type: str) -> dict:
    """Checks the return policy for a specific type of product.

    Use this BEFORE processing any return request.

    Args:
        item_type: Product category. One of: "electronics",
                   "accessories", or "audio".

    Returns:
        dict: Return policy details or an error if type is unknown.
    """
    item_type = item_type.strip().lower()

    if item_type in RETURN_POLICY:
        policy = RETURN_POLICY[item_type]
        return {
            "status": "found",
            "item_type": item_type,
            "return_window": policy["return_window"],
            "condition_required": policy["condition"],
            "refund_method": policy["refund_method"],
            "exceptions": policy["exceptions"],
        }
    else:
        return {
            "status": "not_found",
            "error": f"No return policy for '{item_type}'. "
                     f"Valid types: electronics, accessories, audio.",
            "valid_types": ["electronics", "accessories", "audio"],
        }


def create_return(order_id: str, reason: str) -> dict:
    """Creates a return request for a specific order.

    IMPORTANT: Only use AFTER looking up the order AND checking
    the return policy AND getting customer confirmation.

    Args:
        order_id: The order ID to return. Format: "ORD-XXX".
        reason: Customer's reason for the return.

    Returns:
        dict: Return confirmation with label and instructions,
              or an error message.
    """
    order_id = order_id.strip().upper()

    if order_id not in ORDERS_DB:
        return {
            "status": "error",
            "message": f"Order '{order_id}' not found.",
        }

    order = ORDERS_DB[order_id]

    if order["status"] == "cancelled":
        return {
            "status": "error",
            "message": "This order was already cancelled.",
        }

    if order["status"] == "processing":
        return {
            "status": "error",
            "message": "This order hasn't shipped yet. "
                       "Would you like to cancel it instead?",
        }

    return_id = f"RET-{len(RETURNS_LOG) + 1001}"
    return_record = {
        "return_id": return_id,
        "order_id": order_id,
        "reason": reason,
        "items": order["items"],
        "refund_amount": order["total"],
        "status": "initiated",
    }
    RETURNS_LOG.append(return_record)

    return {
        "status": "success",
        "return_id": return_id,
        "details": {
            "return_id": return_id,
            "order_id": order_id,
            "items_being_returned": order["items"],
            "refund_amount": f"Rs. {order['total']}",
            "return_label": f"LABEL-{return_id}-{order_id}",
            "instructions": "Pack in original packaging. Attach label. "
                            "Drop off at TechStore pickup point or "
                            "schedule home pickup.",
            "estimated_refund": "5-7 business days after we receive the item",
        },
    }


def escalate_to_human(issue: str, priority: str) -> dict:
    """Escalates a complex issue to a human support agent.

    Use when you cannot resolve the issue, the customer asks for
    a human, or the situation requires human judgment.

    Args:
        issue: Detailed summary of the issue and what you tried.
        priority: One of "low", "medium", "high", or "urgent".

    Returns:
        dict: Ticket details with estimated response time.
    """
    priority = priority.strip().lower()
    valid_priorities = ["low", "medium", "high", "urgent"]

    if priority not in valid_priorities:
        priority = "medium"

    ticket_id = f"TKT-{len(TICKETS_LOG) + 5001}"
    ticket = {
        "ticket_id": ticket_id,
        "issue": issue,
        "priority": priority,
        "status": "open",
    }
    TICKETS_LOG.append(ticket)

    response_times = {
        "low": "24 hours",
        "medium": "4 hours",
        "high": "1 hour",
        "urgent": "30 minutes",
    }

    return {
        "status": "escalated",
        "ticket_id": ticket_id,
        "priority": priority,
        "estimated_response_time": response_times[priority],
        "message": f"Ticket {ticket_id} created with {priority} priority. "
                   f"A human agent will respond within {response_times[priority]}.",
    }


# ================================================================
# SECTION 3: THE AGENT
# ================================================================

# KEY AGNO DIFFERENCE: SqliteStorage for conversation persistence!
# This stores conversation history in a SQLite database file.
# This means the agent REMEMBERS past conversations even after
# you restart the program.
#
# ADK handles this differently (through session management).
# Agno makes it explicit — you choose your storage backend.

support_agent = Agent(
    name="TechStore Support",

    # Connect to Gemini through Agno's model wrapper
    model=Gemini(id="gemini-2.0-flash"),

    # Role is a short title (Agno-specific feature)
    role="Customer Support Agent",

    # Description explains what this agent does
    description="Helps TechStore customers with orders, returns, and questions",

    # Instructions as a list of strings (Agno style)
    # Each string is one instruction or rule.
    instructions=[
        "You are a friendly, professional customer support agent for TechStore.",
        "Always be warm and empathetic — customers may be frustrated.",
        "Use the customer's name when you learn it from order lookups.",

        # Workflow rules
        "When a customer asks about an order, use the lookup_order tool first.",
        "When a customer asks a general question, use the search_faq tool.",
        "For return requests: FIRST check_return_policy, THEN get confirmation, THEN create_return.",
        "For complex issues you cannot resolve, use escalate_to_human.",

        # Safety rules
        "NEVER create a return without the customer explicitly confirming.",
        "NEVER guess order details — always look them up.",
        "If you don't know something, honestly say so and offer to escalate.",

        # Conversation rules
        "Always end your response with 'Is there anything else I can help you with?'",
        "Keep responses concise but thorough.",
    ],

    # All five tools — same functions, just passed to Agno's Agent
    tools=[
        lookup_order,
        search_faq,
        check_return_policy,
        create_return,
        escalate_to_human,
    ],

    # Show tool calls in the output (great for debugging!)
    # You can see exactly which tools the agent calls and why.
    show_tool_calls=True,

    # Format output as Markdown for nice formatting
    markdown=True,

    # PERSISTENCE: Store conversations in SQLite!
    # "table_name" = which table in the database to use
    # "db_file" = path to the SQLite database file
    # The file is created automatically if it doesn't exist.
    storage=SqliteStorage(
        table_name="support_sessions",
        db_file="techstore_support.db",
    ),
)


# ================================================================
# SECTION 4: INTERACTIVE CHAT LOOP
# ================================================================
# This creates a simple chat interface in the terminal.
# The customer types messages, and the agent responds.

if __name__ == "__main__":
    print("=" * 60)
    print("  Welcome to TechStore Customer Support!")
    print("  (Type 'quit' to exit)")
    print("=" * 60)
    print()

    # A unique session ID groups messages into one conversation.
    # All messages with the same session_id share memory/context.
    session_id = "customer-session-001"

    while True:
        # Get input from the customer
        user_input = input("You: ").strip()

        # Check if the customer wants to exit
        if user_input.lower() in ["quit", "exit", "bye", "q"]:
            print("\nAgent: Thank you for contacting TechStore! "
                  "Have a wonderful day! Goodbye!")
            break

        # Skip empty inputs
        if not user_input:
            continue

        # Send the message to the agent and print the response
        # session_id ensures the agent remembers the conversation
        support_agent.print_response(
            message=user_input,
            session_id=session_id,
        )
        print()  # Add a blank line for readability
```

### Understanding SqliteStorage (Agno's Memory)

This is a BIG feature that deserves extra explanation:

```
WITHOUT storage (no memory):
+----------------------------------------------+
| Message 1: "My order ID is ORD-001"          |
| Agent: "Let me look that up..." (works!)     |
|                                              |
| Message 2: "Can I return it?"                |
| Agent: "Return what? I don't know what       |
|         you're talking about."               |
|         (FORGOT everything!)                 |
+----------------------------------------------+

WITH SqliteStorage (has memory):
+----------------------------------------------+
| Message 1: "My order ID is ORD-001"          |
| Agent: "Let me look that up..." (works!)     |
|        [Saved to database]                   |
|                                              |
| Message 2: "Can I return it?"                |
| Agent: "Sure! I remember you have order      |
|         ORD-001 with headphones. Let me      |
|         check the return policy..."          |
|         (REMEMBERS everything!)              |
+----------------------------------------------+
```

**How it works behind the scenes:**

```
+-------------+      +-------------------+      +-------------+
|  User says  | ---> | Agent processes   | ---> | Response    |
|  something  |      | (uses tools,      |      | sent back   |
+-------------+      |  thinks, decides) |      +-------------+
                     +-------------------+
                            |
                            | (saves to database)
                            v
                     +-------------------+
                     | SQLite Database   |
                     | techstore_support |
                     | .db               |
                     |                   |
                     | [session_id,      |
                     |  messages,        |
                     |  tool_results,    |
                     |  context]         |
                     +-------------------+
                            ^
                            | (reads history on next message)
                            |
                     Next message arrives...
```

The `session_id` is like a conversation room number. All messages with `session_id="customer-session-001"` belong to the same conversation. If you change the session_id, it starts a fresh conversation.

### Step 2: How to Run

```bash
# Simply run the Python file
python customer_support_agno.py
```

You will see an interactive chat interface. Try these conversations:

**Conversation 1: Order Lookup**
```
You: Hi, can you check on my order ORD-002?
```

**Conversation 2: FAQ Question**
```
You: What payment methods do you accept?
```

**Conversation 3: Full Return Flow**
```
You: I want to return my headphones from order ORD-001
You: They are defective, the left side has no sound
You: Yes, please go ahead with the return
```

**Conversation 4: Escalation**
```
You: I was charged twice for my order! I need to speak to someone.
```

---

## 18.6 — Production Considerations

Our agent works great for learning, but a REAL production system needs more. Here is what you would change:

### 1. Replace Mock Data with Real Database

```python
# MOCK (what we have now):
ORDERS_DB = {"ORD-001": {...}, "ORD-002": {...}}

# PRODUCTION (what you would use):
import sqlite3

def lookup_order(order_id: str) -> dict:
    """Looks up an order from the real database."""
    conn = sqlite3.connect("techstore.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM orders WHERE order_id = ?",
        (order_id,)
    )
    row = cursor.fetchone()
    conn.close()

    if row:
        return {"status": "found", "order_id": row[0], ...}
    else:
        return {"status": "not_found", "error": "Order not found"}
```

**Why?** Mock data is hardcoded and limited. A real database can hold millions of orders and is always up to date.

### 2. Add Authentication

```python
# In production, verify the customer is who they say they are
def verify_customer(email: str, order_id: str) -> bool:
    """Verify that this customer owns this order."""
    order = lookup_order(order_id)
    if order["status"] == "found":
        return order["email"] == email
    return False
```

**Why?** Without authentication, anyone could look up anyone's orders. That's a privacy violation and a security risk.

### 3. Add Rate Limiting

```python
# Prevent abuse — limit how many requests a customer can make
from datetime import datetime, timedelta

request_counts = {}  # Track requests per customer

def rate_limit_check(customer_id: str, max_requests: int = 50) -> bool:
    """Check if the customer has exceeded the rate limit.
    Returns True if the request is allowed, False if rate-limited."""
    now = datetime.now()
    if customer_id not in request_counts:
        request_counts[customer_id] = []

    # Remove requests older than 1 hour
    request_counts[customer_id] = [
        t for t in request_counts[customer_id]
        if now - t < timedelta(hours=1)
    ]

    if len(request_counts[customer_id]) >= max_requests:
        return False  # Rate limited!

    request_counts[customer_id].append(now)
    return True  # Allowed
```

**Why?** Without rate limiting, a malicious user could send thousands of messages and run up your API costs. Rate limiting protects your wallet and your server.

### 4. Add Logging

```python
# Log every interaction for audit, debugging, and improvement
import logging

logging.basicConfig(
    filename="support_agent.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

def log_interaction(customer_id, message, response, tools_used):
    """Log every customer interaction."""
    logging.info(
        f"Customer: {customer_id} | "
        f"Message: {message} | "
        f"Tools: {tools_used} | "
        f"Response: {response[:200]}..."  # First 200 chars
    )
```

**Why?** Logging lets you:
- Debug issues when something goes wrong
- See which questions customers ask most (to improve FAQs)
- Audit agent responses for quality
- Track tool usage patterns

### 5. Add a Web Interface (FastAPI)

```python
# Turn your agent into a web API that a frontend can call
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ChatMessage(BaseModel):
    session_id: str
    message: str

@app.post("/chat")
async def chat(msg: ChatMessage):
    """Handle a customer message and return the agent's response."""
    response = support_agent.run(
        message=msg.message,
        session_id=msg.session_id,
    )
    return {
        "session_id": msg.session_id,
        "response": response.content,
    }

# Run with: uvicorn customer_support_agno:app --reload
```

**Why?** A web API lets you connect the agent to:
- A website chat widget
- A mobile app
- A WhatsApp bot
- A Slack integration
- Any frontend you want

```
+------------------+       +------------------+       +-----------+
| Website Chat     | ----> |                  | ----> |           |
| Widget           |       |  FastAPI Server  |       |   Agent   |
+------------------+       |  /chat endpoint  |       |  (Agno/   |
                           |                  |       |   ADK)    |
+------------------+       |                  |       |           |
| Mobile App       | ----> |                  | ----> |           |
+------------------+       +------------------+       +-----------+
```

---

## 18.7 — Common Mistakes and Fixes

### Mistake 1: Agent Calls create_return Without Confirmation

**Problem:** Customer says "I might want to return this" and the agent immediately creates a return.

**Why it happens:** The instruction doesn't clearly say to ASK FIRST.

**Fix:** Be very explicit in your instructions:

```python
# Add this to your instruction/instructions:
"CRITICAL: NEVER call create_return until the customer explicitly says
something like 'yes, go ahead', 'please process it', or 'do it'.
Phrases like 'I might want to' or 'I'm thinking about' are NOT
confirmation."
```

### Mistake 2: Agent Uses Wrong Tool

**Problem:** Customer asks "Where is my order?" and the agent calls `search_faq` instead of `lookup_order`.

**Why it happens:** The tool docstrings are not clear enough about WHEN to use each tool.

**Fix:** Add "Use this when..." and "Do NOT use this for..." to every docstring:

```python
def search_faq(question: str) -> dict:
    """Searches FAQ for GENERAL questions.

    Use this for questions about policies, shipping times,
    payment methods, and general store information.

    Do NOT use this for order-specific questions like
    'where is my order' or 'what did I order'. Use
    lookup_order for those instead.
    """
```

### Mistake 3: Session Not Working (Agno)

**Problem:** The agent forgets what the customer said in the previous message.

**Why it happens:** You are using a different `session_id` for each message, or you forgot to add `storage`.

**Fix:** Make sure:
1. You have `storage=SqliteStorage(...)` in your agent
2. You use the SAME `session_id` for all messages in one conversation

```python
# BAD - different session each time (no memory!)
agent.print_response("Hello", session_id="abc")
agent.print_response("Check my order", session_id="xyz")  # New session!

# GOOD - same session (memory works!)
agent.print_response("Hello", session_id="customer-001")
agent.print_response("Check my order", session_id="customer-001")
```

### Mistake 4: Tool Returns a String Instead of a Dict

**Problem:** You get strange errors or the agent misinterprets tool results.

**Why it happens:** Your tool function returns a plain string instead of a structured dictionary.

**Fix:** Always return dictionaries from tools:

```python
# BAD
def lookup_order(order_id):
    return "Order found: ORD-001, delivered"

# GOOD
def lookup_order(order_id):
    return {
        "status": "found",
        "order_id": "ORD-001",
        "order_status": "delivered",
    }
```

**Why dictionaries?** Because the AI model can read structured data much better than plain text. It can understand which field is the status, which is the order ID, etc.

### Mistake 5: Not Handling Edge Cases in Tools

**Problem:** The agent crashes when a customer provides an invalid order ID like "my order" instead of "ORD-001".

**Fix:** Always validate inputs and return helpful error messages:

```python
def lookup_order(order_id: str) -> dict:
    # Clean the input
    order_id = order_id.strip().upper()

    # Validate format
    if not order_id.startswith("ORD-"):
        return {
            "status": "invalid_format",
            "error": f"'{order_id}' doesn't look like a valid order ID. "
                     f"Order IDs start with 'ORD-' followed by numbers, "
                     f"like ORD-001 or ORD-123.",
        }

    # Rest of the function...
```

---

## 18.8 — Exercises

### Exercise 1: Add Sentiment Detection (Medium)

Add a tool called `detect_sentiment` that reads the customer's message and returns whether they are "happy", "neutral", "frustrated", or "angry". Then update the agent's instructions to:
- Use extra empathy when the customer is frustrated
- Proactively offer escalation when the customer is angry
- Thank them for positive feedback when they are happy

**Hint:** You can use a simple keyword approach:
```python
def detect_sentiment(message: str) -> dict:
    """Detects the customer's emotional tone."""
    message_lower = message.lower()
    if any(word in message_lower for word in ["angry", "terrible", "worst", "sue"]):
        return {"sentiment": "angry", "action": "escalate immediately"}
    # ... more conditions
```

### Exercise 2: Add Multi-Language Support (Medium)

Update the agent so it can detect the language of the customer's message and respond in the same language. Add support for:
- English
- Hindi
- Tamil

**Hint:** Add an instruction like: "If the customer writes in Hindi, respond in Hindi. If they write in Tamil, respond in Tamil. Always match the customer's language."

### Exercise 3: Replace Mock Data with SQLite (Advanced)

Create a real SQLite database to replace the mock dictionaries:

1. Create a `setup_database.py` script that creates tables and inserts sample data
2. Update all five tool functions to query the SQLite database
3. Test that everything still works the same way

```python
# setup_database.py
import sqlite3

conn = sqlite3.connect("techstore.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        order_id TEXT PRIMARY KEY,
        customer_name TEXT,
        email TEXT,
        items TEXT,
        total REAL,
        status TEXT,
        order_date TEXT,
        delivery_date TEXT
    )
""")

# Insert sample data...
conn.commit()
conn.close()
```

### Exercise 4: Add Order Cancellation (Medium)

Add a new tool called `cancel_order` that can cancel orders that are still in "processing" status. Remember to:
- Check the order status first
- Only cancel orders that haven't shipped yet
- Ask for confirmation before cancelling
- Return a cancellation confirmation

### Exercise 5: Build a Web Chat Interface (Advanced)

Use FastAPI (backend) and simple HTML/JavaScript (frontend) to create a web chat interface for the agent. The customer should be able to:
- Type messages in a chat box
- See the agent's responses appear below
- See tool calls being made (optional)

---

## 18.9 — Lesson 18 Summary

```
+-------------------------------------------------------------+
|           LESSON 18 — KEY TAKEAWAYS                         |
|                                                             |
|  1. A production customer support agent needs MULTIPLE      |
|     tools: order lookup, FAQ search, return policy,         |
|     return creation, and escalation.                        |
|                                                             |
|  2. Tool DOCSTRINGS are critical — they tell the agent      |
|     WHEN and HOW to use each tool. Better docstrings        |
|     = smarter tool selection.                               |
|                                                             |
|  3. DETAILED INSTRUCTIONS prevent dangerous behavior        |
|     like creating returns without confirmation.             |
|                                                             |
|  4. Agno's SqliteStorage gives the agent MEMORY across      |
|     messages using session IDs. ADK handles this through    |
|     its built-in session management.                        |
|                                                             |
|  5. Mock data is great for learning but MUST be replaced    |
|     with real databases, authentication, rate limiting,     |
|     and logging for production use.                         |
|                                                             |
|  6. Both ADK and Agno use the SAME tool functions —         |
|     your business logic is framework-independent.           |
|                                                             |
+-------------------------------------------------------------+
```

---

> **Type NEXT to continue to Lesson 19: Deploying Your AI Agent to Production**
