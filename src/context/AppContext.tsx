import { createContext, useContext, useEffect, useMemo, useState, type ReactNode } from 'react'
import type { Language, Status } from '../types'
import { schemes } from '../data/schemes'

interface Preferences {
  language: Language
  largerText: boolean
  reducedMotion: boolean
  textFallback: boolean
  voiceEnabled: boolean
}

interface AppState {
  tracked: string[]
  documentStatus: Record<string, Status>
  completedSteps: Record<string, number[]>
  preferences: Preferences
  assistantOpen: boolean
  assistantContext: string
  trackScheme: (id: string) => void
  removeScheme: (id: string) => void
  setDocumentStatus: (id: string, status: Status) => void
  toggleStep: (id: string, step: number) => void
  updatePreferences: (updates: Partial<Preferences>) => void
  openAssistant: (context?: string) => void
  closeAssistant: () => void
}

const defaults: Preferences = { language: 'en', largerText: false, reducedMotion: false, textFallback: true, voiceEnabled: true }
const AppContext = createContext<AppState | null>(null)

function readSaved() {
  try {
    return JSON.parse(localStorage.getItem('formsaathi-state') || '{}')
  } catch {
    return {}
  }
}

export function AppProvider({ children }: { children: ReactNode }) {
  const saved = readSaved()
  const [tracked, setTracked] = useState<string[]>(saved.tracked || ['post-matric-scholarship'])
  const [documentStatus, setStatuses] = useState<Record<string, Status>>(saved.documentStatus || { aadhaar: 'ready', income: 'missing', student: 'ready', bank: 'verify', caste: 'verify' })
  const [completedSteps, setCompletedSteps] = useState<Record<string, number[]>>(saved.completedSteps || { 'post-matric-scholarship': [0] })
  const [preferences, setPreferences] = useState<Preferences>({ ...defaults, ...saved.preferences })
  const [assistantOpen, setAssistantOpen] = useState(false)
  const [assistantContext, setAssistantContext] = useState('Tell me what support you need.')

  useEffect(() => {
    localStorage.setItem('formsaathi-state', JSON.stringify({ tracked, documentStatus, completedSteps, preferences }))
    document.documentElement.classList.toggle('large-text', preferences.largerText)
    document.documentElement.classList.toggle('reduce-motion', preferences.reducedMotion)
  }, [tracked, documentStatus, completedSteps, preferences])

  const value = useMemo<AppState>(() => ({
    tracked, documentStatus, completedSteps, preferences, assistantOpen, assistantContext,
    trackScheme: (id) => setTracked((items) => items.includes(id) ? items : [...items, id]),
    removeScheme: (id) => setTracked((items) => items.filter((item) => item !== id)),
    setDocumentStatus: (id, status) => setStatuses((items) => ({ ...items, [id]: status })),
    toggleStep: (id, step) => setCompletedSteps((items) => {
      const current = items[id] || []
      return { ...items, [id]: current.includes(step) ? current.filter((n) => n !== step) : [...current, step] }
    }),
    updatePreferences: (updates) => setPreferences((current) => ({ ...current, ...updates })),
    openAssistant: (context = 'Tell me what support you need.') => { setAssistantContext(context); setAssistantOpen(true) },
    closeAssistant: () => setAssistantOpen(false),
  }), [tracked, documentStatus, completedSteps, preferences, assistantOpen, assistantContext])

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>
}

export function useApp() {
  const context = useContext(AppContext)
  if (!context) throw new Error('useApp must be used inside AppProvider')
  return context
}

export function useMetrics() {
  const { tracked, documentStatus, completedSteps } = useApp()
  const trackedSchemes = schemes.filter((s) => tracked.includes(s.id))
  const documentIds = [...new Set(trackedSchemes.flatMap((s) => s.documents.map((d) => d.id)))]
  const ready = documentIds.filter((id) => documentStatus[id] === 'ready').length
  const missing = documentIds.filter((id) => documentStatus[id] !== 'ready').length
  const totalSteps = trackedSchemes.reduce((sum, s) => sum + s.steps.length, 0)
  const doneSteps = trackedSchemes.reduce((sum, s) => sum + (completedSteps[s.id]?.length || 0), 0)
  const progress = totalSteps ? Math.round((doneSteps / totalSteps) * 100) : 0
  return { trackedSchemes, documentIds, ready, missing, totalSteps, doneSteps, progress }
}
