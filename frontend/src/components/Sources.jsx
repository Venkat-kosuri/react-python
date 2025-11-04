import React from 'react'

// Displays supporting source snippets for the last assistant answer
export default function Sources({ sources }) {
  if (!sources || sources.length === 0) return null
  return (
    <div className="mt-3 grid grid-cols-1 sm:grid-cols-2 gap-3">
      {sources.map((s, idx) => (
        <div key={idx} className="rounded-xl border border-slate-200 bg-slate-50 p-3">
          <div className="text-[11px] uppercase tracking-wide text-slate-500">Source {idx + 1}</div>
          <div className="text-sm font-medium text-slate-700 mt-1">{s.title || 'Untitled'}</div>
          <div className="text-sm text-slate-600 mt-1 line-clamp-4">{s.snippet}</div>
        </div>
      ))}
    </div>
  )
}

