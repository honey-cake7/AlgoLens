export interface SimilarMatch {
  problem_id: string
  title: string
  short_description: string
  difficulty: 'easy' | 'medium' | 'hard'
  technique_tags: string[]
  similarity_score: number
  retrieval_method: 'tfidf' | 'semantic'
  explanation: string
  source_type: 'original_practice' | 'external_curated'
  /** Only external curated records with checked provenance carry a link. */
  source_url: string | null
  source_name?: string | null
  /** Credit line (title, author, source, license) and license deed; external records only. */
  attribution?: string | null
  license_url?: string | null
}

/** Ranking chosen in the browser: word match (TF-IDF) or the Stage 7 fine-tuned model. */
export type MatchingChoice = 'tfidf' | 'finetuned'

export interface SimilarResponse {
  query: string
  query_source: 'raw_statement' | 'ai_simplification'
  requested_method: 'tfidf' | 'semantic'
  retrieval_method: 'tfidf' | 'semantic'
  catalog_revision: string
  /** Absent from pre-Stage-5 servers; treated as 'none'. */
  reranking?: 'none' | 'task_cues'
  /** Local embedding model that ranked the matches; null for TF-IDF, absent from older servers. */
  embedding_model?: string | null
  /** Query topics that no catalog record covers; absent from older servers. */
  uncovered_topics?: string[]
  matches: SimilarMatch[]
  warnings: string[]
}
