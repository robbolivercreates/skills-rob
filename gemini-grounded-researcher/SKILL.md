---
name: gemini-grounded-researcher
description: Answers questions and creates detailed reports using Google Search for real-time information (Grounding) and the Deep Research Agent for in-depth analysis. Use for questions about recent events or when comprehensive, cited reports are needed.
---

# Gemini Grounded Researcher

## Description
This skill uses two powerful features to provide accurate, up-to-date, and well-researched answers:

1.  **Grounding with Google Search:** Connects the Gemini model to live web content to answer questions about recent events, reduce hallucinations, and provide verifiable, cited sources.
2.  **Deep Research Agent:** Autonomously plans and executes multi-step research tasks to produce detailed, structured, and cited reports on complex topics.

## Instructions

### 1. For Quick, Fact-Based Questions (Grounding)

When the user asks a question about a recent event or a topic where real-time information is crucial:

1.  **Identify the Need for Grounding:** If the question is about something that happened after the model's knowledge cutoff (Jan 2025) or requires the latest information, use grounding.
2.  **Enable the `google_search` Tool:** Include the `google_search` tool in the model's configuration.
3.  **Formulate the Question:** Send the user's question directly to the model.
4.  **Present the Answer with Citations:** The model will automatically search the web and provide an answer. Your code should process the `groundingMetadata` to display the answer with inline citations.

### 2. For In-Depth Reports (Deep Research Agent)

When the user requests a detailed report, a competitive analysis, or research on a complex topic:

1.  **Use the Interactions API:** The Deep Research agent is only available through the `interactions` API, not `generate_content`.
2.  **Run Asynchronously:** Research tasks are long-running. You **must** set `background=True` and poll for the results.
3.  **Steer the Output:** Provide clear formatting instructions in the prompt to structure the final report (e.g., define sections, request data tables).
4.  **Combine with Your Data (Optional):** Use the `file_search` tool to allow the agent to research across your own documents in addition to the public web.

## Code Snippet: Deep Research Report

```python
import time
from google import genai

client = genai.Client()

# A detailed prompt with formatting instructions
prompt = """
Research the competitive landscape of EV batteries.

Format the output as a technical report with the following structure:
1. Executive Summary
2. Key Players (Must include a data table comparing capacity and chemistry)
3. Supply Chain Risks
"""

# Start the asynchronous research task
interaction = client.interactions.create(
    input=prompt,
    agent="deep-research-pro-preview-12-2025",
    background=True
)

print(f"Deep research started. Operation ID: {interaction.id}")

# Poll for the result
while True:
    interaction = client.interactions.get(interaction.id)
    if interaction.status == "completed":
        print("\n--- Research Report ---")
        print(interaction.outputs[-1].text)
        break
    elif interaction.status == "failed":
        print(f"Research failed: {interaction.error}")
        break
    print("Research in progress...")
    time.sleep(10)
```

## Best Practices

*   Use **Grounding** for quick, factual answers to specific questions.
*   Use the **Deep Research Agent** for complex, open-ended research that requires synthesis from multiple sources.
*   Always inform the user that a Deep Research task is running in the background and may take several minutes.
*   When using grounding, make it clear to the user where the information is coming from by displaying the source links.
