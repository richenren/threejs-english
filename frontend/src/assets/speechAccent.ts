/** Global English accent preference for browser TTS (US / UK). */

export type SpeechAccent = 'us' | 'uk';

const KEY = 'kids.speech.accent';

export function englishLang(accent: SpeechAccent): string {
  return accent === 'uk' ? 'en-GB' : 'en-US';
}

export function loadSpeechAccent(): SpeechAccent {
  try {
    const raw = localStorage.getItem(KEY);
    return raw === 'uk' ? 'uk' : 'us';
  } catch {
    return 'us';
  }
}

export function saveSpeechAccent(accent: SpeechAccent): void {
  try {
    localStorage.setItem(KEY, accent);
  } catch {
    /* ignore quota / private mode */
  }
}

function pickVoice(lang: string): SpeechSynthesisVoice | undefined {
  if (!('speechSynthesis' in window)) return undefined;
  const voices = window.speechSynthesis.getVoices();
  if (!voices.length) return undefined;
  const lower = lang.toLowerCase();
  const exact = voices.find((v) => v.lang.toLowerCase() === lower);
  if (exact) return exact;
  const prefix = lower.slice(0, 2);
  return (
    voices.find((v) => v.lang.toLowerCase().startsWith(prefix) && v.lang.toLowerCase().includes(lower.includes('gb') || lower.includes('uk') ? 'gb' : 'us')) ||
    voices.find((v) => v.lang.toLowerCase().startsWith(prefix))
  );
}

/** Ensure voices are loaded (Chrome loads them async). */
export function warmSpeechVoices(): void {
  if (!('speechSynthesis' in window)) return;
  window.speechSynthesis.getVoices();
  window.speechSynthesis.onvoiceschanged = () => {
    window.speechSynthesis.getVoices();
  };
}

export function speakText(
  text: string,
  options: { lang: string; enabled?: boolean; rate?: number; pitch?: number } = { lang: 'en-US' },
): void {
  if (options.enabled === false || !text || !('speechSynthesis' in window)) return;
  window.speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(text);
  u.lang = options.lang;
  u.rate = options.rate ?? (options.lang.startsWith('zh') ? 0.9 : 0.8);
  u.pitch = options.pitch ?? 1.04;
  const voice = pickVoice(options.lang);
  if (voice) u.voice = voice;
  window.speechSynthesis.speak(u);
}

export function speakEnglish(
  text: string,
  accent: SpeechAccent = loadSpeechAccent(),
  enabled = true,
): void {
  speakText(text, { lang: englishLang(accent), enabled, rate: 0.8, pitch: 1.04 });
}

export function speakChinese(text: string, enabled = true): void {
  speakText(text, { lang: 'zh-CN', enabled, rate: 0.9, pitch: 1.04 });
}
