import { BrowserRouter, Route, Routes } from 'react-router-dom'
import { AppProvider } from './context/AppContext'
import { Layout } from './components/Layout'
import { Dashboard, Discover, Documents, Preparation, Readiness, SchemeDetails, SettingsPage } from './pages'

export default function App() {
  return <BrowserRouter><AppProvider><Routes><Route element={<Layout />}><Route index element={<Dashboard />} /><Route path="discover" element={<Discover />} /><Route path="schemes/:id" element={<SchemeDetails />} /><Route path="readiness" element={<Readiness />} /><Route path="documents" element={<Documents />} /><Route path="preparation" element={<Preparation />} /><Route path="settings" element={<SettingsPage />} /></Route></Routes></AppProvider></BrowserRouter>
}
