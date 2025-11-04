# Package Shipping Assistant - Technical Tutorial

This tutorial provides a comprehensive guide to understanding how the DemoLivery AI package shipping assistant works, from the architectural overview to the implementation details.

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [System Components](#system-components)
3. [Data Layer](#data-layer)
4. [Function Layer](#function-layer)
5. [LLM Integration](#llm-integration)
6. [Main Application](#main-application)
7. [How It All Works Together](#how-it-all-works-together)
8. [Function Calling Flow](#function-calling-flow)
9. [Customization Guide](#customization-guide)

---

## Architecture Overview

The Package Shipping Assistant is built using a modular architecture with three distinct layers:

```
┌─────────────────────────────────────────────┐
│         Gradio Web Interface                │
│       (User Interaction Layer)              │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│    Main Application (main.py)               │
│    - Message handling                        │
│    - LLM orchestration                       │
│    - Function call execution                 │
└─────────────┬───────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────────┐
│    LLM Tool Layer (llm_tools.py)            │
│    - Tool definitions                        │
│    - Function schemas                        │
└─────────────┬───────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────────┐
│    Business Logic Layer (functions.py)      │
│    - Route information                       │
│    - Price calculation                       │
│    - Package tracking                        │
│    - Arrival estimation                      │
└─────────────┬───────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────────┐
│    Data Layer (data.py)                     │
│    - Shipping destinations                   │
│    - Pricing data                            │
│    - Tracking information                    │
└─────────────────────────────────────────────┘
```

---

## System Components

### 1. Data Layer (`data.py`)

The data layer is the foundation of our application. It contains all the business data in structured Python dictionaries.

#### Key Data Structures

**`all_destinations`**: A nested dictionary containing shipping routes, pricing, and service information.

```python
all_destinations = {
    "United States": {
        "cities": ["New York", "Los Angeles", ...],
        "destinations": [
            {
                "country": "Canada",
                "cities": ["Toronto", "Vancouver", ...],
                "per_lb": 8.50,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 45.00},
                    "Drop in home": {"base": 35.00},
                    "Express": {"base": 75.00}
                }
            },
            # ... more destinations
        ]
    },
    # ... more origin countries
}
```

**Key Features**:
- Origin countries as top-level keys
- Available cities per origin
- Destination countries with their cities
- Per-pound pricing for weight calculations
- Departure days for scheduling
- Base pricing for each service type

**`tracking_packages`**: A list of simulated packages currently in the tracking system.

```python
tracking_packages = [
    {
        "tracking_number": "TRK123456789",
        "origin": {"country": "United States", "city": "New York"},
        "destination": {"country": "Canada", "city": "Toronto"},
        "weight": 15.5,
        "services": ["Pick from home", "Express"],
        "status": "In Transit",
        "last_update": "2024-01-15 14:30:00",
        "estimated_delivery": "2024-01-18"
    },
    # ... more packages
]
```

**Service Types**:
- **Pick from home**: We'll pick up your package from your home address
- **Drop in home**: You drop off your package at a service center
- **Express**: Priority shipping with faster delivery

---

### 2. Business Logic Layer (`functions.py`)

This layer contains all the core business logic functions that the LLM can call.

#### Core Functions

##### `get_route_information(origin_country, origin_city, destination_country, destination_city)`

**Purpose**: Find available routes and pricing for shipping packages.

**How it works**:
1. Validates that the origin country exists in our service areas
2. Optionally validates the origin city if provided
3. If no destination is specified, returns all available destinations
4. Searches for the specific destination in the routing table
5. Validates destination city if provided
6. Returns pricing and service information

**Example Response**:
```python
{
    "success": True,
    "origin": {
        "country": "United States",
        "city": "New York",
        "available_cities": ["New York", "Los Angeles", ...]
    },
    "destination": {
        "country": "Canada",
        "cities": ["Toronto", "Vancouver", ...],
        "per_lb": 8.50,
        "departure_day": "Monday",
        "pricing": {...}
    },
    "pricing": {...},
    "services": {...}
}
```

##### `calculate_shipping_price(origin_country, destination_country, package_weight_lb, selected_services)`

**Purpose**: Calculate the exact shipping price for a package.

**How it works**:
1. Validates origin and destination countries
2. Retrieves per-pound pricing for the route
3. Validates package weight (must be > 0)
4. Validates selected services
5. Calculates:
   - Base service costs: Sum of all selected service base prices
   - Weight cost: `package_weight_lb × per_lb_price`
   - Total cost: `base_service_costs + weight_cost`

**Example Calculation**:
- Services: ["Pick from home", "Express"]
- Weight: 10 lbs
- Per pound: $8.50

```
Base costs:  $45.00 (Pick from home) + $75.00 (Express) = $120.00
Weight cost: 10 × $8.50 = $85.00
Total:       $205.00
```

##### `get_package_tracking_info(tracking_number)`

**Purpose**: Retrieve tracking information for a package.

**How it works**:
1. Validates the tracking number input
2. Normalizes the tracking number (uppercase, trimmed)
3. Searches the `tracking_packages` list
4. Returns comprehensive tracking information including:
   - Origin and destination
   - Weight and services
   - Current status
   - Last update timestamp
   - Estimated delivery date

**Example Response**:
```python
{
    "success": True,
    "tracking_number": "TRK123456789",
    "package_info": {
        "origin": {"country": "United States", "city": "New York"},
        "destination": {"country": "Canada", "city": "Toronto"},
        "weight": "15.5 lbs",
        "services": ["Pick from home", "Express"],
        "status": "In Transit",
        "status_description": "Package is currently being transported...",
        "last_update": "2024-01-15 14:30:00",
        "estimated_delivery": "2024-01-18"
    }
}
```

##### `get_estimated_arrival_date(origin_country, destination_country, departure_date)`

**Purpose**: Calculate estimated arrival date based on departure date.

**How it works**:
1. Validates origin and destination countries
2. Finds the next departure day for the route (e.g., "Monday")
3. Parses the user's departure date (supports natural language like "tomorrow", "next week")
4. Returns the estimated arrival date

**Natural Language Parsing**:
The function uses `dateparser` to understand dates like:
- "tomorrow"
- "next Monday"
- "next week"
- "in 5 days"
- "2024-01-20"

---

### 3. LLM Tool Layer (`llm_tools.py`)

This layer defines the interface between the LLM and our business functions.

#### Tool Definition Structure

Each tool follows the OpenAI function calling schema:

```python
route_allowed_function = {
    "name": "get_route_information",
    "description": """
    Find the options and price to a route...
    """,
    "parameters": {
        "type": "object",
        "properties": {
            "origin_country": {
                "type": "string",
                "description": "Origin country from where the package is sent",
            },
            # ... more parameters
        },
        "required": ["origin_country"],
        "additionalProperties": False
    }
}
```

#### Available Tools

1. **`get_route_information`**: Find shipping routes and destinations
2. **`calculate_shipping_price`**: Calculate exact shipping costs
3. **`get_package_tracking_info`**: Track packages
4. **`get_estimated_arrival_date`**: Estimate delivery dates
5. **`book_pick_from_home`**: Schedule home pickup (placeholder)

#### Tool Array

All tools are assembled into an array that gets passed to the LLM:

```python
tools = [
    {"type": "function", "function": route_allowed_function},
    {"type": "function", "function": calculate_price_function},
    {"type": "function", "function": tracking_function},
    {"type": "function", "function": get_estimated_arrival_date},
    {"type": "function", "function": book_pick_from_home}
]
```

---

### 4. Main Application (`main.py`)

The main application orchestrates the entire system.

#### System Prompt

The system prompt defines the AI's role and capabilities:

```python
system_prompt = """
You are a helpful assistant for a package shipping company called 'DemoLivery AI'...

You can help the customer using tools with the following information:
- Find available destinations
- Find package shipping options
- Find package shipping prices
- Give information about tracking packages

Give short, courteous answers, no more than 1 sentence.
"""
```

#### Chat Function

The `chat()` function is the heart of the application:

```python
def chat(message, history):
    # Build message history
    messages = [{"role": "system", "content": system_prompt}] + history + [{"role": "user", "content": message}]
    
    # Call LLM with tools
    response = client.chat.completions.create(model="llama3.2", messages=messages, tools=llm_tools)
    
    # Check if LLM wants to call a function
    if response.choices[0].finish_reason == "tool_calls":
        # Extract function name and arguments
        function_name = response.choices[0].message.tool_calls[0].function.name
        function_arguments = json.loads(response.choices[0].message.tool_calls[0].function.arguments)
        
        # Get and call the function
        func = getattr(functions, function_name)
        function_result = func(**function_arguments)
        
        # Add function call and result to message history
        messages.append({"role": "assistant", "content": None, "tool_calls": ...})
        messages.append({"role": "tool", "content": str(function_result), "tool_call_id": ...})
        
        # Get final response with function results
        response = client.chat.completions.create(model="llama3.2", messages=messages)
    
    return response.choices[0].message.content
```

#### Client Configuration

The application connects to Ollama running locally:

```python
client = OpenAI(
    base_url="http://localhost:11434/v1",  # Ollama's OpenAI-compatible API
    api_key="ollama"
)
```

#### Gradio Interface

Creates a simple chat interface:

```python
gr.ChatInterface(chat, type="messages").launch()
```

---

## How It All Works Together

### Example Conversation Flow

**User**: "How much does it cost to ship a 10 lb package from New York to Toronto?"

1. **Message Received**: User input goes to `chat()`

2. **First LLM Call**: 
   - LLM analyzes the message
   - Decides to call `calculate_shipping_price`
   - Returns `finish_reason: "tool_calls"`

3. **Function Execution**:
   - Extract function name: `calculate_shipping_price`
   - Extract arguments: `{"origin_country": "United States", "destination_country": "Canada", ...}`
   - Call `functions.calculate_shipping_price(...)`
   - Get result: `{"success": True, "price_breakdown": {...}, ...}`

4. **Function Result Added**:
   - Add assistant message with tool_call
   - Add tool message with function result

5. **Second LLM Call**:
   - LLM receives the function result
   - Formats it into a natural language response
   - Returns: "To ship a 10 lb package from New York to Toronto, it will cost $205.00..."

6. **Response Displayed**: User sees the formatted answer

### Tool Calling Mechanism

The LLM uses function calling when:
- User asks for information requiring data lookup
- User wants calculations performed
- User asks for tracking information
- User wants delivery estimates

The LLM decides autonomously:
- **Which function** to call
- **What parameters** to pass
- **How to format** the response

---

## Function Calling Flow

```
┌──────────────┐
│ User Message │
└──────┬───────┘
       │
       ▼
┌─────────────────────────────────────┐
│ First LLM Call                      │
│ Input: System prompt + history +    │
│        user message + tool          │
│        definitions                  │
│ Output: tool_calls decision         │
└──────┬──────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────┐
│ Check finish_reason                 │
│ "content" → Return text             │
│ "tool_calls" → Execute function     │
└──────┬──────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────┐
│ Extract Function Info               │
│ - function_name                     │
│ - function_arguments (JSON)         │
└──────┬──────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────┐
│ Execute Function                    │
│ func = getattr(functions, name)     │
│ result = func(**arguments)          │
└──────┬──────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────┐
│ Add to Message History              │
│ - Assistant: tool_calls             │
│ - Tool: result                      │
└──────┬──────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────┐
│ Second LLM Call                     │
│ Input: Full conversation history    │
│        with function result         │
│ Output: Natural language response   │
└──────┬──────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────┐
│ Display Response to User            │
└─────────────────────────────────────┘
```

---

## Customization Guide

### Adding a New Function

1. **Add the function to `functions.py`**:
   ```python
   def my_new_function(param1, param2):
       """
       Description of what the function does
       
       Args:
           param1 (str): Description of param1
           param2 (int): Description of param2
           
       Returns:
           dict: Result with success status
       """
       # Your implementation
       return {"success": True, "result": "..."}
   ```

2. **Define the tool in `llm_tools.py`**:
   ```python
   my_new_function_tool = {
       "name": "my_new_function",
       "description": "What this function does and when to use it",
       "parameters": {
           "type": "object",
           "properties": {
               "param1": {
                   "type": "string",
                   "description": "Description of param1"
               },
               "param2": {
                   "type": "integer",
                   "description": "Description of param2"
               }
           },
           "required": ["param1", "param2"],
           "additionalProperties": False
       }
   }
   ```

3. **Add to tools array**:
   ```python
   tools = [
       ...
       {"type": "function", "function": my_new_function_tool}
   ]
   ```

### Adding a New Destination

1. **Edit `data.py`**
2. **Add to `all_destinations`**:
   ```python
   "United States": {
       "destinations": [
           # ... existing destinations
           {
               "country": "New Country",
               "cities": ["City1", "City2"],
               "per_lb": 15.00,
               "departure_day": "Friday",
               "pricing": {
                   "Pick from home": {"base": 100.00},
                   "Drop in home": {"base": 90.00},
                   "Express": {"base": 140.00}
               }
           }
       ]
   }
   ```

### Changing the LLM Model

Edit `main.py`:
```python
response = client.chat.completions.create(model="your-model-name", ...)
```

Make sure the model supports function calling!

### Modifying the System Prompt

Edit `main.py`:
```python
system_prompt = """
Your custom system prompt here...
"""
```

---

## Key Concepts Explained

### Message Roles

- **`system`**: Defines the AI's behavior and personality
- **`user`**: Messages from the end user
- **`assistant`**: AI responses
- **`tool`**: Function execution results

### Finish Reasons

- **`stop`**: Normal completion with text
- **`tool_calls`**: LLM wants to call a function
- **`length`**: Response truncated
- **`content_filter`**: Content filtered

### Function Calling Strategy

The LLM uses tools when:
1. Direct access to data is needed
2. Calculations are required
3. Information needs validation
4. Structured responses are expected

The system supports multi-turn conversations:
- LLM can call multiple tools in sequence
- Previous tool results influence subsequent calls
- Context is maintained throughout

---

## Advanced Topics

### Error Handling

All functions return structured responses with `success` flag:
```python
if not success:
    # Handle error
    error = result.get("error")
```

### Date Parsing

Natural language dates are parsed using `dateparser`:
- Relative: "tomorrow", "next week"
- Absolute: "2024-01-20"
- Context-aware: "next Monday"

### Multi-Service Pricing

Services can be combined, and their costs are additive:
- Service 1: $45
- Service 2: $75
- Weight cost: $85
- **Total**: $205

---

## Testing Your Implementation

### Manual Testing

1. Run the application
2. Try various queries:
   - Route lookups
   - Price calculations
   - Tracking lookups
   - Delivery estimates
3. Verify responses are accurate

### Debugging

The application includes print statements for:
- Message history
- Function calls
- Function results
- Finish reasons

Check the console output for troubleshooting.