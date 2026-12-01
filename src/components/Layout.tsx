import { useState } from 'react'
import { NavLink, Outlet, useLocation } from 'react-router-dom'
import { Bell, BookOpenCheck, ChevronDown, CircleHelp, FileCheck2, Headphones, Home, Languages, Menu, Mic, Search, Settings, Sparkles, X } from 'lucide-react'
import { useApp } from '../context/AppContext'
import { VoiceAssistant } from './VoiceAssistant'

const links = [
  { to: '/', label: 'Home', icon: Home },
  { to: '/discover', label: 'Discover schemes', icon: Search },
  { to: '/readiness', label: 'My readiness', icon: BookOpenCheck },
  { to: '/documents', label: 'Documents', icon: FileCheck2 },
  { to: '/preparation', label: 'Preparation', icon: Sparkles },
  { to: '/settings', label: 'Settings', icon: Settings },
]

const titles: Record<string, string> = { '/': 'Home', '/discover': 'Discover schemes', '/readiness': 'My readiness', '/documents': 'My documents', '/preparation': 'Preparation roadmap', '/settings': 'Settings' }

export function Layout() {
  const [mobileOpen, setMobileOpen] = useState(false)
  const [profileOpen, setProfileOpen] = useState(false)
  const location = useLocation()
  const { preferences, updatePreferences, openAssistant } = useApp()
  const title = location.pathname.startsWith('/schemes/') ? 'Scheme details' : titles[location.pathname] || 'FormSaathi'

  const sidebar = (
    <>
      <div className="flex h-20 items-center gap-3 border-b border-white/10 px-5">
        <div className="grid size-11 place-items-center rounded-2xl bg-gradient-to-br from-[#21bea4] to-[#2563eb]"><Mic size={23} /></div>
        <div><p className="text-lg font-extrabold">FormSaathi</p><p className="text-xs font-semibold text-[#41d8c0]">VOICE</p></div>
        <button onClick={() => setMobileOpen(false)} className="ml-auto rounded-lg p-2 lg:hidden" aria-label="Close navigation"><X /></button>
      </div>
      <p className="px-5 pt-5 text-xs font-semibold tracking-widest text-slate-400">DISCOVER. PREPARE. APPLY.</p>
      <nav className="mt-5 space-y-1 px-3" aria-label="Main navigation">
        {links.map(({ to, label, icon: Icon }) => <NavLink onClick={() => setMobileOpen(false)} key={to} to={to} end={to === '/'} className={({ isActive }) => `flex min-h-12 items-center gap-3 rounded-xl px-3.5 text-sm font-semibold transition ${isActive ? 'bg-[#20bda6] text-white shadow-lg shadow-teal-950/20' : 'text-slate-300 hover:bg-white/8 hover:text-white'}`}><Icon size={20} />{label}</NavLink>)}
      </nav>
      <div className="mt-auto space-y-3 border-t border-white/10 p-4">
        <button onClick={() => openAssistant('How can I help you use FormSaathi?')} className="flex w-full items-center gap-3 rounded-xl px-3 py-2.5 text-sm font-semibold text-slate-300 hover:bg-white/8"><CircleHelp size={20} />Help & support</button>
        <label className="flex items-center gap-3 rounded-xl border border-white/15 px-3 py-2.5 text-sm font-semibold">
          <Languages size={19} /><span className="sr-only">Language</span>
          <select value={preferences.language} onChange={(e) => updatePreferences({ language: e.target.value as 'en' | 'te' })} className="w-full bg-transparent outline-none">
            <option className="text-slate-900" value="en">English</option><option className="text-slate-900" value="te">తెలుగు</option>
          </select>
        </label>
        <div className="flex items-center gap-3 rounded-xl bg-white/5 p-3">
          <div className="grid size-10 place-items-center rounded-full bg-[#ffb253] font-extrabold text-[#0c1c30]">RK</div>
          <div className="min-w-0"><p className="truncate text-sm font-bold">Ramesh Kumar</p><p className="text-xs text-slate-400">Demo profile</p></div>
        </div>
      </div>
    </>
  )

  return <div className="min-h-screen bg-[#f5f7fa] text-[#0c1c30]">
    <aside className="fixed inset-y-0 left-0 z-40 hidden w-64 flex-col bg-[#0c263e] text-white lg:flex">{sidebar}</aside>
    {mobileOpen && <div className="fixed inset-0 z-50 lg:hidden"><button className="absolute inset-0 bg-slate-950/50" onClick={() => setMobileOpen(false)} aria-label="Close navigation overlay" /><aside className="relative flex h-full w-[min(85vw,320px)] flex-col bg-[#0c263e] text-white">{sidebar}</aside></div>}
    <div className="lg:pl-64">
      <header className="sticky top-0 z-30 flex h-18 items-center gap-3 border-b border-slate-200/80 bg-white/95 px-4 backdrop-blur md:px-7">
        <button onClick={() => setMobileOpen(true)} className="rounded-xl p-2 hover:bg-slate-100 lg:hidden" aria-label="Open navigation"><Menu /></button>
        <div><p className="text-xs font-semibold text-slate-500">Welcome back, Ramesh</p><h1 className="font-extrabold">{title}</h1></div>
        <div className="ml-auto flex items-center gap-2">
          <button onClick={() => openAssistant()} className="hidden min-h-10 items-center gap-2 rounded-xl bg-teal-50 px-3 text-sm font-bold text-teal-700 sm:flex"><Headphones size={17} />Ask Saathi</button>
          <button onClick={() => window.alert('You have no new notifications.')} className="relative rounded-xl p-2.5 hover:bg-slate-100" aria-label="Notifications"><Bell size={20} /><span className="absolute right-2 top-2 size-2 rounded-full bg-red-500" /></button>
          <button onClick={() => setProfileOpen(!profileOpen)} className="flex items-center gap-2 rounded-xl p-1.5 hover:bg-slate-100" aria-expanded={profileOpen}><span className="grid size-9 place-items-center rounded-full bg-blue-100 text-xs font-extrabold text-blue-700">RK</span><ChevronDown className="hidden sm:block" size={15} /></button>
          {profileOpen && <div className="absolute right-4 top-16 w-52 rounded-xl border bg-white p-2 shadow-xl"><p className="px-3 py-2 text-sm font-bold">Ramesh Kumar</p><NavLink onClick={() => setProfileOpen(false)} to="/settings" className="block rounded-lg px-3 py-2 text-sm hover:bg-slate-100">Preferences & settings</NavLink></div>}
        </div>
      </header>
      <main className="mx-auto max-w-[1480px] p-4 pb-24 md:p-7 lg:pb-7"><Outlet /></main>
    </div>
    <button onClick={() => openAssistant()} className="fixed bottom-5 right-5 z-30 grid size-14 place-items-center rounded-full bg-[#1167e8] text-white shadow-xl transition hover:scale-105 lg:hidden" aria-label="Open voice assistant"><Mic /></button>
    <VoiceAssistant />
  </div>
}
