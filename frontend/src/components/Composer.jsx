import React from 'react'

// Input composer with textarea + send button
export default function Composer({ value, onChange, onSend, disabled }) {
  function onKeyDown(e) {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      onSend()
    }
  }
  return (
    <div className="p-4 border-t border-slate-100">
      <div className="flex items-end gap-2">
        <textarea
          value={value}
          onChange={e => onChange(e.target.value)}
          onKeyDown={onKeyDown}
          rows={1}
          placeholder="Type your question…"
          className="flex-1 resize-none rounded-xl border border-slate-300 px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-brand-500 focus:border-brand-500 bg-white"
        />
        <button
          onClick={onSend}
          disabled={disabled}
          className="inline-flex items-center justify-center rounded-xl bg-brand-600 text-white text-sm font-medium px-4 py-2 shadow hover:bg-brand-700 disabled:opacity-50 disabled:cursor-not-allowed"
        >
          Send
        </button>
      </div>
      <div className="text-[11px] text-slate-500 mt-1">Press Enter to send, Shift+Enter for new line.</div>
    </div>
  )
}

