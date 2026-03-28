# Troubleshooting Guide

Debug and problem resolution guide for vibe coding. Read this when encountering errors, broken builds, or unexpected behavior.

## Table of Contents

- [Error Triage](#error-triage)
- [Common Errors by Platform](#common-errors-by-platform)
- [Git Recovery](#git-recovery)
- [When AI Gets Stuck](#when-ai-gets-stuck)
- [Environment Issues](#environment-issues)
- [Security Checklist](#security-checklist)

---

## Error Triage

### Step 1: Read the Error

Errors have structure. Look for:

```
[ERROR TYPE]: [What went wrong]
    at [file:line] ← WHERE the problem is
    at [file:line] ← WHAT called it
```

Copy the **full error + stack trace**. Never summarize — paste the complete output.

### Step 2: Classify

| Error Type | Meaning | Action |
|-----------|---------|--------|
| `SyntaxError` / `CompileError` | Typo or malformed code | Paste error, ask AI to fix |
| `TypeError` / `null reference` | Data not in expected shape | Check API response / data flow |
| `ModuleNotFoundError` / `Cannot find module` | Missing dependency | Install package |
| `NetworkError` / `CORS` / `403` | API/connection issue | Check URL, auth, CORS config |
| `Build failed` | Something wrong in project config | Paste full build log |
| Blank screen / no error | UI renders nothing | Check browser console (F12) |

### Step 3: Share Context with AI

Template:

```
I'm getting this error when [action]:

[FULL ERROR]

Expected: [what should happen]
Actual: [what happens]
Files: [relevant file paths]
I tried: [what you already attempted]
```

---

## Common Errors by Platform

### Web (React / Next.js)

| Error | Cause | Fix |
|-------|-------|-----|
| `Hydration mismatch` | Server/client HTML differs | Wrap dynamic content in `useEffect` or `dynamic()` with `ssr: false` |
| `Module not found` | Package not installed | `npm install [package]` |
| `CORS error` | Browser blocking API call | Add API proxy in next.config.js or use server-side route |
| `"window is not defined"` | SSR trying to use browser API | Use `typeof window !== 'undefined'` check |
| Build works, deploy fails | Env vars missing on host | Add env vars in Vercel/Netlify dashboard |

### iOS / macOS (Swift)

| Error | Cause | Fix |
|-------|-------|-----|
| `Thread 1: Fatal error` | Force-unwrapped nil | Use `if let` or `guard let` instead of `!` |
| `Cannot find type 'X'` | Missing import or typo | Add `import Framework` at top |
| Signing error | Provisioning profile issue | Check Xcode signing settings |
| `@MainActor` warning | Async code not on main thread | Add `@MainActor` or `MainActor.run {}` |
| Preview crash | Preview data missing | Add `#Preview` with mock data |

### Windows (.NET)

| Error | Cause | Fix |
|-------|-------|-----|
| `NullReferenceException` | Accessing null object | Add null checks, use `?.` operator |
| `System.IO.FileNotFoundException` | DLL or file missing | Check NuGet packages, rebuild |
| `XAML parse error` | Malformed UI markup | Check XAML syntax, matching tags |
| `Access denied` | Missing permissions | Run as admin or request UAC |
| `PlatformNotSupportedException` | API not available on this OS | Check Windows version requirements |

---

## Git Recovery

### "I broke everything"

```bash
# See recent history
git log --oneline -10

# Go back to last working state
git stash                    # Save current changes
git checkout <commit-hash>   # Go back to working commit
```

### "I want to undo the last change"

```bash
git diff                    # See what changed
git checkout -- <file>      # Undo changes in one file
git stash                   # Or save changes for later
```

### "I forgot to commit and now it's a mess"

```bash
git stash                    # Save everything
git stash list               # See saved states
git stash pop                # Restore latest saved state
```

### Best Practice: Commit After Every Working Feature

```bash
git add <specific-files>
git commit -m "feat: add login screen"
# Now you can always go back to this point
```

---

## When AI Gets Stuck

### Signs AI is Stuck

- Same fix suggested 3+ times
- Fix creates new errors
- Code gets increasingly complex without progress
- AI starts removing features to "simplify"

### Recovery Strategies

1. **Narrow scope**: Instead of "fix this page", ask about one specific line
2. **Reset context**: Summarize project state, start fresh conversation
3. **Go back**: `git checkout` to last working commit, try different approach
4. **Isolate**: Create minimal reproduction of the bug
5. **Search**: Google the exact error message — often a known issue

### Complexity Ceiling

When a feature keeps failing:

```
Stop. Let me rethink this.

Current approach: [what we're trying]
Problem: [why it keeps failing]
Constraints: [what must stay the same]

Suggest 3 alternative approaches, with pros/cons for each.
```

---

## Environment Issues

### Node.js / npm

```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install

# Check Node version
node --version
# Use nvm to switch versions if needed
nvm use 20
```

### Xcode

```bash
# Clean build folder
# In Xcode: Product → Clean Build Folder (Cmd+Shift+K)

# Reset package cache
# File → Packages → Reset Package Caches

# If all else fails, delete DerivedData
rm -rf ~/Library/Developer/Xcode/DerivedData
```

### .NET

```bash
# Clean and rebuild
dotnet clean
dotnet restore
dotnet build

# Clear NuGet cache
dotnet nuget locals all --clear
```

### Python

```bash
# Create clean virtual environment
python3 -m venv .venv
source .venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

---

## Security Checklist

Review before shipping any app:

- [ ] API keys are in `.env` / environment variables, NOT in code
- [ ] `.env` is in `.gitignore`
- [ ] User input is validated/sanitized
- [ ] Auth tokens stored securely (Keychain on Apple, SecureStorage on mobile)
- [ ] HTTPS for all API calls
- [ ] No `console.log` with sensitive data in production
- [ ] Database queries use parameterized queries (no string concatenation)
- [ ] File uploads have size/type limits
- [ ] Error messages don't expose internal details to users
