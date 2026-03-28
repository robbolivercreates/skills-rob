# Whisper Optimization Guide

## Table of Contents
1. [Model Selection](#model-selection)
2. [Windows: Whisper.net Optimization](#windows-whispernet)
3. [macOS: WhisperKit Optimization](#macos-whisperkit)
4. [Audio Pipeline Optimization](#audio-pipeline)
5. [VAD (Voice Activity Detection)](#vad)
6. [Processor/Session Caching](#caching)
7. [GPU Acceleration](#gpu-acceleration)
8. [Quantization](#quantization)
9. [Streaming Transcription](#streaming)
10. [Benchmarking](#benchmarking)

---

## Model Selection <a id="model-selection"></a>

| Model | Size | Speed (RTF) | WER (EN) | Best For |
|-------|------|-------------|----------|----------|
| tiny | 39MB | 0.03x | ~8% | Ultra-fast, low accuracy |
| base | 74MB | 0.05x | ~5.5% | **Current Windows default** |
| small | 244MB | 0.12x | ~4% | **Current macOS default** |
| medium | 769MB | 0.25x | ~3.5% | Best balance (recommended upgrade for Windows) |
| large-v3 | 1.5GB | 0.5x | ~2.5% | Maximum accuracy |
| large-v3-turbo | 809MB | 0.15x | ~2.7% | **Best for production** (accuracy of large, speed of small) |

### Recommendation
- **Windows**: Upgrade from `ggml-base` to `ggml-medium` or `ggml-large-v3-turbo`
- **macOS**: Consider `large-v3-turbo` if user hardware supports it (Apple Silicon M1+)
- Offer model selection in settings: tiny/base (low-end), small/medium (mid), large-v3-turbo (high-end)

---

## Windows: Whisper.net Optimization <a id="windows-whispernet"></a>

### Current Issues
1. **Processor recreated per transcription** — expensive initialization
2. **No GPU runtime** — CPU only
3. **No beam search config** — using defaults
4. **No VAD** — processes silence

### Processor Caching (Critical Fix)
```csharp
// BEFORE: Recreates processor every time
public async Task<string> TranscribeAsync(...)
{
    _processor = _factory!.CreateBuilder()
        .WithLanguage(outputLanguage.Code)
        .Build();
    // ...
}

// AFTER: Cache per language
private readonly ConcurrentDictionary<string, WhisperProcessor> _processorCache = new();

public async Task<string> TranscribeAsync(...)
{
    var processor = _processorCache.GetOrAdd(outputLanguage.Code, lang =>
        _factory!.CreateBuilder()
            .WithLanguage(lang)
            .Build()
    );
    // ...
}
```

### Builder Configuration
```csharp
_factory.CreateBuilder()
    .WithLanguage(lang)
    .WithBeamSize(5)                    // Better accuracy (default: 1 = greedy)
    .WithBestOf(5)                      // Sample from 5 candidates
    .WithTemperature(0.0f)              // Deterministic decoding
    .WithNoSpeechThreshold(0.6f)        // Skip silent segments
    .WithSuppressBlank(true)            // Suppress blank tokens
    .WithThreads(Environment.ProcessorCount) // Use all CPU cores
    .Build();
```

### GPU Runtime (CUDA)
```xml
<!-- VoxAiGo.App.csproj — add CUDA runtime -->
<PackageReference Include="Whisper.net.Runtime.Cuda" Version="1.5.0" />

<!-- Or for CoreML on Windows ARM: -->
<PackageReference Include="Whisper.net.Runtime.CoreML" Version="1.5.0" />
```

```csharp
// Auto-detect GPU availability
private WhisperFactory CreateFactory(string modelPath)
{
    try
    {
        // Try CUDA first
        return WhisperFactory.FromPath(modelPath, new WhisperFactoryOptions
        {
            UseGpu = true
        });
    }
    catch
    {
        // Fallback to CPU
        return WhisperFactory.FromPath(modelPath);
    }
}
```

### Resampler Caching
```csharp
// BEFORE: Creates new resampler each call
private float[] ResampleTo16kHz(byte[] audioData) { ... }

// AFTER: Cache the target format, reuse reader pattern
private static readonly WaveFormat TargetFormat =
    WaveFormat.CreateIeeeFloatWaveFormat(16000, 1);
```

---

## macOS: WhisperKit Optimization <a id="macos-whisperkit"></a>

### Current Issues
1. Writes temp file for every transcription (disk I/O)
2. No beam search configuration
3. No Apple Neural Engine (ANE) optimization
4. Single model size (small)

### Optimized Decoding Options
```swift
let options = DecodingOptions(
    task: .transcribe,
    language: language,
    temperature: 0.0,               // Deterministic
    temperatureFallbackCount: 3,     // Retry with higher temp if failed
    bestOf: 5,                       // Sample 5 candidates
    usePrefillPrompt: true,          // Use previous context
    suppressBlank: true,             // Skip blanks
    withoutTimestamps: true,         // Skip timestamps (faster)
    clipTimestamps: [],
    noSpeechThreshold: 0.6           // Skip silence
)
```

### CoreML / ANE Acceleration (WhisperKit 0.9+)
```swift
// WhisperKit automatically uses CoreML on Apple Silicon
// Ensure compute units are set optimally
let config = WhisperKitConfig(
    model: "openai_whisper-large-v3-turbo",
    computeOptions: ModelComputeOptions(
        audioEncoderCompute: .cpuAndNeuralEngine,  // ANE for encoder
        textDecoderCompute: .cpuAndGPU              // GPU for decoder
    )
)
```

### Avoid Temp File I/O
```swift
// BEFORE: Writes to temp file
let tempURL = FileManager.default.temporaryDirectory.appendingPathComponent(...)
try audioData.write(to: tempURL)
let results = try await kit.transcribe(audioPath: tempURL.path, ...)

// AFTER: Use in-memory audio buffer if WhisperKit supports it
// WhisperKit 0.9+ supports direct Float array input
let audioSamples = AudioProcessor.convertToFloat(audioData)
let results = try await kit.transcribe(audioArray: audioSamples, decodeOptions: options)
```

---

## Audio Pipeline Optimization <a id="audio-pipeline"></a>

### Windows: Reduce Resampling Overhead
```csharp
// Record directly in Whisper-compatible format when possible
var captureFormat = new WaveFormat(16000, 16, 1);

// If WASAPI doesn't support 16kHz, record at native and resample once
// Cache the resampled buffer instead of re-reading from disk
```

### macOS: Optimize Recording Format
```swift
// Consider recording at 16kHz directly (Whisper's native rate)
let settings: [String: Any] = [
    AVFormatIDKey: Int(kAudioFormatLinearPCM),  // PCM instead of AAC
    AVSampleRateKey: 16000.0,                   // Whisper native rate
    AVNumberOfChannelsKey: 1,
    AVLinearPCMBitDepthKey: 16,
    AVLinearPCMIsFloatKey: false
]
// Eliminates AAC decode + resample step entirely
```

### Audio Normalization
```
Apply before Whisper processing:
1. Trim silence from start/end (energy-based)
2. Normalize amplitude to [-1.0, 1.0]
3. Apply high-pass filter at 80Hz (remove low-frequency noise)
4. Apply noise gate (suppress below -40dB)
```

---

## VAD (Voice Activity Detection) <a id="vad"></a>

### Why VAD Matters
- Whisper processes silence as hallucinations ("Thank you", "Thanks for watching")
- VAD trims silence before Whisper, reducing both latency and errors

### Silero VAD (Recommended — Cross-Platform)
```
- Model: silero_vad.onnx (~2MB)
- Latency: <10ms per 30ms frame
- Accuracy: 99%+ on speech/non-speech
- Works on: Windows (.NET via ONNX), macOS (via CoreML or ONNX)
```

### Windows Implementation Pattern
```csharp
// 1. Add ONNX Runtime
// <PackageReference Include="Microsoft.ML.OnnxRuntime" Version="1.17.0" />

// 2. Run VAD before Whisper
public float[] TrimSilence(float[] audio, int sampleRate = 16000)
{
    // Process in 30ms frames
    int frameSize = sampleRate * 30 / 1000; // 480 samples at 16kHz
    var speechFrames = new List<float[]>();

    for (int i = 0; i < audio.Length; i += frameSize)
    {
        var frame = audio.Skip(i).Take(frameSize).ToArray();
        float probability = RunVadModel(frame);
        if (probability > 0.5f)
            speechFrames.Add(frame);
    }

    return speechFrames.SelectMany(f => f).ToArray();
}
```

### macOS Implementation Pattern
```swift
// WhisperKit includes built-in VAD via EnergyVAD
// Enable it in transcription options
let options = DecodingOptions(
    // ...existing options...
)
// WhisperKit's AudioProcessor has built-in energy-based VAD
```

---

## Processor/Session Caching <a id="caching"></a>

### Windows: Language-Based Cache
```csharp
private readonly ConcurrentDictionary<string, WhisperProcessor> _cache = new();

public WhisperProcessor GetOrCreateProcessor(string languageCode)
{
    return _cache.GetOrAdd(languageCode, code =>
    {
        return _factory!.CreateBuilder()
            .WithLanguage(code)
            .WithBeamSize(5)
            .WithThreads(Environment.ProcessorCount)
            .Build();
    });
}

// Dispose all on shutdown
public void Dispose()
{
    foreach (var processor in _cache.Values)
        processor.Dispose();
    _cache.Clear();
}
```

### macOS: WhisperKit Singleton (Already Correct)
WhisperKit loads once and reuses. Language is passed per-call via `DecodingOptions`.

---

## GPU Acceleration <a id="gpu-acceleration"></a>

### Windows GPU Options
| Runtime | GPU | NuGet Package |
|---------|-----|---------------|
| CUDA | NVIDIA | `Whisper.net.Runtime.Cuda` |
| Vulkan | AMD/Intel/NVIDIA | `Whisper.net.Runtime.Vulkan` |
| OpenVINO | Intel | `Whisper.net.Runtime.OpenVino` |
| DirectML | Any DirectX 12 | Via ONNX Runtime |

### Recommended Strategy
```csharp
// Runtime selection priority
1. Check for NVIDIA GPU → Use CUDA runtime
2. Check for any DirectX 12 GPU → Use Vulkan runtime
3. Fallback → CPU with max threads
```

### macOS GPU (Automatic)
WhisperKit on Apple Silicon automatically uses:
- **Neural Engine (ANE)** for encoder (fastest)
- **GPU** for decoder
- **CPU** fallback for unsupported operations

---

## Quantization <a id="quantization"></a>

### Available Quantized Models (GGML)
| Quantization | Size Reduction | Speed Impact | Quality Impact |
|-------------|----------------|--------------|----------------|
| f16 | Baseline | Baseline | None |
| q8_0 | ~50% | ~10% faster | Negligible |
| q5_1 | ~65% | ~20% faster | Minor |
| q5_0 | ~65% | ~25% faster | Minor |
| q4_1 | ~75% | ~30% faster | Moderate |
| q4_0 | ~75% | ~35% faster | Moderate |

### Recommendation
- **Windows**: Use `ggml-medium-q5_0.bin` (best speed/quality for production)
- **macOS**: WhisperKit handles CoreML optimization internally

---

## Streaming Transcription <a id="streaming"></a>

### Concept: Process Audio in Chunks
Instead of waiting for full recording, process in 5-second windows with overlap:

```
Recording: [====5s====][====5s====][====5s====]
Processing:     [==transcribe==]
                     [==transcribe==]
                          [==transcribe==]
Result:    [partial1] [partial2] [partial3] → merge
```

### Windows Pattern
```csharp
// Stream audio chunks to Whisper during recording
private async IAsyncEnumerable<string> StreamTranscribe(IAsyncEnumerable<float[]> audioChunks)
{
    var buffer = new List<float>();
    int chunkSize = 16000 * 5; // 5 seconds at 16kHz

    await foreach (var chunk in audioChunks)
    {
        buffer.AddRange(chunk);
        if (buffer.Count >= chunkSize)
        {
            var samples = buffer.ToArray();
            buffer.Clear();

            await foreach (var segment in processor.ProcessAsync(samples))
                yield return segment.Text;
        }
    }
}
```

---

## Benchmarking <a id="benchmarking"></a>

### Key Metrics to Track
```
1. Model Load Time (cold start)
2. First Token Latency (time to first text)
3. Real-Time Factor (RTF) = processing_time / audio_duration
4. Word Error Rate (WER) — accuracy
5. Memory Usage (peak RSS)
6. GPU Utilization (if applicable)
```

### Target Performance
| Metric | Current (est.) | Target | Method |
|--------|---------------|--------|--------|
| Model load | ~2-3s | <500ms | Preload on app launch |
| RTF (base) | ~0.05x | ~0.03x | GPU + caching |
| RTF (medium) | ~0.25x | ~0.08x | GPU + quantization |
| Latency | ~1-3s | <500ms | VAD + streaming |
| Memory | ~200MB | ~300MB | Accept for better model |
| WER (PT) | ~8% | ~4% | Upgrade to medium/large-v3-turbo |
