"""orchestrator.py — OCR -> Medical Parser -> Knowledge Retrieval -> Patient
Explanation -> Reminder Agent."""
from datetime import datetime, timezone
import storage
from agents.ocr import ocr
from agents.medical_parser import medical_parser
from agents.patient_explanation import patient_explanation as explain_agent
from agents.reminder_agent import reminder_agent


def ingest_lab_report(file_path: str, report_type="blood", db_path=storage.DB_PATH):
    text = ocr.extract_text(file_path)
    values = medical_parser.parse_lab_report(text)

    report_id = storage.new_id()
    storage.insert("reports", {"report_id": report_id, "type": report_type,
                                "date": datetime.now(timezone.utc).isoformat(), "raw_text": text}, db_path)
    for v in values:
        storage.insert("lab_values", {"value_id": storage.new_id(), "report_id": report_id, **v}, db_path)

    previous = _previous_values(report_id, report_type, db_path)
    result = explain_agent.full_explanation(values, previous)
    result["report_id"] = report_id
    _print_explanation(result)
    return report_id, result


def ingest_prescription(file_path: str, db_path=storage.DB_PATH):
    text = ocr.extract_text(file_path)
    medicines = medical_parser.parse_prescription(text)

    report_id = storage.new_id()
    storage.insert("reports", {"report_id": report_id, "type": "prescription",
                                "date": datetime.now(timezone.utc).isoformat(), "raw_text": text}, db_path)
    for m in medicines:
        reminder_agent.schedule_medicine(report_id, m, db_path)
    return report_id


def _previous_values(current_report_id, report_type, db_path):
    reports = storage.query(
        "SELECT report_id FROM reports WHERE type=? AND report_id != ? ORDER BY date DESC LIMIT 1",
        (report_type, current_report_id), db_path=db_path,
    )
    if not reports:
        return []
    return storage.query("SELECT * FROM lab_values WHERE report_id=?", (reports[0]["report_id"],), db_path=db_path)


def _print_explanation(result):
    print("\n" + "=" * 60)
    print("PATIENT EXPLANATION  (educational only — not a diagnosis)")
    print("=" * 60)
    for line in result["explanations"]:
        print(" -", line)
    if result["trend_notes"]:
        print("\nCompared to previous report:")
        for n in result["trend_notes"]:
            print(" -", n)
    print("\nQuestions to ask your doctor:")
    for q in result["doctor_questions"]:
        print(" -", q)
    print(f"\n{result['disclaimer']}")
