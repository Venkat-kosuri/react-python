import React, { useEffect, useRef, useState } from 'react'
import { askFAQ } from '../api/client'
import useUserId from '../hooks/useUserId'
import MessageBubble from './MessageBubble'
import Sources from './Sources'
import Composer from './Composer'

export default function ChatInterface() {
  const userId = useUserId()
  const [input, setInput] = useState('What insurance do you accept?')
  const [messages, setMessages] = useState([
    { role: 'assistant', text: 'Hi! I can answer questions about our clinic. Ask me about hours, location, insurance, or policies.' }
  ])
  const [loading, setLoading] = useState(false)
  const [lastSources, setLastSources] = useState([])
  const listRef = useRef(null)

  useEffect(() => {
    listRef.current?.scrollTo({ top: listRef.current.scrollHeight, behavior: 'smooth' })
  }, [messages, loading])

  async function sendMessage() {
    if (!input.trim() || !userId) return
    const userMsg = { role: 'user', text: input.trim() }
    setMessages(m => [...m, userMsg])
    setInput('')
    setLoading(true)
    setLastSources([])
    try {
      const data = await askFAQ({ userId, message: userMsg.text, maxDocs: 3 })
      const text = data?.answer || 'Sorry, I could not get an answer.'
      const assistant = { role: 'assistant', text }
      setMessages(m => [...m, assistant])
      setLastSources(Array.isArray(data?.sources) ? data.sources : [])
    } catch (e) {
      setMessages(m => [...m, { role: 'assistant', text: 'Sorry, something went wrong contacting the server.' }])
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
      <div className="lg:col-span-8">
        <div className="rounded-2xl border border-slate-200 bg-white shadow-sm">
          <div className="px-4 py-3 border-b border-slate-100">
            <div className="text-sm font-medium text-slate-700">Clinic Assistant</div>
            <div className="text-xs text-slate-500">Ask FAQs. Answers are grounded in retrieved sources.</div>
          </div>
          <div ref={listRef} className="h-[58vh] sm:h-[60vh] overflow-y-auto p-4 space-y-3 bg-slate-50">
            {messages.map((m, i) => (
              <MessageBubble key={i} role={m.role} text={m.text} />
            ))}
            {loading && (
              <div className="flex justify-start">
                <div className="bg-white border border-slate-200 rounded-2xl px-4 py-3 shadow text-sm text-slate-700">
                  Thinking…
                </div>
              </div>
            )}
          </div>
          <Composer value={input} onChange={setInput} onSend={sendMessage} disabled={loading || !userId} />
        </div>
      </div>
      <div className="lg:col-span-4">
        <div className="rounded-2xl border border-slate-200 bg-white shadow-sm p-4">
          <div className="text-sm font-medium text-slate-700">Sources</div>
          <div className="text-xs text-slate-500">Top retrieved documents supporting the last answer.</div>
          <Sources sources={lastSources} />
        </div>
        <div className="mt-4 rounded-2xl border border-slate-200 bg-white shadow-sm p-4">
          <div className="text-sm font-medium text-slate-700">Demo Tips</div>
          <ul className="mt-2 text-sm text-slate-600 list-disc pl-5 space-y-1">
            <li>Ask: "What insurance do you accept?"</li>
            <li>Ask: "What are your hours on Saturday?"</li>
            <li>Ask: "Where are you located?"</li>
          </ul>
        </div>
      </div>
    </div>
  )
}

