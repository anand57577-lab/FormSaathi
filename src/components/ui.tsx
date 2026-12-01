import type { ButtonHTMLAttributes, ReactNode } from 'react'
import { SearchX } from 'lucide-react'

export function Button({ className = '', variant = 'primary', ...props }: ButtonHTMLAttributes<HTMLButtonElement> & { variant?: 'primary' | 'secondary' | 'ghost' | 'danger' }) {
  const styles = { primary: 'bg-[#1167e8] text-white hover:bg-[#0759cc]', secondary: 'border border-[#c8d7ed] bg-white text-[#10234a] hover:bg-[#f0f6ff]', ghost: 'text-[#52627a] hover:bg-[#edf4fb]', danger: 'text-red-700 hover:bg-red-50' }
  return <button className={`inline-flex min-h-11 items-center justify-center gap-2 rounded-xl px-4 py-2 text-sm font-bold transition focus-visible:outline-3 focus-visible:outline-offset-2 focus-visible:outline-[#21bea4] disabled:cursor-not-allowed disabled:opacity-50 ${styles[variant]} ${className}`} {...props} />
}

export function Card({ children, className = '' }: { children: ReactNode; className?: string }) {
  return <section className={`rounded-2xl border border-[#dbe6f2] bg-white shadow-[0_8px_30px_rgba(12,28,48,.06)] ${className}`}>{children}</section>
}

export function Badge({ children, tone = 'blue' }: { children: ReactNode; tone?: 'blue' | 'teal' | 'orange' | 'gray' }) {
  const styles = { blue: 'bg-blue-50 text-blue-700', teal: 'bg-teal-50 text-teal-700', orange: 'bg-orange-50 text-orange-700', gray: 'bg-slate-100 text-slate-600' }
  return <span className={`inline-flex rounded-full px-2.5 py-1 text-xs font-bold ${styles[tone]}`}>{children}</span>
}

export function Progress({ value, label }: { value: number; label?: string }) {
  return <div aria-label={label || `${value}% complete`} role="progressbar" aria-valuenow={value} aria-valuemin={0} aria-valuemax={100} className="h-2.5 overflow-hidden rounded-full bg-slate-100"><div className="h-full rounded-full bg-gradient-to-r from-[#21bea4] to-[#2563eb] transition-all" style={{ width: `${value}%` }} /></div>
}

export function EmptyState({ title, description }: { title: string; description: string }) {
  return <div className="col-span-full rounded-2xl border border-dashed border-slate-300 bg-white px-6 py-14 text-center"><SearchX className="mx-auto mb-4 text-slate-400" size={36} /><h3 className="font-bold text-[#0c1c30]">{title}</h3><p className="mx-auto mt-2 max-w-md text-sm text-slate-500">{description}</p></div>
}
