# Skills Rob

Collection of 33 custom AI skills for Claude Code, Cursor, and other AI coding assistants.

## Skills (28)

| Skill | Description |
|-------|-------------|
| **ai-whiteboard-builder** | Build AI-powered whiteboard/diagramming SaaS on Excalidraw with Gemini |
| **canva-apps-vibecoding** | Build Canva apps from scratch using Apps SDK, UI Kit, and Connect APIs |
| **canva-ux-master** | Senior Canva UI/UX specialist — design system, tokens, interaction patterns |
| **carousel-post-br** | Criar carrosseis de alto engajamento para o mercado brasileiro |
| **cloning-protocol** | Systematic website cloning and re-branding protocol |
| **creative-agent-ux** | Design conversational creative agents with Apple-level UX |
| **creative-scripts** | Write viral social media content using psychology-based scripting |
| **elevenlabs-music** | Generate music and sound effects using ElevenLabs API |
| **gemini-api** | Comprehensive guide for integrating with the Google Gemini API |
| **gemini-code-generator** | Generate and execute Python code using Gemini 3 Flash |
| **gemini-embedding-2** | Integrate Gemini Embedding 2 API for multimodal embeddings |
| **gemini-grounded-researcher** | Google Search grounding + Deep Research Agent |
| **gemini-live-apps** | Build real-time multimodal apps with Gemini Live API |
| **gemini-structured-extractor** | Extract structured JSON from unstructured text via Gemini |
| **gemini-video-producer** | Create videos using Veo 3.1 (text/image-to-video) |
| **gemini-voice-agent** | Build real-time low-latency voice agents with Gemini Live API |
| **ltx-video-2-3** | Generate AI videos via LTX Video 2.3 / fal.ai |
| **minimax-tts-expressions** | Emotion/interjection/pacing engine for Minimax TTS via fal.ai |
| **nano-banana-ultimate** | Ultimate guide for Nano Banana Pro + Nano Banana 2 image generation |
| **openclaw-autonomous-coding** | Optimize OpenClaw agents for autonomous vibe coding workflows |
| **product-broll-ai** | Generate product B-roll videos using Veo 3.1 + LTX 2 via fal.ai |
| **prompt-security** | Enforce prompt protection and API key security in Next.js apps |
| **render** | Create and edit images using Nano Banana and Nano Banana Pro |
| **talking-avatar-video** | Create talking-head avatar videos using Grok Imagine Video via fal.ai |
| **vibe-coding** | Best practices for AI-assisted dev across Web, macOS, iOS, Windows |
| **vibe-idea-engine** | Generate and validate app ideas for vibe coding |
| **video-generator** | AI video production workflow using Remotion |
| **voxaigo-optimizer** | Optimize VoxAiGo transcription (Windows .NET + macOS Swift) |

## Cursor Skills (5)

Located in `cursor-skills/` — specific to Cursor IDE.

| Skill | Description |
|-------|-------------|
| **create-rule** | Create Cursor rules for persistent AI guidance |
| **create-skill** | Guide for creating Agent Skills for Cursor |
| **create-subagent** | Create custom subagents for specialized AI tasks |
| **migrate-to-skills** | Convert Cursor rules and commands to Skills format |
| **update-cursor-settings** | Modify Cursor/VSCode user settings |

## Installation

### Claude Code

Install a single skill:
```bash
# Clone the repo
git clone https://github.com/robbolivercreates/skills-rob.git

# Copy skills you want to ~/.claude/skills/
cp -r skills-rob/gemini-live-apps ~/.claude/skills/
```

Install all skills:
```bash
git clone https://github.com/robbolivercreates/skills-rob.git
cp -r skills-rob/*/ ~/.claude/skills/ 2>/dev/null
```

### Cursor IDE

```bash
cp -r skills-rob/cursor-skills/* ~/.cursor/skills-cursor/
```
