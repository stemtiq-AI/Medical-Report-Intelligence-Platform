"""Reminder Agent: converts parsed prescription entries into a reminder
schedule and stores it (swap in a real push/SMS notification service at
the point marked below)."""
import storage

FREQ_TO_TIMES = {
    "1x/day": ["09:00"],
    "2x/day": ["09:00", "21:00"],
    "3x/day": ["09:00", "14:00", "21:00"],
}

def schedule_medicine(report_id: str, medicine: dict, db_path=storage.DB_PATH):
    med_id = storage.new_id()
    storage.insert("medicines", {
        "med_id": med_id, "report_id": report_id, "name": medicine["name"],
        "dosage": medicine["dosage"], "frequency": medicine["frequency"],
    }, db_path)
    times = FREQ_TO_TIMES.get(medicine["frequency"], ["09:00"])
    for t in times:
        storage.insert("reminders", {"reminder_id": storage.new_id(), "med_id": med_id, "time_of_day": t}, db_path)
    print(f"[Reminder Agent] scheduled {medicine['name']} ({medicine['dosage']}) at {', '.join(times)}")
    # TODO (production): trigger real push/SMS notifications at these times
    return med_id

def upcoming_reminders(db_path=storage.DB_PATH):
    return storage.query(
        "SELECT m.name, m.dosage, r.time_of_day FROM reminders r JOIN medicines m ON r.med_id = m.med_id",
        db_path=db_path,
    )
