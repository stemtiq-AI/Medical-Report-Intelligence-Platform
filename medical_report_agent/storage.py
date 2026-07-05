import sqlite3, uuid
from contextlib import contextmanager

DB_PATH = "medical.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS reports(report_id TEXT PRIMARY KEY, type TEXT, date TEXT, raw_text TEXT);
CREATE TABLE IF NOT EXISTS lab_values(value_id TEXT PRIMARY KEY, report_id TEXT, test_name TEXT,
    value REAL, unit TEXT, ref_low REAL, ref_high REAL, flag TEXT);
CREATE TABLE IF NOT EXISTS medicines(med_id TEXT PRIMARY KEY, report_id TEXT, name TEXT,
    dosage TEXT, frequency TEXT);
CREATE TABLE IF NOT EXISTS reminders(reminder_id TEXT PRIMARY KEY, med_id TEXT, time_of_day TEXT);
"""

def new_id(): return str(uuid.uuid4())

@contextmanager
def conn(db_path=DB_PATH):
    c = sqlite3.connect(db_path); c.row_factory = sqlite3.Row
    try:
        yield c; c.commit()
    finally:
        c.close()

def init_db(db_path=DB_PATH):
    with conn(db_path) as c: c.executescript(SCHEMA)

def insert(table, row, db_path=DB_PATH):
    cols = ",".join(row.keys()); ph = ",".join(f":{k}" for k in row.keys())
    with conn(db_path) as c: c.execute(f"INSERT INTO {table} ({cols}) VALUES ({ph})", row)

def query(sql, params=(), db_path=DB_PATH):
    with conn(db_path) as c:
        return [dict(r) for r in c.execute(sql, params).fetchall()]
