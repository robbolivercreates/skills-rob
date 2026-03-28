# Function Calling Reference

## Table of Contents

- [Overview](#overview)
- [How It Works](#how-it-works)
- [Function Declarations](#function-declarations)
- [Basic Example](#basic-example)
- [Parallel Function Calling](#parallel-function-calling)
- [Compositional Function Calling](#compositional-function-calling)
- [Function Calling Modes](#function-calling-modes)
- [Automatic Function Calling (Python)](#automatic-function-calling-python)
- [Multi-tool Use](#multi-tool-use)
- [MCP Integration](#mcp-integration)

---

## Overview

Function calling connects models to external tools and APIs. The model determines when to call functions and provides parameters — your code executes the actual function.

**Use cases**:
- **Augment Knowledge**: Access databases, APIs, knowledge bases
- **Extend Capabilities**: Calculators, chart generation, external tools
- **Take Actions**: Schedule appointments, send emails, control smart devices

---

## How It Works

1. **Define** function declarations (name, parameters, purpose)
2. **Send** user prompt + function declarations to the model
3. **Model responds** with a function call (name + args) or direct text
4. **Execute** the function in your code
5. **Send result** back to model for a user-friendly final response

---

## Function Declarations

Declarations describe functions to the model. Use OpenAPI-compatible schema:

```python
from google.genai import types

set_light = types.FunctionDeclaration(
    name="set_light_values",
    description="Sets the brightness and color of a light.",
    parameters=types.Schema(
        type="OBJECT",
        properties={
            "brightness": types.Schema(type="NUMBER", description="0-100 brightness"),
            "color_temp": types.Schema(type="STRING", description="warm or cool"),
        },
        required=["brightness", "color_temp"],
    ),
)
```

---

## Basic Example

### Python

```python
from google import genai
from google.genai import types

client = genai.Client()

# Step 1: Define tool
tools = types.Tool(function_declarations=[set_light])

# Step 2: Call model with tools
response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Dim the lights to 50% and make them warm",
    config=types.GenerateContentConfig(tools=[tools])
)

# Step 3: Check for function call
fc = response.candidates[0].content.parts[0].function_call
print(f"Function: {fc.name}, Args: {fc.args}")

# Step 4: Execute and send result back
result = {"brightness": 50, "color_temp": "warm"}  # Your execution

response2 = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=[
        types.Content(role="user", parts=[types.Part(text="Dim the lights to 50%")]),
        response.candidates[0].content,
        types.Content(role="function", parts=[
            types.Part(function_response=types.FunctionResponse(
                name=fc.name, response=result
            ))
        ])
    ],
    config=types.GenerateContentConfig(tools=[tools])
)
print(response2.text)
```

### JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const setLightTool = {
    functionDeclarations: [{
        name: "set_light_values",
        description: "Sets brightness and color of a light",
        parameters: {
            type: "object",
            properties: {
                brightness: { type: "number", description: "0-100" },
                color_temp: { type: "string", description: "warm or cool" },
            },
            required: ["brightness", "color_temp"],
        },
    }],
};

const response = await ai.models.generateContent({
    model: "gemini-3-flash-preview",
    contents: "Dim the lights",
    config: { tools: [setLightTool] },
});
```

---

## Parallel Function Calling

Model can call multiple functions simultaneously in a single response:

```python
# Response may contain multiple function calls
for part in response.candidates[0].content.parts:
    if part.function_call:
        print(f"Call: {part.function_call.name}({part.function_call.args})")
```

---

## Compositional Function Calling

Model calls functions sequentially, using output of one as input to another:

```python
# Enable compositional calling
config = types.GenerateContentConfig(
    tools=[tools],
    tool_config=types.ToolConfig(
        function_calling_config=types.FunctionCallingConfig(
            mode="ANY"  # Force function calling
        )
    )
)
```

---

## Function Calling Modes

| Mode | Behavior |
|------|----------|
| `AUTO` (default) | Model decides whether to call functions or respond with text |
| `ANY` | Model always calls a function |
| `NONE` | Model never calls functions (disables) |

```python
config = types.GenerateContentConfig(
    tools=[tools],
    tool_config=types.ToolConfig(
        function_calling_config=types.FunctionCallingConfig(mode="AUTO")
    )
)
```

---

## Automatic Function Calling (Python)

Python SDK can automatically execute functions:

```python
def get_weather(city: str) -> dict:
    """Get weather for a city."""
    return {"temp": 72, "condition": "sunny"}

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="What's the weather in San Francisco?",
    config=types.GenerateContentConfig(
        tools=[get_weather],  # Pass function directly
        automatic_function_calling=types.AutomaticFunctionCallingConfig(
            disable=False
        )
    )
)
print(response.text)  # "The weather in San Francisco is 72°F and sunny."
```

---

## Multi-tool Use

Combine native tools (Search, Code Execution) with custom functions:

```python
config = types.GenerateContentConfig(
    tools=[
        types.Tool(function_declarations=[my_func]),
        types.Tool(google_search=types.GoogleSearch()),
        types.Tool(code_execution=types.ToolCodeExecution()),
    ]
)
```

---

## MCP Integration

Use Model Context Protocol servers directly with Gemini:

### Python

```python
from google.genai import types

mcp_tool = types.Tool(
    mcp_servers=[
        types.MCPServer(url="http://localhost:3000/mcp")
    ]
)

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Query the database for recent orders",
    config=types.GenerateContentConfig(tools=[mcp_tool])
)
```
