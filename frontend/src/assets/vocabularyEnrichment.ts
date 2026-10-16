export interface VocabExample {
  en: string;
  cn: string;
  /** Short Chinese sense label for this example (optional for older data). */
  sense?: string;
}

export interface VocabEnrichment {
  text: string;
  meaningCn: string;
  phoneticUs: string;
  phoneticUk: string;
  examples: VocabExample[];
}

type EnrichmentFile = {
  words?: Record<string, VocabEnrichment>;
};

let cache: Record<string, VocabEnrichment> | null = null;
let loading: Promise<Record<string, VocabEnrichment>> | null = null;

export async function loadVocabularyEnrichment(): Promise<Record<string, VocabEnrichment>> {
  if (cache) return cache;
  if (loading) return loading;
  loading = fetch('/data/vocabulary-enrichment.json')
    .then(async (res) => {
      if (!res.ok) throw new Error('enrichment fetch failed: ' + res.status);
      const data = (await res.json()) as EnrichmentFile;
      cache = data.words ?? {};
      return cache;
    })
    .catch(() => {
      cache = {};
      return cache;
    })
    .finally(() => {
      loading = null;
    });
  return loading;
}

export function enrichmentFor(
  map: Record<string, VocabEnrichment>,
  word: string | undefined,
): VocabEnrichment | undefined {
  if (!word) return undefined;
  return map[word.toLowerCase()];
}
