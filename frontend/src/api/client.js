// Minimal API client wrapper for chat requests
export async function askFAQ({ userId, message, maxDocs = 3 }) {
  const resp = await fetch('/api/chat/ask', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ user_id: userId, message, max_docs: maxDocs })
  })
  if (!resp.ok) throw new Error('Request failed')
  return resp.json()
}

