from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from datetime import datetime, timedelta, time
import os
import json


router = APIRouter(prefix="/api/calendly", tags=["calendly-mock"])


DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'doctor_schedule.json')


class Patient(BaseModel):
    name: str
    email: str
    phone: str


class BookingRequest(BaseModel):
    appointment_type: str
    date: str  # YYYY-MM-DD
    start_time: str  # HH:MM
    patient: Patient
    reason: str | None = None


APPT_DURATIONS = {
    "consultation": 30,
    "followup": 15,
    "physical": 45,
    "special": 60,
}


def _load_schedule():
    with open(DATA_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)


def _parse_hhmm(s: str) -> time:
    return datetime.strptime(s, "%H:%M").time()


def _overlaps(a_start: time, a_end: time, b_start: time, b_end: time) -> bool:
    return a_start < b_end and b_start < a_end


@router.get("/availability")
def availability(date: str = Query(..., description="YYYY-MM-DD"), appointment_type: str = Query("consultation")):
    if appointment_type not in APPT_DURATIONS:
        raise HTTPException(status_code=400, detail="invalid appointment_type")
    duration_min = APPT_DURATIONS[appointment_type]

    data = _load_schedule()
    working = data.get("working_hours", {})
    day = working.get(date)
    if not day:
        return {"date": date, "available_slots": []}

    start_t = _parse_hhmm(day["start"])  # e.g., 09:00
    end_t = _parse_hhmm(day["end"])      # e.g., 17:00

    # existing appointments that day
    appts = [a for a in data.get("appointments", []) if a.get("date") == date]

    # build candidate slots at 15-minute steps
    slots = []
    dt_cursor = datetime.combine(datetime.strptime(date, "%Y-%m-%d"), start_t)
    dt_end = datetime.combine(datetime.strptime(date, "%Y-%m-%d"), end_t)
    step = timedelta(minutes=15)
    dur = timedelta(minutes=duration_min)

    while dt_cursor + dur <= dt_end:
        slot_start = dt_cursor.time()
        slot_end = (dt_cursor + dur).time()
        # check overlap with existing appts (assume appts have start and end in HH:MM)
        conflict = False
        for a in appts:
            a_start = _parse_hhmm(a["start"])
            a_end = _parse_hhmm(a["end"])
            if _overlaps(slot_start, slot_end, a_start, a_end):
                conflict = True
                break
        slots.append({
            "start_time": slot_start.strftime("%H:%M"),
            "end_time": slot_end.strftime("%H:%M"),
            "available": not conflict
        })
        dt_cursor += step

    return {"date": date, "available_slots": slots}


@router.post("/book")
def book(req: BookingRequest):
    # In a real system we'd re-validate availability and persist; here we echo a confirmation
    conf_code = ("ABC" + datetime.utcnow().strftime("%H%M")).upper()
    booking_id = "APPT-" + datetime.utcnow().strftime("%Y%m%d-%H%M%S")
    return {
        "booking_id": booking_id,
        "status": "confirmed",
        "confirmation_code": conf_code,
        "details": {
            "appointment_type": req.appointment_type,
            "date": req.date,
            "start_time": req.start_time,
            "patient": req.patient.dict(),
            "reason": req.reason,
        }
    }

