import { useEffect, useState } from 'react'

// Generates and persists a stable user_id for conversation context
export default function useUserId() {
  const [uid, setUid] = useState(null)
  useEffect(() => {
    const existing = localStorage.getItem('hc_user_id')
    if (existing) {
      setUid(existing)
    } else {
      const created = 'web-' + Math.random().toString(36).slice(2) + Date.now().toString(36)
      localStorage.setItem('hc_user_id', created)
      setUid(created)
    }
  }, [])
  return uid
}

