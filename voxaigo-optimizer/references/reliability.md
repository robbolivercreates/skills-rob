# Reliability & Error Handling Guide

## Table of Contents
1. [Transcription Reliability](#transcription-reliability)
2. [Audio Pipeline Hardening](#audio-hardening)
3. [Network Resilience](#network-resilience)
4. [Fallback Chain](#fallback-chain)
5. [Hallucination Prevention](#hallucination)
6. [Language Detection](#language-detection)
7. [Monitoring & Diagnostics](#monitoring)

---

## Transcription Reliability <a id="transcription-reliability"></a>

### Common Whisper Failure Modes
| Problem | Cause | Fix |
|---------|-------|-----|
| Hallucinations ("Thank you", "Subscribe") | Silence in audio | Apply VAD before transcription |
| Wrong language output | Auto-detect fails | Force language code explicitly |
| Repeated phrases | Temperature too low + poor audio | Set temperature fallback (0.0 → 0.2 → 0.4) |
| Missing words | Model too small | Upgrade model (base → medium/large-v3-turbo) |
| Garbled output | Audio quality issues | Add noise reduction preprocessing |
| Slow processing | No GPU / large audio | Enable GPU runtime + trim silence |

### Temperature Fallback Strategy
```
Attempt 1: temperature = 0.0 (deterministic)
  → If compression_ratio > 2.4 OR avg_log_prob < -1.0:
Attempt 2: temperature = 0.2
  → If still bad:
Attempt 3: temperature = 0.4
  → If still bad:
Attempt 4: temperature = 0.6 (accept result)
```

### Windows Implementation
```csharp
public async Task<string> TranscribeWithFallback(float[] samples, string language)
{
    float[] temperatures = { 0.0f, 0.2f, 0.4f, 0.6f };

    foreach (var temp in temperatures)
    {
        var processor = _factory.CreateBuilder()
            .WithLanguage(language)
            .WithTemperature(temp)
            .WithNoSpeechThreshold(0.6f)
            .Build();

        var result = await ProcessSegments(processor, samples);

        // Validate result quality
        if (!IsHallucination(result) && result.Length > 0)
            return result;
    }

    return ""; // All attempts failed
}

private bool IsHallucination(string text)
{
    var hallucinations = new[] {
        "thank you", "thanks for watching", "subscribe",
        "obrigado", "obrigada", "tchau", "até mais",
        "please subscribe", "like and subscribe"
    };
    var lower = text.Trim().ToLowerInvariant();
    return hallucinations.Any(h => lower == h || lower.StartsWith(h));
}
```

---

## Audio Pipeline Hardening <a id="audio-hardening"></a>

### Input Validation
```
Before transcription, validate:
1. Audio duration >= 500ms (reject accidental taps)
2. Audio has speech (RMS > threshold)
3. Audio is not clipping (peak < 0.95)
4. Sample rate is correct (16kHz for Whisper)
5. Audio is mono (mix to mono if stereo)
```

### Noise Reduction Preprocessing
```
Pipeline order:
1. High-pass filter at 80Hz (remove rumble)
2. Noise gate at -40dB (suppress background)
3. Normalize to -3dB peak
4. VAD trim (remove leading/trailing silence)
5. Send to Whisper
```

### Windows: Robust Resampling
```csharp
// Handle edge cases in resampling
public float[] SafeResample(byte[] audioData)
{
    try
    {
        using var stream = new MemoryStream(audioData);
        using var reader = new WaveFileReader(stream);

        // Validate input format
        if (reader.TotalTime.TotalMilliseconds < 100)
            throw new InvalidOperationException("Audio too short");

        if (reader.WaveFormat.SampleRate == 16000 &&
            reader.WaveFormat.Channels == 1)
        {
            // Already in correct format, skip resampling
            return ReadSamples(reader);
        }

        using var resampler = new MediaFoundationResampler(reader, TargetFormat);
        resampler.ResamplerQuality = 60;
        return ReadSamples(resampler);
    }
    catch (Exception ex)
    {
        // Log and rethrow with context
        throw new AudioProcessingException($"Resample failed: {ex.Message}", ex);
    }
}
```

---

## Network Resilience <a id="network-resilience"></a>

### Retry with Exponential Backoff
```csharp
// For Supabase and Gemini API calls
public async Task<T> RetryAsync<T>(Func<Task<T>> operation, int maxRetries = 3)
{
    for (int i = 0; i < maxRetries; i++)
    {
        try
        {
            return await operation();
        }
        catch (HttpRequestException ex) when (IsTransient(ex))
        {
            if (i == maxRetries - 1) throw;
            await Task.Delay(TimeSpan.FromMilliseconds(Math.Pow(2, i) * 500));
        }
    }
    throw new UnreachableException();
}

private bool IsTransient(HttpRequestException ex)
{
    return ex.StatusCode is
        HttpStatusCode.TooManyRequests or    // 429
        HttpStatusCode.ServiceUnavailable or  // 503
        HttpStatusCode.GatewayTimeout or      // 504
        null;                                 // Network failure
}
```

### Swift Equivalent
```swift
func retryAsync<T>(maxRetries: Int = 3, operation: () async throws -> T) async throws -> T {
    for attempt in 0..<maxRetries {
        do {
            return try await operation()
        } catch let error as URLError where isTransient(error) {
            if attempt == maxRetries - 1 { throw error }
            try await Task.sleep(nanoseconds: UInt64(pow(2.0, Double(attempt)) * 500_000_000))
        }
    }
    fatalError("Unreachable")
}
```

### Request Timeout Configuration
```
Current: Default HttpClient timeout (~100s) — TOO LONG for voice UX
Recommended:
  - Transcription API: 30s timeout
  - Auth/token refresh: 10s timeout
  - Analytics (fire-and-forget): 5s timeout
```

---

## Fallback Chain <a id="fallback-chain"></a>

### Current Chain (Both Platforms)
```
BYOK → Supabase Cloud → Whisper Local → Error
```

### Improved Chain
```
BYOK → Supabase Cloud ──(fail)──→ Whisper Local ──(fail)──→ Error with context
         │                              │
         └──(429 rate limit)──→ Whisper Local (temp fallback)
         └──(timeout)──→ Retry once → Whisper Local
         └──(auth expired)──→ Refresh token → Retry → Whisper Local
```

### Implementation
```csharp
public async Task<string> TranscribeWithFullFallback(byte[] audio, TranscriptionMode mode, SpeechLanguage lang)
{
    // Try primary service
    try
    {
        return await _primaryService.TranscribeAsync(audio, mode, lang);
    }
    catch (HttpRequestException ex) when (ex.StatusCode == HttpStatusCode.Unauthorized)
    {
        // Token expired — refresh and retry
        await _authService.RefreshTokenAsync();
        try
        {
            return await _primaryService.TranscribeAsync(audio, mode, lang);
        }
        catch { /* Fall through to fallback */ }
    }
    catch (Exception ex)
    {
        // Log cloud failure for diagnostics
        LogTranscriptionFailure("cloud", ex);
    }

    // Fallback to local Whisper
    try
    {
        var result = await _whisperService.TranscribeAsync(audio, mode, lang);
        NotifyUserOfFallback("Using local transcription (cloud unavailable)");
        return result;
    }
    catch (Exception ex)
    {
        LogTranscriptionFailure("whisper", ex);
        throw new TranscriptionException("All transcription services failed", ex);
    }
}
```

---

## Hallucination Prevention <a id="hallucination"></a>

### Known Whisper Hallucination Patterns
```
English: "Thank you", "Thanks for watching", "Please subscribe",
         "Like and subscribe", "See you next time", "Bye"
Portuguese: "Obrigado", "Obrigada", "Tchau", "Até mais",
            "Legendas pela comunidade", "Inscreva-se"
Spanish: "Gracias", "Suscríbete", "Hasta luego"
```

### Prevention Strategies
1. **VAD preprocessing** — Remove silence that triggers hallucinations
2. **Initial prompt** — Guide Whisper with context
3. **Result validation** — Filter known hallucination strings
4. **Minimum confidence** — Reject low avg_log_prob segments

### Initial Prompt Technique
```csharp
// Provide context to reduce hallucinations
_factory.CreateBuilder()
    .WithLanguage(lang)
    .WithPrompt("The following is a voice transcription in {language}.")
    .Build();
```

```swift
// WhisperKit
let options = DecodingOptions(
    task: .transcribe,
    language: language,
    promptTokens: tokenize("The following is a voice transcription."),
    suppressBlank: true
)
```

---

## Language Detection <a id="language-detection"></a>

### Current Issue
Both platforms force language code — no auto-detection validation.

### Improved Approach
```
1. User selects target language (e.g., Portuguese)
2. Whisper transcribes with forced language
3. Post-process: validate output language matches expected
4. If mismatch detected (e.g., user spoke English but PT forced):
   → Re-transcribe with detected language
   → Or notify user
```

### Language Validation Heuristic
```csharp
// Simple character-frequency check
public string DetectLanguageHeuristic(string text)
{
    var accentedChars = text.Count(c => "àáâãçéêíóôõú".Contains(c));
    var totalAlpha = text.Count(char.IsLetter);

    if (totalAlpha == 0) return "unknown";

    float accentRatio = (float)accentedChars / totalAlpha;
    if (accentRatio > 0.02f) return "pt"; // Portuguese
    if (text.Contains("ñ")) return "es";  // Spanish
    return "en"; // Default English
}
```

---

## Monitoring & Diagnostics <a id="monitoring"></a>

### Metrics to Capture Per Transcription
```json
{
    "timestamp": "2026-03-08T10:30:00Z",
    "engine": "whisper|supabase|byok",
    "model": "ggml-base|whisper-small",
    "language": "pt",
    "mode": "text",
    "audio_duration_ms": 5200,
    "processing_time_ms": 1800,
    "rtf": 0.346,
    "result_length": 42,
    "fallback_used": false,
    "error": null
}
```

### Performance Logging Pattern
```csharp
var sw = Stopwatch.StartNew();
var result = await TranscribeAsync(audio, mode, lang);
sw.Stop();

var metrics = new TranscriptionMetrics
{
    Engine = serviceType.ToString(),
    AudioDurationMs = audioDuration.TotalMilliseconds,
    ProcessingTimeMs = sw.ElapsedMilliseconds,
    Rtf = sw.ElapsedMilliseconds / audioDuration.TotalMilliseconds,
    ResultLength = result.Length,
    Language = lang.Code,
    Mode = mode.ApiName
};

_analyticsManager.RecordTranscription(metrics);
```
