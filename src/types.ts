export type Status = 'ready' | 'missing' | 'verify'
export type Language = 'en' | 'te'

export interface SchemeDocument {
  id: string
  name: string
  description: string
}

export interface Scheme {
  id: string
  name: string
  category: string
  scope: 'Central' | 'Telangana'
  description: string
  benefits: string
  purpose: string
  intendedFor: string
  eligibility: { label: string; detail: string; status: 'match' | 'missing' | 'verify' }[]
  documents: SchemeDocument[]
  steps: string[]
  officialUrl?: string
  verification: string
}
