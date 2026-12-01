import { useEffect, useRef, useState } from 'react'
import { Mic, MicOff, RotateCcw, Send, Sparkles, Square, Trash2, Volume2, X } from 'lucide-react'
import { useApp } from '../context/AppContext'
import { useVoice } from '../hooks/useVoice'
import { getAssistantResponse } from '../services/mockAssistant'
import { Button } from './ui'

interface Message { role: 'assistant' | 'user'; text: string }

export function VoiceAssistant({ embedded = false }: { embedded?: boolean }) {
  const { assistantOpen, closeAssistant, assistantContext, preferences, updatePreferences } = useApp()
  const initial = embedded ? 'Tell me what support you need. You can speak or type below.' : assistantContext
  const [messages, setMessages] = useState<Message[]>([{ role: 'assistant', text: initial }])
  const [input, setInput] = useState('')
  const [processing, setProcessing] = useState(false)
  const lastResponse = useRef(initial)
  const lang = preferences.language === 'te' ? 'te-IN' : 'en-IN'
  const { supported, listening, speaking, start, stopListening, speak, stopSpeaking } = useVoice(lang, (text) => submit(text))

  useEffect(() => {
    if (!embedded && assistantOpen) {
      setMessages((current) => current.length === 1 ? [{ role: 'assistant', text: assistantContext }] : current)
      lastResponse.current = assistantContext
    }
  }, [assistantOpen, assistantContext, embedded])

  function submit(value = input) {
    const clean = value.trim()
    if (!clean) return
    setMessages((items) => [...items, { role: 'user', text: clean }])
    setInput('')
    setProcessing(true)
    window.setTimeout(() => {
      const response = getAssistantResponse(clean, preferences.language)
      setMessages((items) => [...items, { role: 'assistant', text: response }])
      lastResponse.current = response
      setProcessing(false)
      if (preferences.voiceEnabled) speak(response)
    }, 650)
  }

  const content = <div className={`flex h-full flex-col overflow-hidden bg-white ${embedded ? 'rounded-2xl border border-[#b9e6e1] shadow-[0_12px_40px_rgba(16,94,110,.1)]' : 'rounded-t-3xl md:rounded-3xl'}`}>
    <div className="flex items-center gap-3 border-b bg-[#f7fbff] px-4 py-4 md:px-6">
      <span className="grid size-10 place-items-center rounded-xl bg-gradient-to-br from-[#21bea4] to-[#2563eb] text-white"><Sparkles size={20} /></span>
      <div><h2 className="font-extrabold">FormSaathi Voice</h2><p className="text-xs text-slate-500">Scripted demo assistant</p></div>
      <select aria-label="Assistant language" value={preferences.language} onChange={(e) => updatePreferences({ language: e.target.value as 'en' | 'te' })} className="ml-auto rounded-lg border border-slate-200 bg-white px-2 py-2 text-sm font-bold"><option value="en">English</option><option value="te">తెలుగు</option></select>
      {!embedded && <button onClick={closeAssistant} className="rounded-lg p-2 hover:bg-slate-100" aria-label="Close assistant"><X /></button>}
    </div>
    <div className={`overflow-y-auto p-4 md:p-6 ${embedded ? 'h-48' : 'min-h-0 flex-1'}`} aria-live="polite">
      <div className="space-y-3">
        {messages.slice(embedded ? -3 : 0).map((message, index) => <div key={index} className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}><p className={`max-w-[88%] rounded-2xl px-4 py-3 text-sm leading-relaxed ${message.role === 'user' ? 'rounded-br-md bg-[#1167e8] text-white' : 'rounded-bl-md bg-slate-100 text-slate-700'}`}>{message.text}</p></div>)}
        {processing && <p className="inline-flex items-center gap-2 rounded-2xl bg-slate-100 px-4 py-3 text-sm text-slate-500"><span className="size-2 animate-pulse rounded-full bg-[#21bea4]" />Understanding your request…</p>}
      </div>
    </div>
    <div className="border-t p-4">
      <div className="mb-3 flex items-center justify-center gap-3">
        <div className={`wave flex h-8 items-center gap-1 ${listening || speaking ? 'active' : ''}`} aria-hidden="true">{[1,2,3,4,5,6,7].map((n) => <span key={n} style={{ animationDelay: `${n * 80}ms` }} />)}</div>
        <button onClick={listening ? stopListening : start} disabled={!supported} className={`grid size-16 place-items-center rounded-full text-white shadow-lg transition ${listening ? 'animate-pulse bg-red-500' : 'bg-[#11aeab] hover:scale-105'} disabled:bg-slate-400`} aria-label={listening ? 'Stop listening' : 'Start voice input'}>{supported ? (listening ? <Square /> : <Mic />) : <MicOff />}</button>
        <div className={`wave flex h-8 items-center gap-1 ${listening || speaking ? 'active' : ''}`} aria-hidden="true">{[7,6,5,4,3,2,1].map((n, i) => <span key={i} style={{ animationDelay: `${n * 80}ms` }} />)}</div>
      </div>
      <p className="mb-3 text-center text-xs font-semibold text-slate-500">{!supported ? 'Voice input unavailable in this browser — use text below.' : listening ? 'Listening… speak naturally' : speaking ? 'FormSaathi is responding…' : 'Ready to speak'}</p>
      {preferences.textFallback && <form onSubmit={(e) => { e.preventDefault(); submit() }} className="flex gap-2"><input value={input} onChange={(e) => setInput(e.target.value)} aria-label="Message FormSaathi" placeholder="Type your message…" className="min-w-0 flex-1 rounded-xl border border-slate-200 px-4 py-3 text-sm outline-none focus:border-[#21bea4] focus:ring-3 focus:ring-teal-100" /><Button type="submit" aria-label="Send message" className="px-3"><Send size={18} /></Button></form>}
      <div className="mt-3 flex flex-wrap justify-center gap-1">
        {listening && <Button variant="ghost" onClick={stopListening}><Square size={15} />Stop listening</Button>}
        {speaking ? <Button variant="ghost" onClick={stopSpeaking}><Square size={15} />Stop speaking</Button> : <Button variant="ghost" onClick={() => speak(lastResponse.current)}><Volume2 size={15} />Repeat</Button>}
        <Button variant="ghost" onClick={() => { setMessages([{ role: 'assistant', text: initial }]); lastResponse.current = initial }}><Trash2 size={15} />Clear</Button>
        {!speaking && messages.length > 1 && <Button variant="ghost" onClick={() => speak(lastResponse.current)}><RotateCcw size={15} />Replay</Button>}
      </div>
    </div>
  </div>

  if (embedded) return content
  if (!assistantOpen) return null
  return <div className="fixed inset-0 z-[60] flex items-end justify-center bg-[#07111f]/55 p-0 backdrop-blur-sm md:items-center md:p-6" role="dialog" aria-modal="true" aria-label="FormSaathi Voice Assistant"><div className="h-[92vh] w-full max-w-2xl md:h-[760px] md:max-h-[90vh]">{content}</div></div>
}
