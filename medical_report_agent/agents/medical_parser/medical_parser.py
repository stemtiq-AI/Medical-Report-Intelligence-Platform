"""Medical Parser: turns raw report text into structured lab values or
prescription entries. Mock mode uses regex over common report formats;
real mode uses the LLM for messier/varied formats."""
import re
from llm_client import USE_MOCK, call_json

LAB_LINE = re.compile(
    r"([A-Za-z][A-Za-z0-9 ]+?)\s+([\d.]+)\s*([a-zA-Z/%^0-9]*)\s*\(?([\d.]*)-?([\d.]*)\)?"
)
RX_LINE = re.compile(
    r"([A-Za-z][A-Za-z0-9\- ]+?)\s+(\d+\s?(?:mg|mcg|ml))\s*[-–]?\s*(once|twice|thrice|\d+x)?\s*(?:daily|a day)?",
    re.I,
)

def _flag(value, low, high):
    if low is None or high is None:
        return "unknown"
    if value < low: return "low"
    if value > high: return "high"
    return "normal"

def parse_lab_report(text: str) -> list[dict]:
    if USE_MOCK:
        results = []
        for line in text.splitlines():
            m = LAB_LINE.match(line.strip())
            if not m:
                continue
            name, val, unit, low, high = m.groups()
            name = name.strip()
            if not val:
                continue
            low_f = float(low) if low else None
            high_f = float(high) if high else None
            results.append({
                "test_name": name, "value": float(val), "unit": unit or "",
                "ref_low": low_f, "ref_high": high_f,
                "flag": _flag(float(val), low_f, high_f),
            })
        print(f"[Medical Parser] extracted {len(results)} lab value(s)")
        return results

    system = ('Extract lab values from this report. Respond ONLY as JSON: '
               '{"values": [{"test_name": "...", "value": 0.0, "unit": "...", '
               '"ref_low": 0.0, "ref_high": 0.0, "flag": "low|normal|high"}]}')
    result = call_json(system, text)
    return result.get("values", [])

def parse_prescription(text: str) -> list[dict]:
    if USE_MOCK:
        results = []
        for line in text.splitlines():
            m = RX_LINE.search(line.strip())
            if not m:
                continue
            name, dosage, freq_word = m.groups()
            freq_map = {"once": "1x/day", "twice": "2x/day", "thrice": "3x/day"}
            frequency = freq_map.get((freq_word or "").lower(), freq_word or "as directed")
            results.append({"name": name.strip(), "dosage": dosage, "frequency": frequency})
        print(f"[Medical Parser] extracted {len(results)} medicine(s)")
        return results

    system = ('Extract medicines from this prescription. Respond ONLY as JSON: '
               '{"medicines": [{"name": "...", "dosage": "...", "frequency": "..."}]}')
    result = call_json(system, text)
    return result.get("medicines", [])
