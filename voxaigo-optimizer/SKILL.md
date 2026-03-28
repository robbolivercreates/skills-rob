---
name: voxaigo-optimizer
description: >
  Optimize VoxAiGo transcription software performance, reliability, and stack
  quality across Windows (.NET/Whisper.net) and macOS (Swift/WhisperKit) platforms.
  Use when asked to optimize Whisper, improve latency, fix transcription quality,
  reduce hallucinations, add GPU acceleration, implement VAD, review the VoxAiGo
  stack, analyze performance bottlenecks, improve audio pipeline, add error
  handling/fallbacks, compare with competitors (SuperWhisper, WhisperFlow), or
  upgrade model selection. Triggers on "optimize whisper", "improve latency",
  "fix transcription", "reduce hallucinations", "GPU acceleration", "VAD",
  "VoxAiGo performance", "stack optimization", "audio pipeline", "model upgrade",
  "reliability", "competitive analysis".
---

# VoxAiGo Optimizer

Optimize VoxAiGo's Whisper-based transcription stack for maximum performance and reliability on Windows (.NET 8/Whisper.net 1.5) and macOS (Swift/WhisperKit 0.9).

## Optimization Decision Tree

```
User Request
    │
    ├─ "optimize latency / speed"
    │   → Read references/whisper-optimization.md
    │   → Focus: GPU acceleration, processor caching, VAD, model quantization
    │
    ├─ "fix transcription quality / accuracy"
    │   → Read references/reliability.md (#hallucination, #language-detection)
    │   → Read references/whisper-optimization.md (#model-selection)
    │   → Focus: Model upgrade, temperature fallback, initial prompts
    │
    ├─ "improve reliability / error handling"
    │   → Read references/reliability.md
    │   → Focus: Fallback chain, retry logic, audio validation
    │
    ├─ "review stack / architecture"
    │   → Read references/architecture.md
    │   → Read references/competitive-analysis.md
    │   → Focus: Full audit against competitors
    │
    ├─ "audio quality / pipeline"
    │   → Read references/whisper-optimization.md (#audio-pipeline)
    │   → Read references/reliability.md (#audio-hardening)
    │   → Focus: Noise reduction, resampling, format optimization
    │
    └─ General optimization request
        → Read all references
        → Produce prioritized optimization plan
```

## Quick Wins (Implement First)

### 1. Cache Whisper Processors (Windows) — ~40% Faster
Currently WhisperService recreates the processor per transcription. Cache by language code using `ConcurrentDictionary<string, WhisperProcessor>`. See `references/whisper-optimization.md#caching`.

### 2. Add VAD Before Whisper — Fewer Hallucinations + Faster
Trim silence before sending to Whisper. Silero VAD (~2MB ONNX model) processes 30ms frames in <10ms. Prevents "Thank you" / "Obrigado" hallucinations. See `references/whisper-optimization.md#vad`.

### 3. Upgrade Model — Better Accuracy
- Windows: `ggml-base` (74MB, ~5.5% WER) → `ggml-medium-q5_0` (~160MB, ~3.5% WER)
- macOS: `whisper-small` → `whisper-large-v3-turbo` (on M1+ hardware)
See `references/whisper-optimization.md#model-selection`.

### 4. Enable GPU (Windows) — 3-5x Faster Inference
Add `Whisper.net.Runtime.Cuda` for NVIDIA or `Whisper.net.Runtime.Vulkan` for AMD/Intel. See `references/whisper-optimization.md#gpu-acceleration`.

### 5. Hallucination Filter — Cleaner Output
Post-process Whisper output to filter known hallucination strings before returning. See `references/reliability.md#hallucination`.

## Platform-Specific Guidance

### Windows (.NET 8 / Whisper.net 1.5)
Key files to modify for optimization:
- `WhisperService.cs` — Processor caching, builder config, GPU
- `AudioRecorder.cs` — Resampling optimization, format
- `MainViewModel.cs` — Fallback chain, timeout config

### macOS (Swift / WhisperKit 0.9)
Key files to modify for optimization:
- `WhisperEngine.swift` — DecodingOptions, compute units, model upgrade
- `AudioRecorder.swift` — Recording format (consider 16kHz PCM direct)
- `VoxAiGoViewModel.swift` — Fallback chain, retry logic

## References

| File | When to Read |
|------|-------------|
| [architecture.md](references/architecture.md) | Full stack review, file locations, current config |
| [whisper-optimization.md](references/whisper-optimization.md) | Speed, latency, GPU, models, VAD, caching |
| [reliability.md](references/reliability.md) | Error handling, fallbacks, hallucinations, network |
| [competitive-analysis.md](references/competitive-analysis.md) | Competitor comparison, industry best practices |
