import { useEffect, useRef, useState } from 'react'

interface SpeechRecognitionEventLike { results: { 0: { 0: { transcript: string } } }[] }
interface RecognitionLike {
  lang: string
  continuous: boolean
  interimResults: boolean
  onresult: ((event: SpeechRecognitionEventLike) => void) | null
  onend: (() => void) | null
  onerror: (() => void) | null
  start: () => void
  stop: () => void
}

export function useVoice(lang: 'en-IN' | 'te-IN', onTranscript: (text: string) => void) {
  const [listening, setListening] = useState(false)
  const [speaking, setSpeaking] = useState(false)
  const Recognition = (window as unknown as { SpeechRecognition?: new () => RecognitionLike; webkitSpeechRecognition?: new () => RecognitionLike }).SpeechRecognition
    || (window as unknown as { webkitSpeechRecognition?: new () => RecognitionLike }).webkitSpeechRecognition
  const recognition = useRef<RecognitionLike | null>(null)
  const supported = Boolean(Recognition)

  useEffect(() => () => {
    recognition.current?.stop()
    window.speechSynthesis?.cancel()
  }, [])

  function start() {
    if (!Recognition || listening) return
    const engine = new Recognition()
    engine.lang = lang
    engine.continuous = false
    engine.interimResults = false
    engine.onresult = (event) => onTranscript(event.results[0][0].transcript)
    engine.onend = () => setListening(false)
    engine.onerror = () => setListening(false)
    recognition.current = engine
    try { engine.start(); setListening(true) } catch { setListening(false) }
  }

  function stopListening() {
    recognition.current?.stop()
    setListening(false)
  }

  function speak(text: string) {
    if (!('speechSynthesis' in window) || !text) return
    window.speechSynthesis.cancel()
    const utterance = new SpeechSynthesisUtterance(text)
    utterance.lang = lang
    utterance.onstart = () => setSpeaking(true)
    utterance.onend = () => setSpeaking(false)
    utterance.onerror = () => setSpeaking(false)
    window.speechSynthesis.speak(utterance)
  }

  function stopSpeaking() {
    window.speechSynthesis?.cancel()
    setSpeaking(false)
  }

  return { supported, listening, speaking, start, stopListening, speak, stopSpeaking }
}
