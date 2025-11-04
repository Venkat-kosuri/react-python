import React from 'react'
import ChatInterface from './components/ChatInterface.jsx'
import SchedulingPanel from './components/SchedulingPanel.jsx'

export default function App() {
  return (
    <div className="min-h-screen bg-slate-50 flex flex-col">
      <header className="hc-gradient text-white shadow">
        <div className="max-w-5xl mx-auto px-4 py-4 flex items-center justify-between">
          <h1 className="text-lg sm:text-xl font-semibold">HealthCare Plus — FAQ Assistant</h1>
          <span className="text-xs sm:text-sm opacity-90">RAG • Source-grounded answers</span>
        </div>
      </header>
      <main className="flex-1">
        <div className="max-w-5xl mx-auto px-4 py-6">
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            <div className="lg:col-span-2">
              <ChatInterface />
            </div>
            <div className="lg:col-span-1">
              <SchedulingPanel />
            </div>
          </div>
        </div>
      </main>
      <footer className="py-4 text-center text-xs text-slate-500">
        © {new Date().getFullYear()} HealthCare Plus Clinic
      </footer>
    </div>
  )
}

