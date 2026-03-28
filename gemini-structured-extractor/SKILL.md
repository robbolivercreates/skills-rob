---
name: gemini-structured-extractor
description: Extracts information from unstructured text and returns it in a structured JSON format based on a provided schema. Use for data extraction, structured classification, and feeding data to other APIs.
---

# Gemini Structured Extractor

## Description
This skill configures the Gemini model to generate responses that strictly adhere to a provided **JSON Schema**. It guarantees predictable, parsable, and type-safe results, making it perfect for extracting specific information from unstructured text and integrating with other systems.

## Instructions

### 1. Define the Schema

*   **Using Pydantic (Python):** The easiest way to define your schema is by using Pydantic models. This provides a clear, Python-native way to describe the desired output structure.
*   **Using JSON Schema:** Alternatively, you can provide a raw JSON Schema dictionary.

### 2. Configure the API Call

When calling the `generate_content` API, you must set two key parameters in the `config`:

1.  `"response_mime_type": "application/json"`: Tells the model to output JSON.
2.  `"response_json_schema": YourSchema.model_json_schema()`: Provides the schema the model must follow.

### 3. Combine with Other Tools (Gemini 3)

With Gemini 3 models, you can combine structured outputs with other tools like `google_search` or `file_search` to first find information and then extract it into your desired structure in a single call.

## Code Snippet: Extracting a Recipe from Text

```python
from google import genai
from pydantic import BaseModel, Field
from typing import List, Optional

# 1. Define the data structure with Pydantic
class Ingredient(BaseModel):
    name: str = Field(description="Name of the ingredient.")
    quantity: str = Field(description="Quantity of the ingredient, including units.")

class Recipe(BaseModel):
    recipe_name: str = Field(description="The name of the recipe.")
    ingredients: List[Ingredient]
    instructions: List[str]

client = genai.Client()

# Unstructured text containing the recipe
prompt = """
Please extract the recipe from the following text.
The user wants to make delicious chocolate chip cookies...
(full text of the recipe here)
"""

# 2. Make the API call with the schema configuration
response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=prompt,
    config={
        "response_mime_type": "application/json",
        "response_json_schema": Recipe.model_json_schema(),
    },
)

# 3. Validate and use the structured data
recipe = Recipe.model_validate_json(response.text)
print(f"Successfully extracted recipe: {recipe.recipe_name}")
for ingredient in recipe.ingredients:
    print(f"- {ingredient.quantity} of {ingredient.name}")
```

## Use Cases

*   **Data Extraction:** Pulling names, dates, addresses, or financial figures from documents.
*   **Structured Classification:** Categorizing customer feedback into sentiment, topic, and sub-topic.
*   **Agentic Workflows:** Generating structured data that can be used as input for another function call or API (e.g., creating a user profile to be saved in a database).

## Best Practices

*   Use descriptive field names and descriptions in your schema. This helps the model understand the purpose of each field.
*   For optional fields, use `Optional[type]` in your Pydantic model.
*   Leverage streaming for large JSON outputs to start processing the data as it arrives.
