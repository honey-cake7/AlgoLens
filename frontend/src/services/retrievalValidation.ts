import type { SimilarResponse } from '../types/retrieval'

function record(value: unknown): value is Record<string, unknown> { return typeof value === 'object' && value !== null && !Array.isArray(value) }
function text(value: unknown): value is string { return typeof value === 'string' && value.trim().length > 0 }
function texts(value: unknown) { return Array.isArray(value) && value.every(text) }
function method(value: unknown) { return value === 'tfidf' || value === 'semantic' }
// Plain https links only; anything else (javascript:, data:, http:) is rejected.
function httpsUrl(value: unknown) {
  if (typeof value !== 'string' || /\s/.test(value)) return false
  try { const url = new URL(value); return url.protocol === 'https:' && url.username === '' && url.password === '' } catch { return false }
}
function provenance(item: Record<string, unknown>) {
  const none = (value: unknown) => value === null || value === undefined
  return (item.source_type === 'original_practice' && item.source_url === null && none(item.attribution) && none(item.license_url)) ||
    (item.source_type === 'external_curated' && httpsUrl(item.source_url) && text(item.source_name) && text(item.attribution) && httpsUrl(item.license_url))
}

export function isSimilarResponse(value: unknown): value is SimilarResponse {
  return record(value) && typeof value.query === 'string' &&
    (value.query_source === 'raw_statement' || value.query_source === 'ai_simplification') &&
    method(value.requested_method) && method(value.retrieval_method) && text(value.catalog_revision) && texts(value.warnings) &&
    (value.reranking === undefined || value.reranking === 'none' || value.reranking === 'task_cues') &&
    (value.embedding_model === undefined || value.embedding_model === null || (text(value.embedding_model) && value.retrieval_method === 'semantic')) &&
    (value.uncovered_topics === undefined || (texts(value.uncovered_topics) && (value.uncovered_topics as unknown[]).length <= 30)) &&
    Array.isArray(value.matches) && value.matches.length <= 20 && value.matches.every(item =>
      record(item) && text(item.problem_id) && text(item.title) && text(item.short_description) &&
      ['easy', 'medium', 'hard'].includes(String(item.difficulty)) && texts(item.technique_tags) &&
      typeof item.similarity_score === 'number' && Number.isFinite(item.similarity_score) && Math.abs(item.similarity_score) <= 1 &&
      item.retrieval_method === value.retrieval_method && text(item.explanation) && provenance(item))
}
