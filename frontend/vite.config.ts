import { defineConfig, loadEnv, type Plugin } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'

// Hosted build (decision 030): the page and the API live on different
// addresses, so the page's security policy must name the API's origin. Static
// hosts cannot add a per-deployment header, so the policy is written into
// index.html at build time from VITE_API_BASE_URL. Empty means same-origin.
export function apiOrigin(value: string | undefined): string | null {
  const text = (value ?? '').trim()
  if (!text) return null
  let url: URL
  try { url = new URL(text) } catch { throw new Error(`VITE_API_BASE_URL is not a valid URL: ${text}`) }
  const local = url.hostname === 'localhost' || url.hostname === '127.0.0.1'
  if (url.protocol !== 'https:' && !(local && url.protocol === 'http:')) {
    throw new Error('VITE_API_BASE_URL must use https:// (http:// is allowed only for localhost)')
  }
  if (url.username || url.password || url.search || url.hash) throw new Error('VITE_API_BASE_URL must be a plain address')
  return url.origin
}

export function pagePolicy(origin: string | null): string {
  return [
    "default-src 'self'", "script-src 'self'",
    // Components use inline style attributes; Vite inlines small fonts as data: URLs.
    "style-src 'self' 'unsafe-inline'", "img-src 'self' data:", "font-src 'self' data:",
    `connect-src 'self'${origin ? ` ${origin}` : ''}`,
    "object-src 'none'", "base-uri 'none'", "form-action 'self'",
  ].join('; ')
}

function pagePolicyPlugin(): Plugin {
  let policy = ''
  return {
    name: 'algolens-page-policy',
    apply: 'build',
    configResolved(config) {
      // loadEnv also reads VITE_* from the process environment (how Vercel passes settings).
      const env = loadEnv(config.mode, typeof config.envDir === 'string' ? config.envDir : config.root, 'VITE_')
      policy = pagePolicy(apiOrigin(env.VITE_API_BASE_URL))
    },
    transformIndexHtml() {
      return [{ tag: 'meta', attrs: { 'http-equiv': 'Content-Security-Policy', content: policy }, injectTo: 'head-prepend' }]
    },
  }
}

// The browser calls /api on the same address it loaded the page from, and Vite
// forwards those calls to the local backend. So a phone on the same Wi-Fi only
// needs the frontend port: the backend stays private on 127.0.0.1 and no
// cross-origin (CORS) setup is involved. ALGOLENS_API_TARGET is a server-side
// Node setting (not VITE_*), so it is never put into the browser bundle.
// Read through globalThis so this file type-checks without adding @types/node.
const env = (globalThis as { process?: { env: Record<string, string | undefined> } }).process?.env ?? {}
const apiTarget = env.ALGOLENS_API_TARGET || 'http://127.0.0.1:8000'
const proxy = { '/api': { target: apiTarget, changeOrigin: true } }

export default defineConfig({
  plugins: [react(), tailwindcss(), pagePolicyPlugin()],
  server: { proxy },
  preview: { proxy },
})
