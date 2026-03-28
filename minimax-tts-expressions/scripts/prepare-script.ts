// ============================================================================
// Minimax TTS Expression Engine
// Prepares scripts with emotion, interjections, and pacing for speech-02-hd
// ============================================================================

// --- Types -------------------------------------------------------------------

export type Emotion =
  | "happy"
  | "sad"
  | "angry"
  | "fearful"
  | "disgusted"
  | "surprised"
  | "neutral";

export type Interjection =
  | "(laughs)"
  | "(sighs)"
  | "(coughs)"
  | "(clears throat)"
  | "(gasps)"
  | "(sniffs)"
  | "(groans)"
  | "(yawns)";

export interface VoiceModify {
  pitch: number; // -100 to 100
  intensity: number; // -100 to 100
  timbre: number; // -100 to 100
}

export interface CharacterProfile {
  name: string;
  defaultEmotion: Emotion;
  interjectionStyle: {
    preferred: Interjection[]; // which interjections this character uses most
    frequency: "low" | "medium" | "high"; // how often to insert them
  };
  pacing: {
    pauseDuration: number; // seconds (0.01–99.99), inserted between sentences
    speed: number; // speech speed multiplier (0.5–2.0)
  };
  voiceModify: VoiceModify;
}

export interface PreparedScript {
  text: string; // script with (interjections) and <#pause#> markers
  emotion: Emotion; // dominant emotion for voice_setting.emotion
  voiceModify: VoiceModify; // for voice_modify API param
  speed: number; // for voice_setting.speed
}

// --- Keyword → Emotion Mapping -----------------------------------------------

const EMOTION_KEYWORDS: Record<Emotion, string[]> = {
  happy: [
    "amazing", "awesome", "love", "great", "fantastic", "incredible",
    "wonderful", "excited", "celebrate", "congrats", "beautiful", "perfect",
    "brilliant", "thrilled", "delighted", "joy", "best", "win",
  ],
  sad: [
    "unfortunately", "sorry", "miss", "lost", "sad", "tragic", "heartbreaking",
    "disappointing", "regret", "farewell", "goodbye", "painful", "struggle",
  ],
  angry: [
    "unacceptable", "furious", "outrageous", "disgusting", "terrible",
    "horrible", "worst", "hate", "frustrated", "annoyed", "ridiculous",
  ],
  fearful: [
    "scary", "terrifying", "worried", "anxious", "danger", "threat",
    "nervous", "afraid", "panic", "alarming", "risky", "urgent",
  ],
  disgusted: [
    "gross", "nasty", "revolting", "awful", "hideous", "repulsive",
    "appalling", "sickening",
  ],
  surprised: [
    "wow", "unbelievable", "shocking", "unexpected", "plot twist",
    "no way", "mind-blowing", "insane", "whoa", "wait what", "omg",
  ],
  neutral: [], // fallback — never matched by keywords
};

// --- Keyword → Interjection Mapping ------------------------------------------

interface InterjectionTrigger {
  keywords: string[];
  interjection: Interjection;
}

const INTERJECTION_TRIGGERS: InterjectionTrigger[] = [
  {
    keywords: ["haha", "lol", "funny", "hilarious", "joke", "laughing", "lmao"],
    interjection: "(laughs)",
  },
  {
    keywords: ["unfortunately", "sadly", "too bad", "shame", "sigh", "miss"],
    interjection: "(sighs)",
  },
  {
    keywords: ["wow", "no way", "shocking", "unbelievable", "omg", "whoa"],
    interjection: "(gasps)",
  },
  {
    keywords: ["anyway", "so", "moving on", "now then", "let me explain"],
    interjection: "(clears throat)",
  },
  {
    keywords: ["ugh", "painful", "struggle", "tough", "exhausting"],
    interjection: "(groans)",
  },
  {
    keywords: ["crying", "emotional", "tears", "moved", "touching"],
    interjection: "(sniffs)",
  },
];

// --- Character Profiles ------------------------------------------------------
// To add a new character: copy any entry, change the values, add to the map.
// Each field is independent — mix and match freely.

const CHARACTERS: Record<string, CharacterProfile> = {
  maya: {
    name: "Maya",
    defaultEmotion: "happy",
    interjectionStyle: { preferred: ["(laughs)", "(gasps)"], frequency: "medium" },
    pacing: { pauseDuration: 0.5, speed: 1.0 },
    voiceModify: { pitch: 10, intensity: 20, timbre: 0 },
  },
  jordan: {
    name: "Jordan",
    defaultEmotion: "neutral",
    interjectionStyle: { preferred: ["(clears throat)"], frequency: "low" },
    pacing: { pauseDuration: 0.5, speed: 1.0 },
    voiceModify: { pitch: 0, intensity: 0, timbre: 0 },
  },
  emma: {
    name: "Emma",
    defaultEmotion: "happy",
    interjectionStyle: { preferred: ["(laughs)", "(sighs)"], frequency: "medium" },
    pacing: { pauseDuration: 0.4, speed: 1.05 },
    voiceModify: { pitch: 15, intensity: 25, timbre: 10 },
  },
  tyler: {
    name: "Tyler",
    defaultEmotion: "happy",
    interjectionStyle: { preferred: ["(laughs)"], frequency: "high" },
    pacing: { pauseDuration: 0.3, speed: 1.1 },
    voiceModify: { pitch: 5, intensity: 60, timbre: 10 },
  },
  charlotte: {
    name: "Charlotte",
    defaultEmotion: "neutral",
    interjectionStyle: { preferred: ["(sighs)", "(clears throat)"], frequency: "low" },
    pacing: { pauseDuration: 0.8, speed: 0.9 },
    voiceModify: { pitch: -10, intensity: -30, timbre: -5 },
  },
  marcus: {
    name: "Marcus",
    defaultEmotion: "neutral",
    interjectionStyle: { preferred: ["(clears throat)"], frequency: "low" },
    pacing: { pauseDuration: 0.6, speed: 0.95 },
    voiceModify: { pitch: -20, intensity: 30, timbre: -15 },
  },
  sophie: {
    name: "Sophie",
    defaultEmotion: "neutral",
    interjectionStyle: { preferred: ["(sighs)", "(sniffs)"], frequency: "medium" },
    pacing: { pauseDuration: 0.6, speed: 0.95 },
    voiceModify: { pitch: 10, intensity: -10, timbre: 5 },
  },
  tom: {
    name: "Tom",
    defaultEmotion: "happy",
    interjectionStyle: { preferred: ["(laughs)", "(clears throat)"], frequency: "medium" },
    pacing: { pauseDuration: 0.4, speed: 1.05 },
    voiceModify: { pitch: -5, intensity: 20, timbre: -10 },
  },
  fatima: {
    name: "Fatima",
    defaultEmotion: "neutral",
    interjectionStyle: { preferred: ["(sighs)", "(clears throat)"], frequency: "low" },
    pacing: { pauseDuration: 0.7, speed: 0.9 },
    voiceModify: { pitch: 5, intensity: -15, timbre: 0 },
  },
  ethan: {
    name: "Ethan",
    defaultEmotion: "happy",
    interjectionStyle: { preferred: ["(laughs)", "(gasps)"], frequency: "high" },
    pacing: { pauseDuration: 0.3, speed: 1.15 },
    voiceModify: { pitch: 10, intensity: 50, timbre: 15 },
  },
  anna: {
    name: "Anna",
    defaultEmotion: "neutral",
    interjectionStyle: { preferred: ["(clears throat)", "(sighs)"], frequency: "low" },
    pacing: { pauseDuration: 0.5, speed: 1.0 },
    voiceModify: { pitch: 0, intensity: 5, timbre: 0 },
  },
  jack: {
    name: "Jack",
    defaultEmotion: "happy",
    interjectionStyle: { preferred: ["(laughs)"], frequency: "medium" },
    pacing: { pauseDuration: 0.4, speed: 1.1 },
    voiceModify: { pitch: -10, intensity: 40, timbre: -5 },
  },
  emily: {
    name: "Emily",
    defaultEmotion: "happy",
    interjectionStyle: { preferred: ["(laughs)", "(gasps)"], frequency: "high" },
    pacing: { pauseDuration: 0.2, speed: 1.2 },
    voiceModify: { pitch: 20, intensity: 45, timbre: 10 },
  },
  amir: {
    name: "Amir",
    defaultEmotion: "neutral",
    interjectionStyle: { preferred: ["(clears throat)", "(sighs)"], frequency: "low" },
    pacing: { pauseDuration: 0.6, speed: 0.95 },
    voiceModify: { pitch: -5, intensity: 10, timbre: -10 },
  },
  olivia: {
    name: "Olivia",
    defaultEmotion: "happy",
    interjectionStyle: { preferred: ["(laughs)", "(sighs)"], frequency: "medium" },
    pacing: { pauseDuration: 0.5, speed: 1.0 },
    voiceModify: { pitch: 15, intensity: 20, timbre: 10 },
  },
  james: {
    name: "James",
    defaultEmotion: "neutral",
    interjectionStyle: { preferred: ["(clears throat)"], frequency: "low" },
    pacing: { pauseDuration: 0.5, speed: 1.0 },
    voiceModify: { pitch: -15, intensity: 0, timbre: -10 },
  },
  lily: {
    name: "Lily",
    defaultEmotion: "happy",
    interjectionStyle: { preferred: ["(laughs)", "(gasps)"], frequency: "high" },
    pacing: { pauseDuration: 0.3, speed: 1.1 },
    voiceModify: { pitch: 25, intensity: 35, timbre: 15 },
  },
  connor: {
    name: "Connor",
    defaultEmotion: "neutral",
    interjectionStyle: { preferred: ["(clears throat)", "(groans)"], frequency: "low" },
    pacing: { pauseDuration: 0.4, speed: 1.05 },
    voiceModify: { pitch: -10, intensity: 15, timbre: -5 },
  },
  grace: {
    name: "Grace",
    defaultEmotion: "neutral",
    interjectionStyle: { preferred: ["(sighs)", "(clears throat)"], frequency: "low" },
    pacing: { pauseDuration: 0.7, speed: 0.9 },
    voiceModify: { pitch: 5, intensity: -20, timbre: 5 },
  },
  william: {
    name: "William",
    defaultEmotion: "neutral",
    interjectionStyle: { preferred: ["(clears throat)"], frequency: "low" },
    pacing: { pauseDuration: 0.6, speed: 0.9 },
    voiceModify: { pitch: -25, intensity: 10, timbre: -15 },
  },
};

// --- Core Engine -------------------------------------------------------------

/**
 * Detect the dominant emotion from script content.
 * Counts keyword matches per emotion. Falls back to character default.
 */
function detectEmotion(script: string, character: CharacterProfile): Emotion {
  const lower = script.toLowerCase();
  const scores: Partial<Record<Emotion, number>> = {};

  for (const [emotion, keywords] of Object.entries(EMOTION_KEYWORDS)) {
    const count = keywords.reduce(
      (sum, kw) => sum + (lower.includes(kw) ? 1 : 0),
      0,
    );
    if (count > 0) scores[emotion as Emotion] = count;
  }

  // Return highest-scoring emotion, or character default
  const entries = Object.entries(scores) as [Emotion, number][];
  if (entries.length === 0) return character.defaultEmotion;

  entries.sort((a, b) => b[1] - a[1]);
  return entries[0][0];
}

/**
 * Find content-triggered interjections based on keywords in the script.
 * Returns a map of sentence index → interjection to insert before that sentence.
 */
function findContentInterjections(
  sentences: string[],
  character: CharacterProfile,
): Map<number, Interjection> {
  const result = new Map<number, Interjection>();
  const freq = character.interjectionStyle.frequency;
  const maxInsertions = freq === "high" ? 3 : freq === "medium" ? 2 : 1;
  let insertionCount = 0;

  for (let i = 0; i < sentences.length && insertionCount < maxInsertions; i++) {
    const lower = sentences[i].toLowerCase();

    // Check content-based triggers first
    for (const trigger of INTERJECTION_TRIGGERS) {
      if (trigger.keywords.some((kw) => lower.includes(kw))) {
        // Only use if character "likes" this interjection, or it's a strong match
        const isPreferred = character.interjectionStyle.preferred.includes(
          trigger.interjection,
        );
        if (isPreferred || insertionCount === 0) {
          result.set(i, trigger.interjection);
          insertionCount++;
          break; // one interjection per sentence
        }
      }
    }
  }

  return result;
}

/**
 * Split script into sentences. Handles ., !, ? and preserves content.
 */
function splitSentences(script: string): string[] {
  return script
    .split(/(?<=[.!?])\s+/)
    .map((s) => s.trim())
    .filter((s) => s.length > 0);
}

/**
 * Build the tagged script with interjections and pause markers.
 */
function buildTaggedScript(
  sentences: string[],
  interjections: Map<number, Interjection>,
  pauseDuration: number,
): string {
  const pause = `<#${pauseDuration.toFixed(1)}#>`;
  const parts: string[] = [];

  for (let i = 0; i < sentences.length; i++) {
    // Insert interjection before sentence if one was triggered
    const interjection = interjections.get(i);
    if (interjection) {
      parts.push(`${interjection} ${sentences[i]}`);
    } else {
      parts.push(sentences[i]);
    }

    // Add pause between sentences (not after the last one)
    if (i < sentences.length - 1) {
      parts.push(pause);
    }
  }

  return parts.join(" ");
}

// --- Public API --------------------------------------------------------------

/**
 * Prepare a raw script for Minimax TTS.
 *
 * @param rawScript - The plain text script (no tags)
 * @param characterName - Character name (case-insensitive, must exist in profiles)
 * @param emotionOverride - Optional: force a specific emotion instead of auto-detecting
 * @returns PreparedScript ready for the fal.ai API call
 */
export function prepareScript(
  rawScript: string,
  characterName: string,
  emotionOverride?: Emotion,
): PreparedScript {
  const key = characterName.toLowerCase();
  const character = CHARACTERS[key];

  if (!character) {
    throw new Error(
      `Unknown character "${characterName}". Available: ${Object.keys(CHARACTERS).join(", ")}`,
    );
  }

  const sentences = splitSentences(rawScript);
  const emotion = emotionOverride ?? detectEmotion(rawScript, character);
  const interjections = findContentInterjections(sentences, character);
  const text = buildTaggedScript(
    sentences,
    interjections,
    character.pacing.pauseDuration,
  );

  return {
    text,
    emotion,
    voiceModify: { ...character.voiceModify },
    speed: character.pacing.speed,
  };
}

/**
 * Get a character profile by name. Useful for the conversation agent to
 * inspect defaults before calling prepareScript.
 */
export function getCharacter(name: string): CharacterProfile | undefined {
  return CHARACTERS[name.toLowerCase()];
}

/**
 * List all available character names.
 */
export function listCharacters(): string[] {
  return Object.values(CHARACTERS).map((c) => c.name);
}

/**
 * Register a new character at runtime.
 * Use this from the conversation agent to add characters on the fly.
 */
export function registerCharacter(profile: CharacterProfile): void {
  CHARACTERS[profile.name.toLowerCase()] = profile;
}

// --- Integration Example -----------------------------------------------------
// This is how the conversation agent backend calls it:
//
// import { prepareScript } from "./prepare-script";
//
// const { text, emotion, voiceModify, speed } = prepareScript(
//   "Check out this amazing new feature! It's going to change everything.",
//   "Tyler",
// );
//
// const result = await fal.subscribe("fal-ai/minimax/speech-02-hd", {
//   input: {
//     text,
//     voice_setting: {
//       voice_id: characterVoiceId,
//       speed,
//       emotion,
//     },
//     voice_modify: voiceModify,
//     audio_setting: {
//       sample_rate: "44100",
//       bitrate: "128000",
//       format: "mp3",
//     },
//     language_boost: "English",
//     output_format: "url",
//   },
// });
