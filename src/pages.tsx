import { useMemo, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router-dom'
import { ArrowLeft, ArrowRight, BookOpenCheck, Check, CheckCircle2, ChevronRight, CircleAlert, ClipboardCheck, ExternalLink, FileCheck2, FileQuestion, FolderOpen, HeartHandshake, Info, Languages, Mic, Search, ShieldCheck, Sparkles, Trash2 } from 'lucide-react'
import { VoiceAssistant } from './components/VoiceAssistant'
import { SchemeCard } from './components/SchemeCard'
import { Badge, Button, Card, EmptyState, Progress } from './components/ui'
import { categories, schemes } from './data/schemes'
import { useApp, useMetrics } from './context/AppContext'
import type { Status } from './types'

const statusMeta = {
  ready: { label: 'Ready', className: 'bg-emerald-50 text-emerald-700 border-emerald-200' },
  missing: { label: 'Missing', className: 'bg-orange-50 text-orange-700 border-orange-200' },
  verify: { label: 'Needs verification', className: 'bg-blue-50 text-blue-700 border-blue-200' },
}

function PageIntro({ eyebrow, title, description, action }: { eyebrow?: string; title: string; description: string; action?: React.ReactNode }) {
  return <div className="mb-7 flex flex-col justify-between gap-4 md:flex-row md:items-end"><div>{eyebrow && <p className="mb-2 text-xs font-extrabold uppercase tracking-[.18em] text-[#0ca991]">{eyebrow}</p>}<h2 className="text-2xl font-extrabold tracking-tight md:text-3xl">{title}</h2><p className="mt-2 max-w-2xl text-sm leading-relaxed text-slate-600 md:text-base">{description}</p></div>{action}</div>
}

export function Dashboard() {
  const navigate = useNavigate()
  const metrics = useMetrics()
  const { openAssistant } = useApp()
  const statCards = [
    { label: 'Schemes explored', value: metrics.trackedSchemes.length, icon: FolderOpen, tone: 'text-blue-600 bg-blue-50' },
    { label: 'Documents ready', value: metrics.ready, icon: FileCheck2, tone: 'text-emerald-600 bg-emerald-50' },
    { label: 'Pending items', value: metrics.missing, icon: CircleAlert, tone: 'text-orange-600 bg-orange-50' },
    { label: 'Preparation', value: `${metrics.progress}%`, icon: ClipboardCheck, tone: 'text-teal-600 bg-teal-50' },
  ]
  return <div className="space-y-7">
    <section className="relative overflow-hidden rounded-3xl bg-[#102c49] px-5 py-8 text-white md:px-9 md:py-10">
      <div className="absolute -right-20 -top-24 size-72 rounded-full bg-[#21bea4]/15 blur-2xl" /><div className="absolute bottom-0 right-16 h-1 w-44 bg-[#ffb253]" />
      <p className="mb-3 flex items-center gap-2 text-sm font-bold text-[#61e3ce]"><Sparkles size={17} />Your guided benefits companion</p>
      <h2 className="relative max-w-3xl text-3xl font-extrabold leading-tight tracking-tight md:text-5xl">Let’s find the <span className="text-[#35d0bb]">support</span> you need.</h2>
      <p className="relative mt-4 max-w-2xl text-sm leading-relaxed text-slate-200 md:text-lg">Tell me what you’re looking for. I’ll help you discover schemes and prepare your next steps.</p>
      <button onClick={() => openAssistant()} className="relative mt-6 inline-flex min-h-12 items-center gap-3 rounded-xl bg-white px-5 font-extrabold text-[#0c1c30] shadow-lg hover:bg-teal-50"><Mic className="text-[#0ca991]" />Start with your voice <ArrowRight size={18} /></button>
    </section>
    <div className="grid gap-5 xl:grid-cols-[1.15fr_.85fr]">
      <VoiceAssistant embedded />
      <Card className="p-5 md:p-6">
        <div className="flex items-center justify-between"><div><p className="text-xs font-extrabold uppercase tracking-wider text-slate-400">At a glance</p><h3 className="mt-1 text-xl font-extrabold">Your progress</h3></div><span className="grid size-11 place-items-center rounded-full bg-teal-50 text-teal-600"><BookOpenCheck /></span></div>
        <div className="mt-6 grid grid-cols-2 gap-3">
          {statCards.map(({ label, value, icon: Icon, tone }) => <button key={label} onClick={() => navigate(label.includes('Document') ? '/documents' : label.includes('Preparation') ? '/preparation' : '/readiness')} className="rounded-2xl border border-slate-100 p-4 text-left transition hover:border-blue-200 hover:bg-blue-50/40"><span className={`mb-3 grid size-9 place-items-center rounded-xl ${tone}`}><Icon size={19} /></span><strong className="text-2xl">{value}</strong><p className="mt-1 text-xs font-semibold text-slate-500">{label}</p></button>)}
        </div>
        <div className="mt-5"><div className="mb-2 flex justify-between text-sm"><span className="font-bold">Preparation progress</span><span className="font-extrabold text-teal-700">{metrics.progress}%</span></div><Progress value={metrics.progress} /></div>
      </Card>
    </div>
    <div className="grid gap-7 xl:grid-cols-[1fr_300px]">
      <section><div className="mb-4 flex items-center justify-between"><h3 className="text-xl font-extrabold">Recommended schemes</h3><Link className="text-sm font-bold text-blue-600 hover:underline" to="/discover">View all</Link></div><div className="grid gap-4 md:grid-cols-2 2xl:grid-cols-3">{schemes.slice(0, 3).map((scheme) => <SchemeCard key={scheme.id} scheme={scheme} />)}</div></section>
      <Card className="h-fit p-5"><h3 className="text-lg font-extrabold">Quick actions</h3><div className="mt-4 grid grid-cols-2 gap-3 xl:grid-cols-1">{[
        ['/discover', Search, 'Find schemes'], ['/readiness', ShieldCheck, 'Check readiness'], ['/documents', FileCheck2, 'View documents'], ['/preparation', Sparkles, 'Continue preparation'],
      ].map(([to, Icon, label]) => <button key={label as string} onClick={() => navigate(to as string)} className="flex min-h-16 items-center gap-3 rounded-xl border border-slate-200 p-3 text-left text-sm font-bold transition hover:border-blue-300 hover:bg-blue-50"><span className="grid size-9 place-items-center rounded-lg bg-blue-50 text-blue-600"><Icon size={19} /></span>{label as string}<ChevronRight className="ml-auto text-slate-300" size={17} /></button>)}</div></Card>
    </div>
  </div>
}

export function Discover() {
  const [search, setSearch] = useState('')
  const [category, setCategory] = useState('All')
  const [scope, setScope] = useState('All')
  const { openAssistant } = useApp()
  const results = schemes.filter((scheme) => {
    const haystack = `${scheme.name} ${scheme.category} ${scheme.description} ${scheme.benefits}`.toLowerCase()
    return haystack.includes(search.toLowerCase()) && (category === 'All' || scheme.category === category) && (scope === 'All' || scheme.scope === scope)
  })
  return <div>
    <PageIntro eyebrow="Explore support" title="Discover schemes that may support you." description="Search realistic demo summaries based on your needs. Always verify current details on official sources." action={<Button onClick={() => openAssistant('Tell me what kind of support you are looking for.')}><Mic size={17} />Find using voice</Button>} />
    <Card className="mb-6 p-4 md:p-5">
      <div className="relative"><Search className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400" size={19} /><input value={search} onChange={(e) => setSearch(e.target.value)} placeholder="Search by scheme, category, benefit, or need…" className="w-full rounded-xl border border-slate-200 py-3 pl-11 pr-4 outline-none focus:border-teal-400 focus:ring-3 focus:ring-teal-100" /></div>
      <div className="mt-4 flex gap-2 overflow-x-auto pb-1">{categories.map((item) => <button key={item} onClick={() => setCategory(item)} className={`shrink-0 rounded-full px-3.5 py-2 text-xs font-bold transition ${category === item ? 'bg-[#0c1c30] text-white' : 'bg-slate-100 text-slate-600 hover:bg-slate-200'}`}>{item}</button>)}</div>
      <div className="mt-3 flex items-center gap-2"><span className="text-xs font-bold text-slate-400">SCOPE</span>{['All', 'Central', 'Telangana'].map((item) => <button key={item} onClick={() => setScope(item)} className={`rounded-lg px-3 py-1.5 text-xs font-bold ${scope === item ? 'bg-teal-50 text-teal-700 ring-1 ring-teal-200' : 'text-slate-500'}`}>{item}</button>)}</div>
    </Card>
    <p className="mb-4 text-sm font-semibold text-slate-500">{results.length} demo scheme{results.length !== 1 && 's'} found</p>
    <div className="grid gap-4 md:grid-cols-2 2xl:grid-cols-3">{results.length ? results.map((scheme) => <SchemeCard key={scheme.id} scheme={scheme} detailed />) : <EmptyState title="No schemes match those filters" description="Try a broader search, choose All categories, or ask FormSaathi in your own words." />}</div>
  </div>
}

export function SchemeDetails() {
  const { id } = useParams()
  const navigate = useNavigate()
  const scheme = schemes.find((item) => item.id === id)
  const { tracked, trackScheme, documentStatus, setDocumentStatus, openAssistant } = useApp()
  const [tab, setTab] = useState('Overview')
  if (!scheme) return <EmptyState title="Scheme not found" description="This scheme is not in the current demo dataset." />
  const isTracked = tracked.includes(scheme.id)
  return <div>
    <button onClick={() => navigate('/discover')} className="mb-5 inline-flex items-center gap-2 text-sm font-bold text-slate-500 hover:text-blue-600"><ArrowLeft size={17} />Back to discovery</button>
    <Card className="overflow-hidden">
      <div className="bg-[#102c49] p-6 text-white md:p-8"><div className="flex flex-wrap items-center gap-2"><Badge tone="teal">{scheme.category}</Badge><Badge tone="gray">{scheme.scope}</Badge></div><h2 className="mt-4 max-w-4xl text-2xl font-extrabold md:text-4xl">{scheme.name}</h2><p className="mt-3 max-w-3xl leading-relaxed text-slate-200">{scheme.description}</p><div className="mt-5 flex items-start gap-2 rounded-xl bg-white/10 p-3 text-xs text-slate-200"><Info className="shrink-0 text-[#42dac3]" size={17} />{scheme.verification}. This preparation view does not confirm eligibility or approval.</div></div>
      <div className="flex gap-1 overflow-x-auto border-b px-3 md:px-6">{['Overview', 'Eligibility', 'Documents', 'Application Steps'].map((item) => <button key={item} onClick={() => setTab(item)} className={`shrink-0 border-b-2 px-4 py-4 text-sm font-bold ${tab === item ? 'border-[#21bea4] text-[#087d70]' : 'border-transparent text-slate-500'}`}>{item}</button>)}</div>
      <div className="p-5 md:p-8">
        {tab === 'Overview' && <div className="grid gap-4 md:grid-cols-2"><InfoBlock title="Purpose" text={scheme.purpose} /><InfoBlock title="Potential benefits" text={scheme.benefits} /><InfoBlock title="Intended users" text={scheme.intendedFor} /><InfoBlock title="Important note" text="Requirements change. Use this demo to prepare questions and documents, then verify current information officially." /></div>}
        {tab === 'Eligibility' && <div className="space-y-3">{scheme.eligibility.map((item) => <div key={item.label} className="flex flex-col gap-3 rounded-xl border p-4 sm:flex-row sm:items-center"><span className={`grid size-10 shrink-0 place-items-center rounded-full ${item.status === 'match' ? 'bg-emerald-50 text-emerald-600' : item.status === 'missing' ? 'bg-orange-50 text-orange-600' : 'bg-blue-50 text-blue-600'}`}>{item.status === 'match' ? <Check size={20} /> : <FileQuestion size={20} />}</span><div className="flex-1"><h3 className="font-bold">{item.label}</h3><p className="mt-1 text-sm text-slate-600">{item.detail}</p></div><Badge tone={item.status === 'match' ? 'teal' : item.status === 'missing' ? 'orange' : 'blue'}>{item.status === 'match' ? 'Appears to match' : item.status === 'missing' ? 'Missing information' : 'Needs verification'}</Badge></div>)}</div>}
        {tab === 'Documents' && <div className="space-y-3">{scheme.documents.map((doc) => <div key={doc.id} className="flex flex-col gap-3 rounded-xl border p-4 sm:flex-row sm:items-center"><div className="flex-1"><h3 className="font-bold">{doc.name}</h3><p className="mt-1 text-sm text-slate-500">{doc.description}</p></div><StatusSelect value={documentStatus[doc.id] || 'verify'} onChange={(status) => setDocumentStatus(doc.id, status)} /></div>)}</div>}
        {tab === 'Application Steps' && <ol className="space-y-4">{scheme.steps.map((step, index) => <li key={step} className="flex gap-4"><span className="grid size-9 shrink-0 place-items-center rounded-full bg-blue-50 font-extrabold text-blue-700">{index + 1}</span><div className="pt-2"><p className="font-bold">{step}</p></div></li>)}</ol>}
      </div>
      <div className="flex flex-wrap gap-2 border-t bg-slate-50 p-4 md:px-8"><Button onClick={() => { trackScheme(scheme.id); navigate('/readiness') }}>{isTracked ? 'View readiness' : 'Check readiness'}</Button><Button variant="secondary" onClick={() => { trackScheme(scheme.id); navigate('/preparation') }}>Start preparation</Button><Button variant="ghost" onClick={() => openAssistant(`Ask me about ${scheme.name}.`)}><Mic size={16} />Ask FormSaathi</Button>{scheme.officialUrl && <a href={scheme.officialUrl} target="_blank" rel="noreferrer" className="ml-auto inline-flex min-h-11 items-center gap-2 rounded-xl px-4 text-sm font-bold text-blue-700 hover:bg-blue-50">Official portal <ExternalLink size={15} /></a>}</div>
    </Card>
  </div>
}

function InfoBlock({ title, text }: { title: string; text: string }) {
  return <div className="rounded-2xl bg-[#f6f9fc] p-5"><h3 className="font-extrabold">{title}</h3><p className="mt-2 text-sm leading-relaxed text-slate-600">{text}</p></div>
}

function StatusSelect({ value, onChange }: { value: Status; onChange: (status: Status) => void }) {
  return <select aria-label="Document status" value={value} onChange={(e) => onChange(e.target.value as Status)} className={`rounded-lg border px-3 py-2 text-xs font-bold outline-none ${statusMeta[value].className}`}><option value="ready">Ready</option><option value="missing">Missing</option><option value="verify">Needs verification</option></select>
}

export function Readiness() {
  const metrics = useMetrics()
  const { completedSteps, removeScheme } = useApp()
  const navigate = useNavigate()
  return <div>
    <PageIntro eyebrow="Preparation, not probability" title="My readiness" description="Track what you have completed and what remains. These scores measure preparation only; they do not predict eligibility or approval." />
    <Summary metrics={metrics} />
    <div className="mt-7 space-y-4">{metrics.trackedSchemes.length ? metrics.trackedSchemes.map((scheme) => {
      const docsDone = scheme.documents.filter((d) => metrics.documentIds.includes(d.id)).length
      const stepsDone = completedSteps[scheme.id]?.length || 0
      const progress = Math.round((stepsDone / scheme.steps.length) * 100)
      return <Card key={scheme.id} className="p-5 md:p-6"><div className="flex flex-col gap-5 md:flex-row md:items-center"><div className="flex-1"><div className="flex flex-wrap items-center gap-2"><Badge tone="blue">{scheme.category}</Badge><span className="text-xs font-semibold text-slate-400">{scheme.scope}</span></div><h3 className="mt-3 text-lg font-extrabold">{scheme.name}</h3><p className="mt-1 text-sm text-slate-500">{stepsDone} of {scheme.steps.length} preparation steps completed · {docsDone} document types identified</p><div className="mt-4 max-w-xl"><Progress value={progress} /><p className="mt-2 text-xs font-semibold text-slate-500">Next: {scheme.steps.find((_, index) => !(completedSteps[scheme.id] || []).includes(index)) || 'Review official information'}</p></div></div><div className="flex flex-wrap gap-2"><Button onClick={() => navigate('/preparation')}>Continue</Button><Button variant="secondary" onClick={() => navigate(`/schemes/${scheme.id}`)}>View scheme</Button><Button variant="danger" onClick={() => removeScheme(scheme.id)} aria-label={`Remove ${scheme.name}`}><Trash2 size={16} /></Button></div></div></Card>
    }) : <EmptyState title="No schemes tracked yet" description="Explore the demo scheme library and choose Prepare to begin a readiness checklist." />}</div>
  </div>
}

function Summary({ metrics }: { metrics: ReturnType<typeof useMetrics> }) {
  const cards = [
    ['Schemes tracked', metrics.trackedSchemes.length, HeartHandshake],
    ['Documents ready', metrics.ready, FileCheck2],
    ['Missing requirements', metrics.missing, CircleAlert],
    ['Preparation progress', `${metrics.progress}%`, ClipboardCheck],
  ] as const
  return <div className="grid grid-cols-2 gap-3 lg:grid-cols-4">{cards.map(([label, value, Icon]) => <Card key={label} className="p-4 md:p-5"><Icon className="mb-3 text-[#0ca991]" size={21} /><p className="text-2xl font-extrabold">{value}</p><p className="mt-1 text-xs font-semibold text-slate-500">{label}</p></Card>)}</div>
}

export function Documents() {
  const metrics = useMetrics()
  const { documentStatus, setDocumentStatus, openAssistant } = useApp()
  const [filter, setFilter] = useState<'all' | Status>('all')
  const documents = useMemo(() => {
    const map = new Map<string, { id: string; name: string; description: string; schemes: string[] }>()
    metrics.trackedSchemes.forEach((scheme) => scheme.documents.forEach((doc) => {
      const existing = map.get(doc.id)
      if (existing) existing.schemes.push(scheme.name)
      else map.set(doc.id, { ...doc, schemes: [scheme.name] })
    }))
    return [...map.values()]
  }, [metrics.trackedSchemes])
  const filtered = documents.filter((doc) => filter === 'all' || (documentStatus[doc.id] || 'verify') === filter)
  return <div>
    <PageIntro eyebrow="Safe checklist" title="My documents" description="Organize examples you may need for tracked schemes. Do not enter Aadhaar numbers or upload sensitive records in this frontend demo." action={<Button onClick={() => openAssistant('Ask me what documents you need.')}><Mic size={17} />Ask what I need</Button>} />
    <Summary metrics={metrics} />
    <div className="mt-6 flex gap-2 overflow-x-auto pb-2">{(['all', 'ready', 'missing', 'verify'] as const).map((item) => <button key={item} onClick={() => setFilter(item)} className={`shrink-0 rounded-full px-4 py-2 text-xs font-bold ${filter === item ? 'bg-[#0c1c30] text-white' : 'bg-white text-slate-600 ring-1 ring-slate-200'}`}>{item === 'all' ? 'All' : statusMeta[item].label}</button>)}</div>
    <div className="mt-3 grid gap-3">{!metrics.trackedSchemes.length ? <EmptyState title="Choose a scheme first" description="Track a scheme to create a personalized document preparation checklist." /> : filtered.length ? filtered.map((doc) => {
      const status = documentStatus[doc.id] || 'verify'
      return <Card key={doc.id} className="p-4 md:p-5"><div className="flex flex-col gap-4 sm:flex-row sm:items-center"><span className={`grid size-11 shrink-0 place-items-center rounded-xl ${status === 'ready' ? 'bg-emerald-50 text-emerald-600' : status === 'missing' ? 'bg-orange-50 text-orange-600' : 'bg-blue-50 text-blue-600'}`}>{status === 'ready' ? <CheckCircle2 /> : <FileQuestion />}</span><div className="flex-1"><h3 className="font-extrabold">{doc.name}</h3><p className="mt-1 text-sm text-slate-500">{doc.description}</p><p className="mt-2 text-xs font-semibold text-slate-400">Related: {doc.schemes.join(', ')}</p></div><StatusSelect value={status} onChange={(next) => setDocumentStatus(doc.id, next)} /></div></Card>
    }) : <EmptyState title={`No ${filter === 'verify' ? 'verification' : filter} items`} description="Change the filter to review the rest of your checklist." />}</div>
  </div>
}

export function Preparation() {
  const metrics = useMetrics()
  const { completedSteps, toggleStep, openAssistant } = useApp()
  const navigate = useNavigate()
  const [selectedId, setSelectedId] = useState(metrics.trackedSchemes[0]?.id || '')
  const scheme = metrics.trackedSchemes.find((item) => item.id === selectedId) || metrics.trackedSchemes[0]
  if (!scheme) return <div><PageIntro title="Your preparation roadmap" description="Follow clear steps before visiting an official application portal." /><EmptyState title="No roadmap yet" description="Track a scheme from Discover to begin preparing." /><div className="mt-4 text-center"><Button onClick={() => navigate('/discover')}>Discover schemes</Button></div></div>
  const done = completedSteps[scheme.id] || []
  const progress = Math.round((done.length / scheme.steps.length) * 100)
  return <div>
    <PageIntro eyebrow="Step by step" title="Your preparation roadmap" description="Follow the steps to get ready before visiting the official application portal." action={<Button variant="secondary" onClick={() => openAssistant('Ask me what to do next.')}><Mic size={17} />Ask FormSaathi</Button>} />
    {metrics.trackedSchemes.length > 1 && <label className="mb-5 block text-sm font-bold">Roadmap for <select value={scheme.id} onChange={(e) => setSelectedId(e.target.value)} className="ml-2 rounded-lg border bg-white px-3 py-2">{metrics.trackedSchemes.map((s) => <option key={s.id} value={s.id}>{s.name}</option>)}</select></label>}
    <div className="grid gap-6 xl:grid-cols-[1fr_320px]">
      <Card className="p-5 md:p-7"><div className="space-y-1">{scheme.steps.map((step, index) => {
        const complete = done.includes(index)
        return <div key={step} className="relative flex gap-4 pb-8 last:pb-0">{index < scheme.steps.length - 1 && <span className={`absolute left-[19px] top-10 h-[calc(100%-24px)] w-0.5 ${complete ? 'bg-[#21bea4]' : 'bg-slate-200'}`} />}<button onClick={() => toggleStep(scheme.id, index)} className={`relative z-10 grid size-10 shrink-0 place-items-center rounded-full border-2 transition ${complete ? 'border-[#21bea4] bg-[#21bea4] text-white' : 'border-slate-200 bg-white text-slate-400 hover:border-blue-400'}`} aria-label={`${complete ? 'Mark incomplete' : 'Mark complete'}: ${step}`}>{complete ? <Check size={19} /> : index + 1}</button><div className={`flex-1 rounded-xl border p-4 ${complete ? 'border-teal-100 bg-teal-50/40' : 'border-slate-200'}`}><div className="flex items-center justify-between gap-3"><h3 className="font-extrabold">{step}</h3><Badge tone={complete ? 'teal' : 'gray'}>{complete ? 'Complete' : 'Pending'}</Badge></div><p className="mt-2 text-sm leading-relaxed text-slate-500">{['Understand the current purpose, benefits and conditions.', 'Gather the example records listed in your document checklist.', 'Confirm missing information with the relevant authority.', 'Review each detail before continuing to an external portal.', 'Use only the official source and keep a copy of acknowledgements.'][index] || 'Complete this preparation item.'}</p></div></div>
      })}</div></Card>
      <div className="space-y-4"><Card className="p-5"><p className="text-xs font-extrabold uppercase tracking-wider text-slate-400">Overall progress</p><p className="mt-2 text-4xl font-extrabold">{progress}%</p><div className="mt-4"><Progress value={progress} /></div><p className="mt-4 text-sm text-slate-500">{done.length} completed · {scheme.steps.length - done.length} pending</p></Card><Card className="p-5"><h3 className="font-extrabold">Next action</h3><p className="mt-2 text-sm text-slate-600">{scheme.steps.find((_, i) => !done.includes(i)) || 'Review the official portal when you are ready.'}</p><div className="mt-4 grid gap-2"><Button onClick={() => { const next = scheme.steps.findIndex((_, i) => !done.includes(i)); if (next >= 0) toggleStep(scheme.id, next) }} disabled={done.length === scheme.steps.length}>Complete next step</Button><Button variant="secondary" onClick={() => navigate('/documents')}>View documents</Button><Button variant="ghost" onClick={() => navigate(`/schemes/${scheme.id}`)}>View scheme</Button></div></Card></div>
    </div>
  </div>
}

export function SettingsPage() {
  const { preferences, updatePreferences } = useApp()
  return <div>
    <PageIntro eyebrow="Your experience" title="Settings" description="Choose how FormSaathi communicates with you. Preferences stay only in this browser." />
    <div className="grid gap-5 lg:grid-cols-2">
      <Card className="p-5 md:p-6"><div className="mb-5 flex items-center gap-3"><span className="grid size-10 place-items-center rounded-xl bg-blue-50 text-blue-600"><Languages /></span><div><h3 className="font-extrabold">Language & voice</h3><p className="text-xs text-slate-500">Used for recognition and spoken responses</p></div></div><SettingRow title="Preferred language" description="English uses en-IN; Telugu uses te-IN."><select value={preferences.language} onChange={(e) => updatePreferences({ language: e.target.value as 'en' | 'te' })} className="rounded-lg border px-3 py-2 text-sm font-bold"><option value="en">English</option><option value="te">తెలుగు</option></select></SettingRow><SettingRow title="Spoken responses" description="Let FormSaathi read scripted answers aloud."><Toggle checked={preferences.voiceEnabled} onChange={(value) => updatePreferences({ voiceEnabled: value })} label="Spoken responses" /></SettingRow><SettingRow title="Text fallback" description="Always show the message input below the microphone."><Toggle checked={preferences.textFallback} onChange={(value) => updatePreferences({ textFallback: value })} label="Text fallback" /></SettingRow></Card>
      <Card className="p-5 md:p-6"><div className="mb-5 flex items-center gap-3"><span className="grid size-10 place-items-center rounded-xl bg-teal-50 text-teal-600"><ShieldCheck /></span><div><h3 className="font-extrabold">Accessibility</h3><p className="text-xs text-slate-500">Adjust readability and motion</p></div></div><SettingRow title="Larger text" description="Increase the base text size across the app."><Toggle checked={preferences.largerText} onChange={(value) => updatePreferences({ largerText: value })} label="Larger text" /></SettingRow><SettingRow title="Reduced animation" description="Minimize waveform and transition movement."><Toggle checked={preferences.reducedMotion} onChange={(value) => updatePreferences({ reducedMotion: value })} label="Reduced animation" /></SettingRow><div className="mt-5 rounded-xl bg-slate-50 p-4 text-sm leading-relaxed text-slate-600"><b className="text-slate-800">Privacy note:</b> This phase stores only checklist and preference state in your browser. It does not collect identity numbers, documents, or account credentials.</div></Card>
    </div>
  </div>
}

function SettingRow({ title, description, children }: { title: string; description: string; children: React.ReactNode }) {
  return <div className="flex items-center justify-between gap-4 border-b border-slate-100 py-4 last:border-0"><div><p className="text-sm font-bold">{title}</p><p className="mt-1 text-xs text-slate-500">{description}</p></div>{children}</div>
}

function Toggle({ checked, onChange, label }: { checked: boolean; onChange: (checked: boolean) => void; label: string }) {
  return <button role="switch" aria-checked={checked} aria-label={label} onClick={() => onChange(!checked)} className={`relative h-7 w-12 shrink-0 rounded-full transition ${checked ? 'bg-[#21bea4]' : 'bg-slate-300'}`}><span className={`absolute top-1 size-5 rounded-full bg-white shadow transition ${checked ? 'left-6' : 'left-1'}`} /></button>
}
