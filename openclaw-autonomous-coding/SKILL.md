---
name: openclaw-autonomous-coding
description: Optimize OpenClaw agents for autonomous vibe coding workflows. Best practices for AGENTS.md, HEARTBEAT.md, TOOLS.md, SOUL.md configuration, multi-agent architecture, overnight coding sessions, CI/CD monitoring, security hardening, cost control, and memory management. Use when the user asks to configure OpenClaw for coding, set up autonomous coding agents, optimize their OpenClaw setup, create heartbeat workflows, configure coding agent permissions, set up overnight coding, review agent security, or manage multi-agent architectures. Triggers on "OpenClaw", "autonomous coding", "heartbeat", "coding agent", "AGENTS.md", "overnight coding", "agent security", "multi-agent", "OpenClaw skills", "Molty", "Moltbot".
---

# OpenClaw Autonomous Coding

Optimize OpenClaw agents for autonomous vibe coding workflows.

## Architecture Overview

```
Gateway (port :18789)
├── SOUL.md     ← Agent personality & principles
├── AGENTS.md   ← Operating rules & workflows
├── TOOLS.md    ← Permission gating
├── HEARTBEAT.md ← Autonomous task scheduling
└── memory/     ← Persistent context
```

## Core Workflow: Autonomous Coding Loop

### 1. Configure Agent Identity

Set SOUL.md for coding focus:
- Direct communication — show code, not explanations
- Resourceful — try solutions before asking
- Confirm before destructive actions
- Report when stuck, don't loop

### 2. Define Operating Rules (AGENTS.md)

Key rules for coding agents:
- Plan before building
- One feature per commit (atomic, testable)
- Run tests after every change
- Git workflow: feature branches, conventional commits
- Read project config before coding, follow existing patterns

See [references/agents-config.md](references/agents-config.md) for complete templates.

### 3. Gate Permissions (TOOLS.md)

| Permission | Level |
|-----------|-------|
| Shell, filesystem, git | Allowed |
| Deploy, delete, force-push | Gated (require confirmation) |
| System commands, credentials | Denied |

See [references/agents-config.md](references/agents-config.md) → TOOLS.md Permissions.

### 4. Set Up Autonomous Tasks (HEARTBEAT.md)

Configure proactive tasks the agent runs on schedule (every 30-60 min):
- GitHub notifications / PR monitoring
- Test suite monitoring
- Dependency security checks
- Issue-to-code automation

See [references/heartbeat-patterns.md](references/heartbeat-patterns.md) for all patterns.

### 5. Secure the Setup

- Bind gateway to loopback only (127.0.0.1)
- Enable token auth
- Audit all skills before enabling
- Set API spending caps
- Deploy watchdog health check

See [references/security.md](references/security.md) for full hardening guide.

---

## Quick Recipes

### "Fix tests" via Telegram
Send `fix tests` → agent pulls, runs tests, fixes failures, commits when green, reports progress every 5 iterations.

### Overnight Coding Session
1. Write task list in HEARTBEAT.md (specific, priority-ordered)
2. Gate deploys in TOOLS.md
3. Set progress notifications every 5 iterations
4. Set spending cap ($15/session)
5. Morning: review git log, run tests, review code changes

### PR Review Bot
Add to HEARTBEAT.md: monitor repos for new PRs, check for security issues + missing error handling, post review comments.

### Issue-to-Code Pipeline
Monitor issues labeled "agent-ready" → create branch → implement → run tests → create PR → notify user.

---

## Cost Management

| Usage Level | Monthly Cost |
|-------------|-------------|
| Light (heartbeat checks) | $18-36 |
| Active coding | $270-540 |
| Use Sonnet for routine, Opus for complex reasoning |

Set hard caps at API provider level. Use 60-min heartbeat interval instead of 30 for savings.

---

## Quick Reference

| Need | Reference |
|------|-----------|
| Agent config templates (AGENTS.md, SOUL.md, TOOLS.md) | [references/agents-config.md](references/agents-config.md) |
| Heartbeat & autonomous patterns | [references/heartbeat-patterns.md](references/heartbeat-patterns.md) |
| Security hardening | [references/security.md](references/security.md) |
