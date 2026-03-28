---
name: gemini-video-producer
description: Creates high-fidelity 8-second videos using Veo 3.1. Use for text-to-video, image-to-video, video extension, and generating videos with specific first and last frames.
---

# Gemini Video Producer (Veo 3.1)

## Description
This skill utilizes **Veo 3.1**, Google's state-of-the-art model for generating high-fidelity, 8-second videos in 720p or 1080p with natively generated audio. It's designed for creating a wide range of visual and cinematic styles.

## Instructions

### 1. Text-to-Video Generation
When the user wants to create a video from a text description:

1.  **Develop a Rich Prompt:** Guide the user to provide a detailed prompt describing the scene, characters, actions, camera movements (e.g., "slowly pulls back to a medium-wide shot"), and desired atmosphere (e.g., "cinematic, dreamlike").
2.  **Specify Audio:** Encourage prompts that include descriptions of sounds or dialogue (e.g., "A man murmurs, 'This must be it.'").
3.  **Execute Asynchronously:** Video generation is a long-running operation. Always poll for the result.

### 2. Image-to-Video Generation
When the user wants to animate an image or use it as a reference:

1.  **Use Reference Images:** You can use up to 3 reference images to guide the video's content, preserving the appearance of a person, character, or product.
2.  **Combine with a Text Prompt:** The text prompt should describe the action and how the reference images should be incorporated into the video.

### 3. Advanced Capabilities

*   **Video Extension:** Extend the duration of a previously generated Veo video.
*   **Frame-Specific Generation:** Create a video by providing the first and last frames as images, letting the model generate the transition between them.

## Code Snippet: Generating a Video with Reference Images

```python
import time
from google import genai
from google.genai import types

client = genai.Client()

# A detailed prompt describing the scene and action
prompt = "The video opens with a medium, eye-level shot of a beautiful woman... She walks with serene confidence through the crystal-clear, shallow turquoise water..."

# Reference images (e.g., generated with Nano Banana)
dress_reference = types.VideoGenerationReferenceImage(image=dress_image, reference_type="asset")
sunglasses_reference = types.VideoGenerationReferenceImage(image=sunglasses_image, reference_type="asset")
woman_reference = types.VideoGenerationReferenceImage(image=woman_image, reference_type="asset")

# Start the asynchronous video generation operation
operation = client.models.generate_videos(
    model="veo-3.1-generate-preview",
    prompt=prompt,
    config=types.GenerateVideosConfig(
      reference_images=[dress_reference, sunglasses_reference, woman_reference],
    ),
)

print(f"Video generation started. Operation ID: {operation.id}")

# Poll for the result
while not operation.done:
    print("Waiting for video generation to complete...")
    time.sleep(10)
    operation = client.operations.get(operation)

if operation.response:
    # Download the generated video
    video = operation.response.generated_videos[0]
    client.files.download(file=video.video)
    video.video.save("generated_video_with_references.mp4")
    print("Generated video saved successfully.")
else:
    print(f"Video generation failed: {operation.error}")
```

## Best Practices

*   Video generation is asynchronous. Your code must poll the operation status.
*   For best results, use highly descriptive prompts. Mention camera angles, lighting, and mood.
*   When using reference images, ensure they are high-quality and clearly depict the subject.
*   Inform the user that the process can take several minutes.
