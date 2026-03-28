---
name: render
description: Creates and edits images using Nano Banana and Nano Banana Pro. Use for text-to-image generation, image editing, creating infographics, and marketing assets with advanced text rendering.
---

# Gemini Image Creator (Nano Banana)

## Description
This skill harnesses the capabilities of **Nano Banana** (`gemini-2.5-flash-image`) and **Nano Banana Pro** (`gemini-3-pro-image-preview`) to generate and edit high-quality images. It's perfect for a wide range of creative tasks, from simple text-to-image creation to complex, multi-turn image editing and professional asset production.

## Instructions

### 1. Choose the Right Model

*   **For speed and high-volume tasks:** Use `gemini-2.5-flash-image` (Nano Banana).
*   **For professional quality, advanced reasoning, and high-fidelity text:** Use `gemini-3-pro-image-preview` (Nano Banana Pro).

### 2. Generating Images (Text-to-Image)

When the user asks to create an image from a description:

1.  **Craft a Detailed Prompt:** Encourage the user to provide a rich, descriptive prompt for the best results.
2.  **Select the Model:** Choose the appropriate Nano Banana model based on the user's quality and speed requirements.
3.  **Generate:** Call the `generate_content` API with the prompt.

### 3. Editing Images (Multi-turn Conversation)

For editing existing images, use a conversational (chat) approach:

1.  **Initial Generation:** Start by generating an initial image based on the user's request.
2.  **Iterate with Prompts:** Use follow-up prompts to modify the image. For example: "Change the background to a beach at sunset," or "Make the cat wear a wizard hat."
3.  **Use Reference Images (Nano Banana Pro):** For complex edits or maintaining character consistency, leverage up to 14 reference images.

### 4. Advanced Features (Nano Banana Pro)

When the user needs professional assets, leverage these features:

*   **High-Resolution Output:** Specify `image_size` as "1K", "2K", or "4K".
*   **Advanced Text Rendering:** Ideal for creating infographics, menus, and marketing materials with clear, stylized text.
*   **Grounding with Google Search:** Use the `google_search` tool to generate images based on real-time data or facts.

## Code Snippet: Generating an Infographic

```python
from google import genai
from google.genai import types

client = genai.Client()

# Use a chat session for multi-turn editing
chat = client.chats.create(
    model="gemini-3-pro-image-preview", # Nano Banana Pro for high-quality text
    config=types.GenerateContentConfig(
        response_modalities=["TEXT", "IMAGE"],
        tools=[{"google_search": {}}] # Enable grounding
    )
)

# Detailed prompt for the infographic
message = "Create a vibrant infographic that explains photosynthesis as if it were a recipe for a plant's favorite food. Show the 'ingredients' (sunlight, water, CO2) and the 'finished dish' (sugar/energy). The style should be like a page from a colorful kids' cookbook, suitable for a 4th grader."

response = chat.send_message(message)

# Save the generated image
for part in response.parts:
    if image := part.as_image():
        image.save("photosynthesis_infographic.png")

# Follow-up prompt to edit the image
edit_message = "Now, update this infographic to be in Spanish. Do not change any other elements."
response = chat.send_message(edit_message)

for part in response.parts:
    if image := part.as_image():
        image.save("photosynthesis_infographic_spanish.png")
```

## Best Practices

*   For complex scenes, describe the composition, colors, and lighting in detail.
*   When editing, be specific about the changes you want to make.
*   Always remind the user that generated images include a `SynthID` watermark.
*   Use the `aspect_ratio` parameter to control the image dimensions (e.g., "16:9", "1:1").
