# Heartbeat & Autonomous Workflow Patterns

Reference for configuring HEARTBEAT.md and autonomous coding workflows. Read this when setting up proactive/scheduled coding automation.

## Table of Contents

- [HEARTBEAT.md Basics](#heartbeatmd-basics)
- [Coding Automation Patterns](#coding-automation-patterns)
- [Overnight Coding Workflow](#overnight-coding-workflow)
- [CI/CD Monitoring](#cicd-monitoring)
- [Cost Control](#cost-control)

---

## HEARTBEAT.md Basics

Every 30 minutes (configurable), OpenClaw reads HEARTBEAT.md and acts on pending items.

### Format

```markdown
# Heartbeat

## Every Check
- [ ] Check GitHub notifications for assigned issues
- [ ] Review open PRs that need attention

## Daily (morning)
- [ ] Run test suite, report failures
- [ ] Check dependency updates (npm outdated / pip list --outdated)

## Weekly (Monday)
- [ ] Generate weekly progress summary from git log
- [ ] Review and consolidate memory files
```

### How It Works

1. Agent reads HEARTBEAT.md on schedule
2. Evaluates each item — does it need action?
3. If yes → executes and messages user
4. If no → responds HEARTBEAT_OK (silently dropped by Gateway)

### Configure Interval

In gateway config:
```json
{
  "heartbeat": {
    "intervalMinutes": 30,
    "quietHours": { "start": "23:00", "end": "07:00" }
  }
}
```

---

## Coding Automation Patterns

### Pattern 1: Fix Tests via Telegram

User sends: `fix tests`

Agent flow:
1. Pull latest from branch
2. Run test suite
3. Analyze failures
4. Fix code
5. Run tests again
6. If green → commit + push
7. Send progress every 5 iterations

HEARTBEAT.md entry:
```markdown
- [ ] If user sent "fix tests", run test suite, fix failures, commit when green
```

### Pattern 2: PR Review Bot

```markdown
## PR Monitoring
- [ ] Check for new PRs on repos: user/repo-1, user/repo-2
- [ ] For each new PR:
  - Read changed files
  - Check for security issues (hardcoded secrets, SQL injection, XSS)
  - Check for missing error handling
  - Post review comment with findings
  - Label as "reviewed-by-agent"
```

### Pattern 3: Issue-to-Code Pipeline

```markdown
## Issue Automation
- [ ] Check GitHub issues labeled "agent-ready"
- [ ] For each issue:
  - Create feature branch: feat/issue-{number}
  - Implement based on issue description
  - Run tests
  - Create PR with issue reference
  - Message user: "PR ready for issue #{number}"
```

### Pattern 4: Dependency Monitor

```markdown
## Dependencies
- [ ] Check for security vulnerabilities: npm audit / pip audit
- [ ] If critical vulnerabilities found:
  - Create branch: fix/security-update
  - Update affected packages
  - Run tests
  - If green → create PR
  - If red → message user with details
```

---

## Overnight Coding Workflow

### Setup for Overnight Autonomous Work

1. **Prepare task list** — Clear, specific tasks in priority order
2. **Gate destructive actions** — TOOLS.md must require confirmation for deploy/delete
3. **Set progress notifications** — Every 5 iterations via Telegram/Slack
4. **Set spending cap** — API provider hard limit

### HEARTBEAT.md for Overnight

```markdown
# Overnight Tasks (priority order)

## Task 1: Add user settings page
- [ ] Create Settings model in database
- [ ] Build API endpoint for CRUD settings
- [ ] Create Settings UI page
- [ ] Add navigation link
- [ ] Run tests, commit if green
- [ ] Message: "Task 1 complete" or "Task 1 blocked: {reason}"

## Task 2: Fix responsive layout on dashboard
- [ ] Identify breakpoint issues
- [ ] Fix mobile layout (< 640px)
- [ ] Fix tablet layout (640-1024px)
- [ ] Test in browser, commit if working
- [ ] Message: "Task 2 complete" or "Task 2 blocked: {reason}"

## Rules
- Stop after 3 failed attempts on any task, move to next
- Never deploy to production
- Commit after each working change
- Total budget limit: $15 for this session
```

### Morning Review Checklist

After overnight run:
1. Check messages for status updates
2. Review git log for commits made
3. Run full test suite
4. Review code changes (especially auth/data/payment)
5. Merge or adjust as needed

---

## CI/CD Monitoring

### GitHub Actions Monitor

```markdown
## CI/CD
- [ ] Check GitHub Actions status for main branch
- [ ] If build failed:
  - Pull logs
  - Analyze failure
  - If fixable (lint error, test flake) → fix and push
  - If complex → message user with summary
- [ ] If deploy succeeded → message "Deploy to staging successful"
```

---

## Cost Control

### API Cost by Activity

| Activity | Estimated Cost |
|----------|---------------|
| Simple heartbeat check | $0.01-0.05 |
| Code review (1 PR) | $0.10-0.50 |
| Feature implementation | $1-5 |
| Overnight session (4-6 tasks) | $5-15 |
| Full day active coding | $10-30 |

### Cost Prevention

```markdown
## Cost Rules (add to AGENTS.md)
- Set API provider hard spending cap: $50/month
- Heartbeat interval: 60 min (not 30) for cost savings
- Use Claude Sonnet for routine tasks, Opus only for complex reasoning
- Quiet hours: 23:00-07:00 (unless overnight tasks active)
- Max iterations per heartbeat task: 20
- If approaching budget limit → notify user and pause
```

### Model Selection Strategy

| Task Type | Recommended Model | Why |
|-----------|------------------|-----|
| Heartbeat checks | Haiku / Sonnet | Low cost, simple evaluation |
| Code writing | Sonnet | Good balance cost/quality |
| Architecture decisions | Opus | Complex reasoning needed |
| Code review | Sonnet | Pattern matching sufficient |
| Debugging complex issues | Opus | Deep analysis needed |
