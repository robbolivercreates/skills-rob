# Multi-Image Composition Guide

## Capacity by Model

| Model | Max Images | High-Fidelity Slots | Notes |
|-------|-----------|---------------------|-------|
| Nano Banana Pro | 14 | 6 | Best for complex compositions |
| Nano Banana 2 (3.1 Flash) | 14 objects / 5 characters | varies | Faster, less precise |
| Nano Banana (2.5 Flash) | 3 | 3 | Limited |

## The 8 Reference Image Role Types

1. **Face Reference** — facial geometry, skin texture, identifying features
2. **Pose Reference** — body positioning, skeletal arrangement
3. **Background Reference** — environment, spatial layout, depth
4. **Style Reference** — artistic treatment, rendering technique, color grading
5. **Texture Reference** — surface materials (fabric, metal, skin)
6. **Color Palette Reference** — dominant and accent colors
7. **Lighting Reference** — direction, intensity, color temperature
8. **Object/Prop Reference** — specific items for scene integration

## Processing Priority

- **Slots 1-6:** High-fidelity processing with maximum influence
- **Slots 7-14:** Supplementary references with reduced precision
- Slot number = upload order (NOT mention order in text)
- Even if you mention Image 5 before Image 1 in prompt text, Image 1 still gets high-fidelity processing

## Slot Allocation Strategy (Priority Order for Slots 1-6)

1. Primary identity/face
2. Secondary identity (if multiple people)
3. Primary pose/action
4. Key environment/background
5. Primary artistic style
6. Lighting or color palette

**Sweet spot:** 8-10 carefully selected references rather than filling all 14 slots.

## Prompt Templates

### Two-Image (Face + Background)

```
[Image 1: face/identity reference] [Image 2: background scene]

Create a professional portrait photograph of the person from image 1
standing in the environment shown in image 2. The person should appear
naturally integrated into the scene with matching lighting and
perspective. Maintain the exact facial features and identity from
image 1. High-quality, photorealistic output.
```

### Five-Image (Product Photography)

```
[Image 1: product photo - front view]
[Image 2: background/environment reference]
[Image 3: lighting reference photo]
[Image 4: style/mood reference]
[Image 5: additional product angle - side view]

Generate a professional product photography shot of the item shown in
images 1 and 5. Place the product in the environment from image 2 with
the lighting setup from image 3. Apply the overall mood, color grading,
and photographic style from image 4. The product should appear as a
hero shot with sharp focus, natural shadows matching the environment,
and premium commercial quality. Output at 2K resolution.
```

### Ten-Image (Character Sheet)

```
[Image 1: character face - front view]
[Image 2: character face - 3/4 view]
[Image 3: full body pose reference]
[Image 4: outfit/clothing reference]
[Image 5: art style reference]
[Image 6: color palette reference]
[Image 7: hair style reference]
[Image 8: background/environment style]
[Image 9: accessory/prop reference]
[Image 10: texture/material reference for clothing]

Generate a detailed character design sheet showing the character from
images 1-2 in the pose from image 3. The character wears the outfit
style from image 4 with materials matching the texture in image 10,
accessorized with the item from image 9. Hair style follows image 7.
Render in the art style from image 5 using the color palette from
image 6. Background follows the aesthetic from image 8. Show the
character from three angles: front view, 3/4 view, and back view.
Include a close-up detail panel of the face and accessories.
```

## Identity Preservation Techniques

- Dedicate **two high-fidelity slots** to the same person (frontal + three-quarter) for "stereoscopic understanding"
- Use the **exact same** face reference images in the **same slot positions** across requests
- Explicit instruction: `"Keep facial features exactly the same as Image 1"`
- Separate identity maintenance from expression/action changes
- **Re-reference images every 5-8 shots** to prevent feature drift in sequences
- For multiple characters: `"Person A from image 1," "Person B from image 2"`

## Reference Image Quality Requirements

- High-resolution frontal or three-quarter views preferred
- Neutral expression, no occlusions (sunglasses, heavy shadows)
- Even lighting outperforms harsh shadows
- Minimum 1080p for optimal results; avoid images under 256x256
- Crop face references tightly around subject's face/shoulders
- Supported formats: JPEG, PNG, WebP; under 20MB; optimal 1-10MB

## Known Limitations

- Extreme age differences (child to elderly) produce unreliable results
- Cross-gender identity transfer is unpredictable
- Heavily stylized treatments (anime, caricature) may cause identity drift
