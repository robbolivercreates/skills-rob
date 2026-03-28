# Advanced Techniques

## Table of Contents
- [Text Rendering](#text-rendering)
- [Semantic Masking / Inpainting](#semantic-masking--inpainting)
- [JSON Structured Editing](#json-structured-editing)
- [Google Search Grounding](#google-search-grounding)
- [Cinematic Filmmaking Workflows](#cinematic-filmmaking-workflows)
- [Storyboarding & Character Consistency](#storyboarding--character-consistency)
- [Dimensional Translation](#dimensional-translation)
- [Infographic Generation](#infographic-generation)
- [Sprite Sheets](#sprite-sheets)

---

## Text Rendering

Nano Banana Pro has state-of-the-art text rendering across 12+ languages.

### Rules
- **Always use quotation marks** around text: `a neon sign that says "OPEN LATE"`
- Never say "add text" — specify exactly: `Write the text 'HELLO WORLD' in a bold, red, serif font on the sign`
- Specify font style: "polished editorial," "technical diagram font," "hand-drawn whiteboard"
- Keep translated text concise to reduce errors
- The model understands cultural context for font style selection per language

### Use Cases
- Earnings report infographics with charts and pull-quote boxes
- Architectural blueprints with technical fonts
- Educational whiteboard diagrams with color-coded elements
- Neon signs, storefront lettering, book covers, menus

---

## Semantic Masking / Inpainting

No manual masking required — edit via natural language.

### Capabilities
- Object removal with contextual infilling
- Colorization of B&W/manga imagery
- Localization with text translation and cultural adaptation
- Seasonal/lighting transformations
- Physics-aware modifications (e.g., "fill glass with liquid")

### Best Practices
- Be explicit about what to **keep**: `"Remove the car from the driveway. Keep everything else exactly the same."`
- When removing objects, **mask the shadow too** and add lighting context
- Give context for both replacement and surroundings
- Describe textures, colors, and styles of replacements
- Describe the **desired end state**, not "don't" scenarios
- Add lighting context: `"A blue ceramic vase, cinematic lighting from the left, highly detailed"`

### Semantic Negatives (No Traditional Negative Prompts)

Nano Banana does NOT support negative prompt fields. Use semantic negatives instead:

- **BAD:** `"Don't include the person on the right side"`
- **GOOD:** `"Depict an empty road with no traffic and an empty sidewalk"`

**Frame exclusions as positive instructions** — describe what SHOULD be present.

When explicit exclusions are needed: `"No extra fingers; no text except the title; avoid watermarks; avoid clutter"`

Aim for 10-20 precise tokens in exclusion language.

---

## JSON Structured Editing

A power technique for precise, multi-attribute photo edits. Instead of writing freeform prompts, analyze the image into structured JSON first, then modify specific values for surgical control.

### Workflow

**Step 1: Analyze the image into JSON**

Upload the image to Gemini and use this prompt:
```
Analyze this image and return all visual information in a structured JSON format.
Include: person (gender, age, hair, body type), clothing (layers with type, material, color),
accessories (hat, belt, watch, bag — each with type, material, color),
weather (temperature, conditions, lighting, ground_state),
camera (perspective, shot_type, orientation),
architecture (style, materials, textures), and time_of_day (period, solar_position).
```

**Step 2: Modify the JSON values you want to change**

Edit only the specific fields. Everything unmodified stays locked.

**Step 3: Feed the modified JSON back as a prompt with the original image**

```
Apply these exact changes to the image. Follow the JSON values precisely:
[paste modified JSON]
```

### Editable Categories

| Category | Editable Fields | Example |
|----------|----------------|---------|
| **Accessories** | type, material, color | `"hat": {"type": "cowboy", "material": "wool", "color": "olive green"}` |
| **Clothing** | layer, type, material, color | `"outer": {"type": "bomber hoodie", "color": "charcoal"}` |
| **Person** | gender, age range, hair color, body type | `"person": {"gender": "non-binary", "age": "teenager", "hair": "blonde"}` |
| **Weather** | temperature, conditions, lighting, ground | `"conditions": "heavy snow", "ground_state": "snow-covered"` |
| **Camera** | perspective, shot type, orientation | `"perspective": "high angle", "shot_type": "close-up"` |
| **Architecture** | style, materials, textures, period | `"style": "art deco", "materials": "marble and brass"` |
| **Time of Day** | period, solar position | `"period": "early morning", "solar": "first hour after sunrise"` |

### Operations

**Edit** — Change values within the same object type:
```json
"bag": {"type": "tote bag", "color": "pink"}  // was duffel bag
```

**Remove** — Set value to `"remove it"`:
```json
"hat": "remove it",
"belt": "remove it",
"watch": "remove it"
```

**Replace with different object** — Add a `"rule"` field explaining the transformation:
```json
"bag": {
  "rule": "replace bag with umbrella",
  "type": "umbrella",
  "color": "black",
  "material": "nylon"
}
```

**Swap non-human subject** — Change the `"type"` in person:
```json
"person": {"type": "cow"}  // replaces the human entirely
```

### Pro Tips
- Make changes one category at a time for best results (accessories, then clothing, then person, etc.)
- When changing camera angle, use `"rule"` instead of `"description"` to keep other details fixed:
  ```json
  "camera": {
    "rule": "only change the perspective and camera angle, keep all other elements fixed",
    "perspective": "high angle",
    "shot_type": "close-up"
  }
  ```
- You can use ChatGPT or another LLM to bulk-modify the JSON if you have many changes
- For architecture changes, modify all sub-fields together (style + materials + textures) for coherent results
- The more specific your JSON values, the more accurate the output

---

## Google Search Grounding

### Enable in Config
```python
tools=[{"google_search": {}}]
```

### Extended (3.1 Flash only — includes Image Search)
```json
{
  "googleSearch": {
    "searchTypes": {
      "webSearch": {},
      "imageSearch": {}
    }
  }
}
```

### Use Cases
- Real-time data visualization (stock values, weather, trends)
- Current event illustrations
- Factual verification to reduce hallucinations
- Generate images based on real-world current information

### Response Metadata
Returns `groundingMetadata` with:
- `searchEntryPoint`: HTML/CSS for rendering search suggestions
- `groundingChunks`: Top 3 web sources used
- `groundingSupports`: Maps content to citation sources

**Caution:** Verify accuracy — the model may conflate information from multiple search results.

---

## Cinematic Filmmaking Workflows

Nano Banana 2 with Google Search grounding is a precision filmmaking tool — not a slot machine. It can research real locations, reconstruct historically accurate scenes, and generate full cinematic coverage with unbreakable continuity.

### Coordinate-Based Historical Reconstruction

Feed exact coordinates, dates, and times. The engine uses Google Search to verify real locations and reconstruct events based on facts, not hallucinations.

```
Generate an image of the unveiling of the Statue of Liberty.
Location: 40.6892° N, 74.0445° W
Date: October 28, 1886
Time: afternoon
Use historical research to verify weather conditions, original appearance
of the statue, and period-accurate details.
```

Result: Overcast sky (verified), copper-brown statue (historically accurate — not the green patina we know today).

**Pro tip:** Run prompts in Gemini with Nano Banana Pro to see the verified historical sources the model used.

### Hyper-Specific Prop & Subject Research

Don't ask for generic items — ask for the exact class, model, or species:

| Instead of | Ask for |
|-----------|---------|
| "a battleship" | "the Potemkin-class battleship Panteleimon, early 1900s configuration" |
| "a WWI fighter plane" | "a Fokker Dr.I triplane in Imperial German Air Service livery, 1917" |
| "a rare bird" | "a Resplendent Quetzal (Pharomachrus mocinii) perched on a cloud forest branch" |
| "a famous street" | "Rue du Faubourg Saint-Honoré, Paris, street-level view at house number 55" |

The model researches and depicts with forensic accuracy when given specifics.

### Element Swapping

Freeze the entire scene geometry, lighting, and actor expressions — swap a single element:

```
[Upload master shot of two detectives in tense scene with case file on table]

Keep everything exactly the same — actors, expressions, lighting, shadows,
camera angle. Replace only the case file on the table with a sleeping cat.
Recalculate shadows and reflections for the new object.
```

The system recalculates shadows/reflections without breaking emotional tension.

### Global-to-Local Adaptation

Localize a scene for different markets while keeping actors and lighting locked:

```
[Upload scene of two businessmen drinking coffee with NYC skyline in window]

Keep the two men, their poses, expressions, and the interior lighting
exactly the same. Change the window view from New York to an evening
scene of Tokyo. Adapt interior decor details, text on cups, and any
visible printed materials to match a Japanese setting.
```

- NYC → Tokyo: Japanese decor details, Japanese text on cups
- NYC → Paris: French newspaper appears, Parisian architecture in window, European decor shifts
- Actors and lighting stay locked in every variant

### Progressive Set Building (Layer by Layer)

Build a film scene iteratively, like directing on a real set:

**Step 1: Establish the base**
```
A Parisian cafe terrace, afternoon, a man sitting alone at a table.
Cinematic composition, 1960s period.
```

**Step 2: Dress the props**
```
[Upload previous image]
Add to the table: a French newspaper (Le Monde), a cup of espresso,
and a small glass of water. Keep everything else exactly the same.
```

**Step 3: Adjust the character**
```
[Upload previous image]
Remove his glasses. Keep everything else identical.
```

**Step 4: Add scene elements**
```
[Upload previous image]
Add a second table nearby with a woman reading a book.
Keep the man and all existing elements exactly the same.
```

**Step 5: Direct the action**
```
[Upload previous image]
The woman stops reading and glances at the main character.
Keep all other elements locked.
```

### Cinematic Coverage from Master Shot

Generate a full shot sequence with unbreakable continuity from one master frame:

**Step 1: Establish the master shot**
```
A couple walking down a London street, 1960s, daytime.
Cinematic film stock look, period-accurate storefronts, typography,
brickwork, and cars in the deep background. 16:9 aspect ratio.
```

**Step 2: Lighting/mood variant**
```
[Upload master shot]
Same scene, same couple, same positioning. Change to night.
Wet cobblestones reflecting streetlights. 1960s sodium vapor
street lamps. Keep all period details locked.
```

**Step 3: Pull coverage shots**

From the day master, request each shot while referencing the master image:

```
[Upload master shot]
Close-up on the man's face. Same lighting, same film stock,
same wardrobe, same 1960s period. He is mid-conversation.
Keep character identity perfectly consistent.
```

```
[Upload master shot]
Two-shot from the side. Same scene, same couple, same lighting
and film stock. Show both characters in profile at medium distance.
```

```
[Upload master shot]
Wide shot. Pull the camera back. An old man enters a pub in the
foreground while our couple remains visible and consistent in the
background. Same period, same lighting, same film stock.
```

### Coverage Continuity Rules

- **Always reference the master shot image** when generating coverage
- Characters, wardrobe, lighting, film stock DNA must remain untouched across all shots
- Period accuracy in deep background (storefronts, typography, vehicles, brickwork) must persist
- When cutting from wide to closeup, characters must not mutate — they stay "locked"
- Vary shot sizes: Extreme wide 10% → Wide 20% → Medium 40% → Close 20% → Extreme close 10%
- Avoid three consecutive identical shot sizes
- The 14-object lock + 5-character lock ensures consistency across the full sequence

---

## Storyboarding & Character Consistency

### 360-Degree Character Sheets
Generate 2-3 images from multiple angles (left profile, right profile, back view) in one session. These become reference material for subsequent prompts.

### Storyboard Generation
- Create 9+ image narratives with consistent character identity in one shot
- Maintain attire/appearance while varying angles and distances
- Support emotional narrative arcs
- Use landscape format (16:9) for sequences

### Camera Movement Taxonomy
Seven techniques for storyboards: push shot, pull shot, pan shot, tracking shot, crane shot, whip pan, static shot.

### Shot Size Distribution (5-minute content)
Extreme wide 10% → Wide 20% → Medium 40% → Close 20% → Extreme close 10%. Avoid three consecutive identical shot sizes.

---

## Dimensional Translation

Transform between dimensions with structural accuracy:
- Floor plans → interior design collages
- Sketches → photorealistic advertisements
- Meme compositions → 3D renders
- Wireframes → high-fidelity UI mockups
- Hand-drawn sketches → structural control for object/text placement
- Grid images → tile-based games or LED matrices

---

## Infographic Generation

### Layout Patterns
- **S-curve or zigzag** for step-by-step guides
- **Bento grid** for modular topic overviews (rectangular compartments for different data types)

### Best Practices
- Request "compression" of dense text/PDFs into visual formats
- Include white space
- Use **3-level text hierarchy**: headline, subheader, body copy
- Specify data visualization types: bar charts, pie charts, flow diagrams
- Use Google Search grounding for real-time data

---

## Sprite Sheets

```
Sprite sheet of a woman doing a backflip on a drone, 3x3 grid,
sequence, frame by frame animation, square aspect ratio
```

- Extract individual frames for GIF creation
- Use as ingredients for video generation tools (e.g., Veo 3.1)
- Specify grid dimensions explicitly
