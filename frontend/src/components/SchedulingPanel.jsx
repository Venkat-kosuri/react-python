import React, { useEffect, useMemo, useState } from 'react'
import useUserId from '../hooks/useUserId'

// Simple mock scheduling panel against the Calendly-like mock API
export default function SchedulingPanel() {
  const userId = useUserId()
  const [date, setDate] = useState(() => new Date().toISOString().slice(0,10))
  const [type, setType] = useState('consultation')
  const [slots, setSlots] = useState([])
  const [loading, setLoading] = useState(false)
  const [bookingResult, setBookingResult] = useState(null)

  async function load() {
    setLoading(true)
    setBookingResult(null)
    try {
      const q = new URLSearchParams({ date, appointment_type: type })
      const r = await fetch(`/api/calendly/availability?${q.toString()}`)
      if (!r.ok) throw new Error('availability failed')
      const data = await r.json()
      setSlots(data?.available_slots || [])
    } catch (e) {
      setSlots([])
    } finally {
      setLoading(false)
    }
  }

  async function book(start_time) {
    setLoading(true)
    setBookingResult(null)
    try {
      const body = {
        appointment_type: type,
        date,
        start_time,
        patient: {
          name: 'Demo User',
          email: 'demo@example.com',
          phone: '+1-555-0000'
        },
        reason: 'Demo booking'
      }
      const r = await fetch('/api/calendly/book', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body)
      })
      if (!r.ok) throw new Error('booking failed')
      const data = await r.json()
      setBookingResult(data)
      await load()
    } catch (e) {
      setBookingResult({ error: 'Booking failed' })
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="rounded-2xl border border-slate-200 bg-white shadow-sm p-4">
      <div className="text-sm font-medium text-slate-700">Quick Scheduling (Mock)</div>
      <div className="text-xs text-slate-500">Fetch availability and simulate a booking.</div>
      <div className="mt-3 grid grid-cols-1 sm:grid-cols-3 gap-2">
        <input type="date" value={date} onChange={e=>setDate(e.target.value)} className="rounded-lg border border-slate-300 px-3 py-2 text-sm" />
        <select value={type} onChange={e=>setType(e.target.value)} className="rounded-lg border border-slate-300 px-3 py-2 text-sm">
          <option value="consultation">General Consultation (30m)</option>
          <option value="followup">Follow-up (15m)</option>
          <option value="physical">Physical Exam (45m)</option>
          <option value="special">Specialist Consultation (60m)</option>
        </select>
        <button onClick={load} disabled={loading} className="rounded-lg bg-brand-600 text-white text-sm font-medium px-3 py-2 hover:bg-brand-700 disabled:opacity-50">Check Availability</button>
      </div>
      <div className="mt-3">
        {loading ? (
          <div className="text-sm text-slate-600">Loading…</div>
        ) : (
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
            {slots.map((s, i) => (
              <button key={i} onClick={() => s.available && book(s.start_time)} disabled={!s.available || loading} className={`text-sm px-3 py-2 rounded-lg border ${s.available ? 'border-brand-300 bg-brand-50 hover:bg-brand-100' : 'border-slate-200 bg-slate-100 opacity-60 cursor-not-allowed'}`}>
                {s.start_time}–{s.end_time}
              </button>
            ))}
          </div>
        )}
      </div>
      {bookingResult && (
        <div className="mt-3 text-sm text-slate-700">
          {bookingResult.error ? (
            <div className="text-red-600">{bookingResult.error}</div>
          ) : (
            <div className="rounded-lg border border-green-200 bg-green-50 p-3">
              Booked! Confirmation: <span className="font-semibold">{bookingResult.confirmation_code}</span>
            </div>
          )}
        </div>
      )}
    </div>
  )
}

