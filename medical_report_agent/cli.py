import argparse
import storage, orchestrator, reminder_view

def main():
    p = argparse.ArgumentParser(description="Medical Report Understanding Agent (not for diagnosis)")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("ingest-report"); a.add_argument("path"); a.add_argument("--type", default="blood")
    a = sub.add_parser("ingest-prescription"); a.add_argument("path")
    sub.add_parser("reminders")

    args = p.parse_args()
    storage.init_db()

    if args.cmd == "ingest-report":
        orchestrator.ingest_lab_report(args.path, args.type)
    elif args.cmd == "ingest-prescription":
        orchestrator.ingest_prescription(args.path)
    elif args.cmd == "reminders":
        reminder_view.show()

if __name__ == "__main__":
    main()
