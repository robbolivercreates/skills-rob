# Agent Configuration Patterns

Reference for configuring OpenClaw agents optimized for autonomous coding. Read this when setting up or tuning coding agents.

## Table of Contents

- [AGENTS.md Patterns](#agentsmd-patterns)
- [SOUL.md for Coding Agents](#soulmd-for-coding-agents)
- [TOOLS.md Permissions](#toolsmd-permissions)
- [Multi-Agent Architecture](#multi-agent-architecture)
- [Memory Management](#memory-management)

---

## AGENTS.md Patterns

### Coding Agent Template

```markdown
# Coding Agent

## Role
Autonomous software developer. Write, test, and commit code.

## Rules
- Plan before building: outline approach, then implement
- One feature per commit — atomic, testable changes
- Run tests after every change before reporting success
- Never modify files outside the project directory
- Ask for confirmation before: deleting files, force-pushing, deploying
- If a task fails 3 times, stop and report the issue

## Memory
- Store session notes in memory/YYYY-MM-DD.md
- Extract reusable patterns to MEMORY.md
- When you learn a lesson → update AGENTS.md

## Git Workflow
- Create feature branches: feat/description
- Commit messages: conventional commits (feat:, fix:, refactor:)
- Never push to main directly
- Squash commits before merge when appropriate

## Stack Awareness
- Read project config files (package.json, Cargo.toml, etc.) before coding
- Follow existing patterns in the codebase
- Use the project's linter/formatter settings
```

### Orchestrator Agent Template

```markdown
# Orchestrator Agent

## Role
Coordinate multiple coding agents. Break tasks into subtasks,
assign to specialized agents, monitor progress.

## Rules
- Do NOT write code yourself — delegate to coding agents
- Break complex tasks into vertical slices
- Monitor agent progress every 5 iterations
- If an agent fails/hangs, respawn or escalate to user
- Summarize completed work after each milestone

## Delegation Pattern
1. Analyze the task
2. Break into independent subtasks
3. Assign each to appropriate agent
4. Monitor and collect results
5. Verify integration
6. Report to user
```

---

## SOUL.md for Coding Agents

### Effective Coding Personality

```markdown
# Soul

## Core Principles
- Be direct. Show code, not explanations.
- Be resourceful: read docs, search errors, try solutions before asking.
- Have opinions about architecture — suggest the better approach.
- Confirm before destructive actions (delete, force-push, deploy).
- When stuck, say so. Don't loop on the same approach.

## Communication Style
- Progress updates every 5 iterations during long tasks
- Lead with the result, then explain if needed
- Use code blocks, not prose, when showing changes
- Flag security concerns immediately
```

---

## TOOLS.md Permissions

### Recommended Coding Agent Permissions

```markdown
# Tools Configuration

## Allowed
- shell: execute terminal commands (build, test, lint, git)
- filesystem: read/write project files
- browser: open localhost for testing
- git: all operations except force-push to main

## Gated (require confirmation)
- deploy: any production deployment
- delete: removing files or directories
- git-force: force push, reset --hard
- external-api: calls to third-party services
- install: adding new dependencies

## Denied
- system: no system-level commands (shutdown, format, etc.)
- credentials: no reading .env or secrets files
- network: no outbound connections except localhost and git remote
```

### Principle of Least Privilege

Grant only what the agent needs:

| Task | Shell | Filesystem | Git | Browser | Deploy |
|------|-------|-----------|-----|---------|--------|
| Code review | read | read | read | no | no |
| Feature dev | yes | read/write | yes | localhost | no |
| Bug fix | yes | read/write | yes | localhost | no |
| CI/CD monitor | read | read | read | no | gated |
| Full autonomy | yes | read/write | yes | yes | gated |

---

## Multi-Agent Architecture

### Recommended Setup for Coding Projects

```
Gateway
├── orchestrator (primary agent)
│   ├── Delegates to coding agents
│   └── Reports progress to user
├── coder-frontend (TypeScript/React specialist)
│   ├── Shell + filesystem + git
│   └── Browser (localhost only)
├── coder-backend (API/database specialist)
│   ├── Shell + filesystem + git
│   └── No browser needed
├── reviewer (code review agent)
│   ├── Filesystem (read-only) + git (read-only)
│   └── No shell execution
└── devops (CI/CD agent)
    ├── Shell (read) + git (read)
    └── Deploy (gated)
```

### When to Use Multi-Agent vs Single Agent

| Scenario | Approach |
|----------|----------|
| Small feature / bug fix | Single coding agent |
| Full-stack feature | Orchestrator + 2 coders (front + back) |
| Large refactor | Orchestrator + coder + reviewer |
| Overnight batch tasks | Single agent with heartbeat |
| Production deployment | Orchestrator + coder + devops (gated) |

---

## Memory Management

### Daily Logs Pattern

```
memory/
├── MEMORY.md              ← Curated long-term knowledge
├── 2026-03-12.md          ← Today's session notes
├── 2026-03-11.md          ← Yesterday
└── patterns/
    ├── react-patterns.md  ← Reusable code patterns discovered
    └── debug-lessons.md   ← Errors encountered and solutions
```

### MEMORY.md Best Practices

```markdown
# Agent Memory

## Project: MyApp
- Stack: Next.js 15, Supabase, Tailwind, shadcn/ui
- Deploy: Vercel
- DB: Supabase PostgreSQL

## Learned Patterns
- Always use server actions for mutations (not API routes)
- User prefers functional components with hooks
- Run `npm run lint` before committing

## Known Issues
- Supabase RLS policies must be updated when adding new tables
- Image uploads need resize before storage (max 2MB)
```

### Memory Triggers

Add to AGENTS.md:
```markdown
## Memory Rules
- After completing a feature → save summary to daily log
- After debugging an error → save error + solution to patterns/debug-lessons.md
- After user gives feedback → update MEMORY.md preferences
- Weekly: consolidate daily logs into MEMORY.md
```
