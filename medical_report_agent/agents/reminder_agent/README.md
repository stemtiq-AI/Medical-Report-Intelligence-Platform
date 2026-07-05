# Reminder Agent

**Role:** Final stage for prescriptions. Converts parsed medicine entries
into a daily reminder schedule and stores it for later retrieval.

**Input:** medicine dict from Medical Parser (`name`, `dosage`, `frequency`)
**Output:** stored reminder rows, e.g. Metformin 500mg at `09:00` and `21:00`

**Frequency → schedule mapping** (`FREQ_TO_TIMES` in `reminder_agent.py`):
`1x/day` → 09:00, `2x/day` → 09:00 & 21:00, `3x/day` → 09:00, 14:00 & 21:00.

**Prototype scope:** reminders are stored in SQLite and printed/listed on
request. The real push/SMS notification integration point is marked with a
`TODO` in the code.

**File:** `reminder_agent.py`
