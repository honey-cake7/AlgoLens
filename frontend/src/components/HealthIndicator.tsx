import { useEffect, useState } from 'react'
import { getHealth } from '../services/api'

export type BackendStatus = 'checking' | 'waking' | 'online' | 'offline'

export interface BackendHealth {
  status: BackendStatus
  /** null until the server answers; false on servers without the fine-tuned model. */
  finetunedAvailable: boolean | null
  recheck: () => void
}

// Free hosting puts an idle API to sleep, and waking it takes about a minute.
// The first check therefore waits up to 90 s, and after a few seconds says why
// it is slow. It also starts the wake-up before the visitor submits anything.
const WAKE_NOTICE_MS = 4_000
const HEALTH_TIMEOUT_MS = 90_000

export function useBackendHealth(): BackendHealth {
  const [status, setStatus] = useState<BackendStatus>('checking')
  const [finetunedAvailable, setFinetunedAvailable] = useState<boolean | null>(null)
  const [attempt, setAttempt] = useState(0)

  useEffect(() => {
    const controller = new AbortController()
    let active = true
    const timeout = window.setTimeout(() => controller.abort(), HEALTH_TIMEOUT_MS)
    const slow = window.setTimeout(() => { if (active) setStatus('waking') }, WAKE_NOTICE_MS)
    setStatus('checking')
    getHealth(controller.signal)
      .then(health => {
        if (!active) return
        setStatus('online')
        setFinetunedAvailable(health.finetuned_available ?? false)
      })
      .catch(() => { if (active) setStatus('offline') })
      .finally(() => { window.clearTimeout(timeout); window.clearTimeout(slow) })
    return () => {
      active = false
      window.clearTimeout(timeout)
      window.clearTimeout(slow)
      controller.abort()
    }
  }, [attempt])

  return { status, finetunedAvailable, recheck: () => setAttempt(value => value + 1) }
}

const labels: Record<BackendStatus, string> = {
  checking: 'Checking backend…',
  waking: 'Waking the server…',
  online: 'Backend connected',
  offline: 'Backend unavailable',
}

export default function HealthIndicator({ health }: { health: BackendHealth }) {
  const { status, recheck } = health
  return (
    <div className="flex flex-wrap items-center gap-3 font-mono text-[0.7rem] text-ink-3">
      <span role="status" className="flex items-center gap-2">
        <span aria-hidden="true" className={`h-2 w-2 rounded-full ${status === 'online' ? 'bg-ok' : status === 'offline' ? 'bg-warn' : 'bg-ink-3 animate-pulse'}`} />
        {labels[status]}
      </span>
      <button className="underline underline-offset-4 hover:text-ink disabled:opacity-50" disabled={status === 'checking' || status === 'waking'} onClick={recheck}>Recheck</button>
    </div>
  )
}
