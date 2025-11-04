import React from 'react'

// Renders a single chat bubble, aligning right for user, left for assistant
export default function MessageBubble({ role, text }) {
  const isUser = role === 'user'
  return (
    <div className={`flex ${isUser ? 'justify-end' : 'justify-start'} w-full`}>
      <div className={`${isUser ? 'bg-brand-600 text-white' : 'bg-white text-slate-800'} max-w-[85%] sm:max-w-[70%] rounded-2xl px-4 py-3 shadow border ${isUser ? 'border-brand-700' : 'border-slate-200'}`}>
        <p className="whitespace-pre-wrap leading-relaxed text-sm">{text}</p>
      </div>
    </div>
  )
}

