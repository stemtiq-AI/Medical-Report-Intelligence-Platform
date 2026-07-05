"""Patient Explanation: turns structured values + knowledge-base info into
plain-language explanations, trend comparison vs a previous report, and a
list of questions to bring to a doctor. Explicitly NOT a diagnosis agent."""
from agents.knowledge_retrieval import knowledge_retrieval as kb

DISCLAIMER = ("This is general educational information, not a medical diagnosis. "
              "Please discuss these results with your doctor.")

def explain_values(values: list[dict]) -> list[str]:
    lines = []
    for v in values:
        info = kb.lookup(v["test_name"])
        base = f"{v['test_name']}: {v['value']} {v['unit']} — {v['flag'].upper()}"
        if v["flag"] == "high" and info.get("found"):
            base += f". {info['high_meaning']}"
        elif v["flag"] == "low" and info.get("found"):
            base += f". {info['low_meaning']}"
        elif v["flag"] == "normal":
            base += ". This is within the typical reference range."
        lines.append(base)
    return lines

def compare_to_previous(current: list[dict], previous: list[dict]) -> list[str]:
    prev_map = {p["test_name"]: p["value"] for p in previous}
    notes = []
    for v in current:
        if v["test_name"] in prev_map:
            delta = v["value"] - prev_map[v["test_name"]]
            direction = "increased" if delta > 0 else ("decreased" if delta < 0 else "unchanged")
            notes.append(f"{v['test_name']} {direction} from {prev_map[v['test_name']]} to {v['value']}.")
    return notes

def generate_doctor_questions(values: list[dict]) -> list[str]:
    questions = []
    for v in values:
        if v["flag"] in ("high", "low"):
            questions.append(f"What could be causing my {v['flag']} {v['test_name']}, and should I retest?")
    if not questions:
        questions.append("All values look within range — is there anything I should still monitor?")
    return questions

def full_explanation(values, previous_values=None):
    out = {
        "explanations": explain_values(values),
        "trend_notes": compare_to_previous(values, previous_values) if previous_values else [],
        "doctor_questions": generate_doctor_questions(values),
        "disclaimer": DISCLAIMER,
    }
    print(f"[Patient Explanation] {len(out['explanations'])} value(s) explained, "
          f"{len(out['doctor_questions'])} question(s) generated")
    return out
