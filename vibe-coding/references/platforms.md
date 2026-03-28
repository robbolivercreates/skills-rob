# Platform Guide

Reference for choosing stack and setup per platform. Read this when the user specifies a target platform.

## Table of Contents

- [Web Apps](#web-apps)
- [macOS Apps](#macos-apps)
- [iOS Apps](#ios-apps)
- [Windows Apps](#windows-apps)
- [Cross-Platform](#cross-platform)
- [Stack Decision Matrix](#stack-decision-matrix)

---

## Web Apps

### Recommended Stacks

| Type | Stack | When to Use |
|------|-------|-------------|
| Landing page / Marketing | HTML + Tailwind + Vercel | Simple, fast, SEO-friendly |
| SPA / Dashboard | Vite + React + Tailwind + shadcn/ui | Client-heavy, no SSR needed |
| Full-stack SaaS | Next.js App Router + Tailwind + shadcn/ui + Supabase | Auth, DB, API routes, SSR |
| Rapid prototype | Bolt.new or v0.dev | Throwaway prototypes, visual iteration |

### Scaffold Prompt

```
Create a Next.js 15 app with App Router, TypeScript, Tailwind CSS, and shadcn/ui.
Include: Supabase auth (email + Google), basic layout with sidebar navigation,
dark mode toggle. Structure: src/app/ for routes, src/components/ for UI,
src/lib/ for utilities.
```

### Deploy

- **Vercel**: `npx vercel` — zero-config for Next.js
- **Netlify**: Good for static sites
- **Supabase**: Backend + DB + Auth in one

---

## macOS Apps

### Recommended Stacks

| Type | Stack | When to Use |
|------|-------|-------------|
| Native menu bar app | Swift + SwiftUI | Lightweight utilities, system integration |
| Full native app | Swift + SwiftUI + SwiftData | Data-driven apps, document-based |
| Port from web | Electron + React | Reuse web codebase |
| Cross-platform | Flutter | Share code with iOS/Android |

### Scaffold Prompt

```
Create a macOS app using Swift and SwiftUI targeting macOS 14+.
Include: Main window with sidebar NavigationSplitView, menu bar integration,
SwiftData for local persistence, Settings window.
Project structure: Models/, Views/, ViewModels/, Services/.
```

### Key Considerations

- Use `@main` App protocol, not AppDelegate (modern SwiftUI)
- Request entitlements explicitly (network, file access, microphone)
- For distribution: Developer ID signing or Mac App Store
- Use SPM (Swift Package Manager) for dependencies
- XPC Services for background processing

---

## iOS Apps

### Recommended Stacks

| Type | Stack | When to Use |
|------|-------|-------------|
| Native iOS | Swift + SwiftUI | Best UX, full platform access |
| Cross-platform mobile | React Native + Expo | Share code with Android, faster iteration |
| Cross-platform mobile | Flutter | High-performance custom UI |
| Simple app / MVP | React Native + Expo | Fastest path to App Store |

### Scaffold Prompt (Native)

```
Create an iOS app using Swift and SwiftUI targeting iOS 17+.
Include: TabView navigation with 3 tabs, CoreData or SwiftData persistence,
async/await networking layer, push notification setup.
Structure: Models/, Views/, ViewModels/, Services/, Extensions/.
```

### Scaffold Prompt (React Native)

```
Create a React Native app with Expo SDK 52, TypeScript, and Expo Router.
Include: Tab navigation, AsyncStorage for local data, expo-auth-session
for authentication, React Native Paper or Tamagui for UI components.
```

### Key Considerations

- Use Expo for React Native (managed workflow avoids native build complexity)
- SwiftUI previews accelerate visual iteration
- TestFlight for beta distribution
- App Store Review: follow Human Interface Guidelines

---

## Windows Apps

### Recommended Stacks

| Type | Stack | When to Use |
|------|-------|-------------|
| Native desktop | .NET 8 + WPF or WinUI 3 | Rich Windows integration, enterprise |
| Modern native | .NET 8 + WinUI 3 (Windows App SDK) | Modern UI, Windows 10/11 |
| Cross-platform desktop | Electron + React | Reuse web codebase |
| Cross-platform desktop | .NET MAUI | Share code with macOS/iOS/Android |
| Lightweight tool | Python + tkinter or PyQt | Scripts with UI, utilities |

### Scaffold Prompt

```
Create a Windows desktop app using .NET 8 and WinUI 3 (Windows App SDK).
Include: NavigationView with multiple pages, local SQLite storage,
MVVM architecture with CommunityToolkit.Mvvm, app settings page.
Structure: Models/, Views/, ViewModels/, Services/, Helpers/.
```

### Key Considerations

- WinUI 3 is the modern replacement for WPF (but WPF still valid for enterprise)
- MSIX packaging for distribution
- Use NuGet for dependencies
- For admin-level operations, request UAC elevation explicitly

---

## Cross-Platform

### When to Go Cross-Platform

- Same app needed on 2+ platforms
- UI is relatively standard (not heavily platform-specific)
- Small team, limited time

### When to Stay Native

- Deep OS integration needed (system APIs, hardware access)
- Performance-critical (audio, video, real-time processing)
- Platform-specific UX expectations matter

### Cross-Platform Options

| Framework | Platforms | Language | Best For |
|-----------|-----------|----------|----------|
| React Native + Expo | iOS, Android | TypeScript | Mobile apps with web skills |
| Flutter | iOS, Android, Web, Desktop | Dart | Custom UI, high performance |
| Electron | Windows, macOS, Linux | TypeScript | Desktop apps from web code |
| .NET MAUI | Windows, macOS, iOS, Android | C# | .NET ecosystem apps |
| Tauri | Windows, macOS, Linux | Rust + Web | Lightweight desktop apps |

---

## Stack Decision Matrix

Quick decision guide:

```
What are you building?
├── Web app
│   ├── Landing page → HTML + Tailwind + Vercel
│   ├── SPA/Dashboard → Vite + React + shadcn/ui
│   └── Full-stack SaaS → Next.js + Supabase
├── Mobile app
│   ├── iOS only → Swift + SwiftUI
│   ├── iOS + Android → React Native + Expo (or Flutter)
│   └── Quick MVP → React Native + Expo
├── Desktop app
│   ├── macOS only → Swift + SwiftUI
│   ├── Windows only → .NET 8 + WinUI 3
│   ├── Both + Linux → Electron (or Tauri)
│   └── All platforms → Flutter (or .NET MAUI)
└── Prototype / test idea
    └── Bolt.new or v0.dev → then migrate to proper stack
```
