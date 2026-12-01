import { ArrowRight, BookmarkPlus } from 'lucide-react'
import { useNavigate } from 'react-router-dom'
import type { Scheme } from '../types'
import { useApp } from '../context/AppContext'
import { Badge, Button, Card } from './ui'

export function SchemeCard({ scheme, detailed = false }: { scheme: Scheme; detailed?: boolean }) {
  const navigate = useNavigate()
  const { tracked, trackScheme } = useApp()
  const isTracked = tracked.includes(scheme.id)
  return <Card className="flex h-full flex-col p-5 transition hover:-translate-y-0.5 hover:shadow-[0_14px_36px_rgba(12,28,48,.11)]">
    <div className="mb-4 flex items-center justify-between gap-2"><Badge tone={scheme.scope === 'Telangana' ? 'teal' : 'blue'}>{scheme.category}</Badge><span className="text-xs font-bold text-slate-400">{scheme.scope}</span></div>
    <h3 className="text-lg font-extrabold leading-snug">{scheme.name}</h3>
    <p className="mt-2 text-sm leading-relaxed text-slate-600">{scheme.description}</p>
    <div className="mt-4 rounded-xl bg-[#f6f9fc] p-3"><p className="text-xs font-bold uppercase tracking-wide text-slate-400">Potential benefit</p><p className="mt-1 text-sm font-semibold text-slate-700">{scheme.benefits}</p></div>
    {detailed && <div className="mt-4 space-y-2 text-sm text-slate-600"><p><b className="text-slate-800">Eligibility:</b> Official verification required</p><p><b className="text-slate-800">Documents:</b> {scheme.documents.length} example items</p></div>}
    <div className="mt-auto flex gap-2 pt-5">
      <Button variant="secondary" className="flex-1" onClick={() => navigate(`/schemes/${scheme.id}`)}>Details <ArrowRight size={15} /></Button>
      <Button className="flex-1" onClick={() => { trackScheme(scheme.id); navigate('/preparation') }} disabled={isTracked}><BookmarkPlus size={15} />{isTracked ? 'Tracked' : 'Prepare'}</Button>
    </div>
  </Card>
}
