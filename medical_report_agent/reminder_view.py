from agents.reminder_agent import reminder_agent

def show():
    rows = reminder_agent.upcoming_reminders()
    if not rows:
        print("No reminders scheduled.")
        return
    print("Upcoming medicine reminders:")
    for r in rows:
        print(f"  {r['time_of_day']} — {r['name']} ({r['dosage']})")
