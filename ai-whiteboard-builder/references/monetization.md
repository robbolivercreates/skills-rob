# Monetization & Competitive Landscape

## Table of Contents
- [Competitive Analysis](#competitive-analysis)
- [Monetization Models](#monetization-models)
- [Recommended Pricing Strategy](#recommended-pricing-strategy)
- [AI Features by Value](#ai-features-by-value)
- [tldraw Playbook](#tldraw-playbook)
- [Market Opportunity](#market-opportunity)

---

## Competitive Analysis

### Key Players

| Product | AI Model | Free Tier | Paid | AI Credits |
|---------|----------|-----------|------|------------|
| **Miro** | Proprietary | 10 AI credits/mo | $8-20/user/mo | 25-100/mo by tier |
| **FigJam** | Proprietary | Limited | $12-45/editor/mo | 3,000-4,250/mo |
| **Whimsical** | ChatGPT | 100 total | $10-20/user/mo | 500-2,000/mo |
| **Eraser** | Proprietary | 10 diagrams | $10-20/user/mo | 20-40 + premium |
| **Excalidraw+** | GPT-4o + BYOK | Limited AI | $6/user/mo | 100 req/day |
| **AFFiNE** | Open-source | Full | $6.75/mo | Included |
| **Jeda AI** | Multi-LLM | Basic | $8.33/mo | Tiered |
| **tldraw** | Gemini 2.0 Flash | BYOK | $6K/yr SDK | N/A |

### Excalidraw+ Specifics
- Text-to-diagram and wireframe-to-code on paid tier
- BYOK support (OpenAI, Claude, Gemini, OpenRouter keys)
- 100 AI requests/day on Plus ($6/user/mo)
- No REST API yet (issue #10946)

### Gap in Market
No major "Excalidraw + AI" fork exists. Only one tiny fork (2 stars). The niche is wide open.

## Monetization Models

### A. AI Credit Tiers (Most Common)
- **Used by**: Miro, FigJam, Whimsical, Eraser
- Free tier gets minimal credits, paid tiers scale up
- Add-on credit packs for heavy users

### B. BYOK (Bring Your Own Key)
- **Used by**: Excalidraw+, tldraw
- User supplies their own LLM API key
- **Pro**: Zero AI cost for platform
- **Con**: Friction for non-technical users

### C. Feature-Gated
- **Used by**: FigJam, Miro
- Core product free, AI only on paid plans

### D. Tiered AI Quality
- **Used by**: Eraser (standard vs premium diagrams)
- Better models/output costs more
- Strong value differentiation

### E. Hybrid Seat + Usage
- Industry trend: seat-based dropped to 15%, hybrid surged to 41%
- Combine per-seat with AI credit limits

## Recommended Pricing Strategy

### Tier Structure

| Tier | Price | AI Credits | Key Features |
|------|-------|------------|--------------|
| **Free** | $0 | 0 | Full whiteboard, export PNG/SVG, local save, unlimited canvas |
| **Starter** | $8/user/mo | 200/mo | Text-to-diagram, AI mind maps, cloud storage, 5 projects |
| **Pro** | $16/user/mo | 1,000/mo | All AI features, real-time collab, unlimited projects, API access |
| **Team** | $24/user/mo | 3,000/mo | Team workspace, admin controls, priority support, SSO |
| **BYOK Add-on** | +$3/user/mo | Unlimited | Bring your own API key for unlimited AI usage |

### Revenue Levers
1. **AI credits as primary upsell** — free users see AI features but hit paywall
2. **BYOK for power users** — captures developers who want unlimited usage
3. **Team/Enterprise** — collaboration features drive per-seat revenue
4. **API access** — developers pay for programmatic whiteboard + AI

## AI Features by Value

Ranked by market adoption and revenue impact:

| Rank | Feature | Revenue Impact | Complexity |
|------|---------|---------------|------------|
| 1 | **Text-to-diagram/flowchart** | High | Medium |
| 2 | **Natural language to mind map** | High | Medium |
| 3 | **AI summarization of boards** | Medium-High | Low |
| 4 | **Smart auto-layout** | Medium | Medium |
| 5 | **Image/sketch to diagram** | Medium-High | High |
| 6 | **Wireframe-to-code** | High (devs) | High |
| 7 | **AI brainstorming/expansion** | Medium | Low |
| 8 | **Smart sticky clustering** | Medium | Medium |
| 9 | **AI-generated templates** | Low-Medium | Low |
| 10 | **Diagram-to-documentation** | Medium | Medium |

### Implementation Priority
**Phase 1 (MVP)**: Text-to-diagram, NL-to-mindmap, AI summarization
**Phase 2**: Auto-layout, image-to-diagram, brainstorming
**Phase 3**: Wireframe-to-code, documentation generation, API

## tldraw Playbook (Reference Case)

tldraw's strategy is the closest blueprint for "open-source whiteboard + AI":

1. **Make Real (2023)**: Users sketch wireframes → GPT-4V generates working HTML. Went viral: 10K+ GitHub stars in 2 weeks
2. **Growth engine**: AI features were free (BYOK), drove massive adoption
3. **Monetization**: SDK licensing at $6K/year per team (not AI itself)
4. **Funding**: $12M total ($2M seed, $10M Series A from Lux Capital)
5. **Key insight**: AI as viral growth mechanism, platform as revenue

### Applicable Lessons
- Launch with a "wow" AI demo that goes viral (text-to-diagram with animation)
- Offer BYOK for developers to minimize AI cost
- Monetize the platform/collaboration, not just AI credits
- Build SDK/API for developers to embed your tool

## Market Opportunity

- Online whiteboard market: **$6.7B by 2033** (12.3% CAGR)
- AI features are the primary battleground for differentiation
- Microsoft Copilot Canvas incoming — open-source/developer focus is more defensible
- Excalidraw has strong brand recognition in developer community
- Privacy-first and self-hostable options attract enterprise customers
