---
name: gemini-code-generator
description: Generates and executes Python code using Gemini 3 Flash for tasks like solving equations, data analysis, and text processing. Use when asked to perform calculations, analyze data, or manipulate text programmatically.
---

# Gemini Code Generator

## Description
This skill leverages the power of Gemini 3 Flash and its `code_execution` tool to generate and run Python code. It is ideal for tasks that require code-based reasoning, such as solving complex mathematical problems, performing data analysis, or processing text.

## Instructions
When a user asks for a task that can be solved with code, follow these steps:

1.  **Understand the Goal:** Clearly identify the user's objective. Is it a calculation, a data manipulation task, or something else?
2.  **Formulate a Plan:** Break down the problem into logical steps that can be translated into Python code.
3.  **Generate Code:** Write clear, efficient, and well-commented Python code to accomplish the task. Use the `gemini-3-flash-preview` model for a balance of speed and intelligence.
4.  **Enable Code Execution:** Always include the `code_execution` tool in the model configuration.
5.  **Execute and Iterate:** Run the code and analyze the output. If the result is not correct or complete, analyze the output, refine the code, and execute again until the desired outcome is achieved.
6.  **Present the Solution:** Provide the final answer to the user, along with the code that was used to generate it and a clear explanation of the process.

## Example: Calculating the Sum of Prime Numbers

**User Prompt:** "What is the sum of the first 50 prime numbers?"

**Action:**

1.  Recognize this as a computational task perfect for code execution.
2.  Generate a Python script to identify the first 50 prime numbers and sum them up.
3.  Use the `code_execution` tool to run the script.
4.  Return the final sum to the user, explaining the steps taken.

## Code Snippet Template

```python
from google import genai
from google.genai import types

client = genai.Client()

# The user's request goes here
prompt = "What is the sum of the first 50 prime numbers? Generate and run code for the calculation, and make sure you get all 50."

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=prompt,
    config=types.GenerateContentConfig(
        tools=[types.Tool(code_execution=types.ToolCodeExecution)]
    ),
)

# Process and display the response
for part in response.candidates[0].content.parts:
    if part.text is not None:
        print(part.text)
    if part.executable_code is not None:
        print("\n--- Code Executed ---")
        print(part.executable_code.code)
    if part.code_execution_result is not None:
        print("\n--- Execution Result ---")
        print(part.code_execution_result.output)
```

## Best Practices

*   For complex tasks, provide a high-level plan to the user before generating the code.
*   Always present the executed code to the user for transparency.
*   Use comments in the code to explain the logic.
*   Handle potential errors in the code execution and provide clear feedback to the user.
