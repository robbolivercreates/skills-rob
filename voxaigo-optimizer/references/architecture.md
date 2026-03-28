# VoxAiGo Architecture Reference

## Project Locations
- **Windows**: `/Users/robsonoliveira/Desktop/VoxAiGo images/VoxAiGo-Windows/`
- **macOS**: `/Users/robsonoliveira/Desktop/VoxAiGo images/VoxAiGo-macOS/`

## Windows Stack (.NET 8.0 / WPF)

### Key Files
| File | Purpose |
|------|---------|
| `src/VoxAiGo.Core/Services/WhisperService.cs` | Whisper.net 1.5.0 integration |
| `src/VoxAiGo.Core/Services/GeminiTranscriptionService.cs` | Direct Gemini API (BYOK) |
| `src/VoxAiGo.Core/Services/SupabaseTranscriptionService.cs` | Cloud proxy |
| `src/VoxAiGo.Core/Services/PromptBuilder.cs` | 15 modes, prompt generation |
| `src/VoxAiGo.Core/Services/WakeWordDetector.cs` | Wake word parsing |
| `src/VoxAiGo.Core/Managers/SettingsManager.cs` | Encrypted settings (DPAPI) |
| `src/VoxAiGo.Core/Managers/SubscriptionManager.cs` | Tier gating, limits |
| `src/VoxAiGo.Core/Managers/ConversationReplyManager.cs` | Reply state machine |
| `src/VoxAiGo.App/ViewModels/MainViewModel.cs` | Orchestration (~600 lines) |
| `src/VoxAiGo.App/Platform/AudioRecorder.cs` | WASAPI capture + resampling |
| `src/VoxAiGo.App/Platform/GlobalHotkeyManager.cs` | Ctrl+Space / Ctrl+Shift+R |

### Dependencies
- Whisper.net 1.5.0 + Whisper.net.Runtime 1.5.0
- NAudio 2.2.1 + NAudio.Wasapi 2.2.1
- CommunityToolkit.Mvvm 8.2.2
- Model: `ggml-base.bin` in `Models/` directory

### Current Whisper Configuration
```csharp
// WhisperService.cs — processor recreated per transcription
_processor = _factory!.CreateBuilder()
    .WithLanguage(outputLanguage.Code)
    .Build();

// Audio resampling
var resampler = new MediaFoundationResampler(reader, targetFormat);
resampler.ResamplerQuality = 60; // high quality
```

### Engine Routing (MainViewModel)
1. BYOK (user API key) — always wins
2. Supabase cloud — Pro/Trial with internet
3. Whisper local — Free/Offline
4. None — not authenticated

## macOS Stack (Swift / SwiftUI)

### Key Files
| File | Purpose |
|------|---------|
| `Sources/VibeFlow/Managers/WhisperEngine.swift` | WhisperKit 0.9.0 integration |
| `Sources/GeminiService.swift` | Direct Gemini REST API (BYOK) |
| `Sources/VibeFlow/Managers/SupabaseService.swift` | Cloud transcription proxy |
| `Sources/AudioRecorder.swift` | AVFoundation recording |
| `Sources/VoxAiGoViewModel.swift` | Main orchestration (~800 lines) |
| `Sources/TranscriptionMode.swift` | 15 modes + system prompts |
| `Sources/VibeFlow/Managers/SubscriptionManager.swift` | Tier gating |
| `Sources/ClipboardHelper.swift` | Auto-paste via CGEvent |

### Dependencies
- WhisperKit 0.9.0 (from argmaxinc/WhisperKit)
- Model: `openai_whisper-small` (~461MB bundled or auto-download)
- Target: macOS 14.0+ (Sonoma)

### Current Whisper Configuration
```swift
// WhisperEngine.swift
let config = WhisperKitConfig(model: "openai_whisper-small", modelFolder: bundleModelPath)
let kit = try await WhisperKit(config)
let options = DecodingOptions(task: .transcribe, language: language)
let results = try await kit.transcribe(audioPath: tempURL.path, decodeOptions: options)
```

### Audio Format
- Recording: 44.1kHz AAC Mono (M4A)
- WhisperKit handles internal conversion to 16kHz PCM
- Level sampling: 30ms timer

## Shared Architecture Patterns
- **Gemini model**: gemini-2.5-flash (both platforms)
- **Supabase backend**: Same edge function for cloud transcription
- **15 transcription modes** with per-mode temperature/tokens
- **Subscription tiers**: Free (75 Whisper/month), Trial (50 total), Pro (unlimited)
- **48h offline grace period** for online validation
- **Wake word**: "Hey Vox" with aliases
- **Conversation Reply**: Translate foreign text + record reply
